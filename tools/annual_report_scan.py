#!/usr/bin/env python3
"""Measure page count, file size and image weight of large companies' annual reports.

Built to answer an upload-limit question from SN (per-document cap of 400 pages / 50 MB
in front of Azure AI Document Intelligence, which itself takes 2,000 pages / 500 MB).

For each candidate in tools/annual_report_urls.txt it tries the newest fiscal year first
and keeps the first PDF that downloads. Per report it records:

- pages and bytes
- bytes held in embedded raster images, split into "large photo-like" images (JPEG/JPX,
  covering >= 20% of a page or >= 1 megapixel) and everything else (logos, raster charts)
- size after removing large photo-like images on pages that still carry a text layer
- size after downsampling every image to 150 dpi instead (keeps the content)
- pages with no text layer (scanned), where removing images would remove content

Sandboxed sessions cannot reach company sites, so this runs from GitHub Actions
(.github/workflows/annual-report-scan.yml) and commits its results to
context/research/annual-report-scan.json.

    python3 tools/annual_report_scan.py [--limit N] [--out PATH]
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import json
import os
import statistics
import sys
import tempfile
import time
from pathlib import Path

import pymupdf as fitz
import requests

ROOT = Path(__file__).resolve().parent.parent
URLS = ROOT / "tools" / "annual_report_urls.txt"
OUT = ROOT / "context" / "research" / "annual-report-scan.json"
YEARS = (2025, 2024, 2023)
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
MAX_BYTES = 600 * 1024 * 1024


def candidates(line: str) -> list[str]:
    line = line.strip()
    if line.startswith("http"):
        return [line]
    # annualreports.com hosted pattern, e.g. LSE_AZN -> .../PDF/LSE_AZN_2025.pdf
    return [f"https://www.annualreports.com/HostedData/AnnualReports/PDF/{line}_{y}.pdf" for y in YEARS]


def download(url: str, dest: Path) -> bool:
    try:
        with requests.get(url, headers={"User-Agent": UA}, stream=True, timeout=60) as r:
            if r.status_code != 200:
                return False
            n = 0
            with open(dest, "wb") as fh:
                for chunk in r.iter_content(1 << 20):
                    n += len(chunk)
                    if n > MAX_BYTES:
                        return False
                    fh.write(chunk)
        with open(dest, "rb") as fh:
            return fh.read(5) == b"%PDF-"
    except requests.RequestException:
        return False


def is_photo(info: dict, page_area: float, ext: str) -> bool:
    x0, y0, x1, y1 = info["bbox"]
    shown = max(0.0, x1 - x0) * max(0.0, y1 - y0)
    pixels = info.get("width", 0) * info.get("height", 0)
    lossy = ext in ("jpeg", "jpg", "jpx", "jp2")
    return lossy and (shown >= 0.20 * page_area or pixels >= 1_000_000)


def analyse(path: Path) -> dict:
    doc = fitz.open(path)
    pages = doc.page_count
    size = path.stat().st_size
    img_bytes: dict[int, int] = {}
    photo_xrefs: set[int] = set()
    removable: dict[int, list[int]] = {}  # page -> xrefs safe to remove
    no_text_pages = 0
    for pno in range(pages):
        page = doc[pno]
        area = page.rect.width * page.rect.height or 1.0
        has_text = len(page.get_text("text").strip()) >= 50
        if not has_text:
            no_text_pages += 1
        for info in page.get_image_info(xrefs=True):
            xref = info.get("xref") or 0
            if xref <= 0:
                continue
            if xref not in img_bytes:
                try:
                    meta = doc.extract_image(xref)
                    img_bytes[xref] = len(meta["image"])
                    info["_ext"] = meta["ext"]
                except Exception:
                    img_bytes[xref] = 0
                    info["_ext"] = ""
                if is_photo(info, area, info["_ext"]):
                    photo_xrefs.add(xref)
            if xref in photo_xrefs and has_text:
                removable.setdefault(pno, []).append(xref)
    total_img = sum(img_bytes.values())
    photo_img = sum(img_bytes[x] for x in photo_xrefs)
    doc.close()

    result = {
        "pages": pages,
        "bytes": size,
        "image_bytes": total_img,
        "photo_image_bytes": photo_img,
        "photo_images": len(photo_xrefs),
        "pages_without_text": no_text_pages,
        "pages_with_removable_photos": len(removable),
    }

    with tempfile.TemporaryDirectory() as tmp:
        # A: remove large photo-like images on pages that have a text layer
        try:
            d = fitz.open(path)
            for pno, xrefs in removable.items():
                for x in set(xrefs):
                    try:
                        d[pno].delete_image(x)
                    except Exception:
                        pass
            out = Path(tmp) / "a.pdf"
            d.save(out, garbage=3, deflate=True)
            d.close()
            result["bytes_photos_removed"] = out.stat().st_size
        except Exception as e:  # noqa: BLE001
            result["bytes_photos_removed_error"] = str(e)[:200]
        # B: downsample every image above 150 dpi to 150 dpi
        try:
            d = fitz.open(path)
            d.rewrite_images(dpi_threshold=160, dpi_target=150, quality=75)
            out = Path(tmp) / "b.pdf"
            d.save(out, garbage=3, deflate=True)
            d.close()
            result["bytes_downsampled_150dpi"] = out.stat().st_size
        except Exception as e:  # noqa: BLE001
            result["bytes_downsampled_error"] = str(e)[:200]
    return result


def scan_one(line: str) -> dict:
    with tempfile.TemporaryDirectory() as tmp:
        dest = Path(tmp) / "r.pdf"
        for url in candidates(line):
            if download(url, dest):
                try:
                    r = analyse(dest)
                except Exception as e:  # noqa: BLE001
                    return {"id": line, "url": url, "error": f"analyse: {e}"[:300]}
                return {"id": line, "url": url, **r}
    return {"id": line, "error": "not found"}


def pct(values: list[float], p: float) -> float:
    s = sorted(values)
    k = (len(s) - 1) * p
    lo, hi = int(k), min(int(k) + 1, len(s) - 1)
    return s[lo] + (s[hi] - s[lo]) * (k - lo)


def summarise(rows: list[dict]) -> dict:
    ok = [r for r in rows if "pages" in r]
    pages = [r["pages"] for r in ok]
    mb = [r["bytes"] / 1e6 for r in ok]
    out = {"reports": len(ok), "attempted": len(rows)}
    if not ok:
        return out
    for name, v in (("pages", pages), ("mb", mb)):
        out[name] = {
            "min": min(v), "p25": pct(v, .25), "median": statistics.median(v),
            "p75": pct(v, .75), "p90": pct(v, .9), "p95": pct(v, .95), "max": max(v),
        }
    out["over_400_pages"] = sum(p > 400 for p in pages)
    out["over_50_mb"] = sum(m > 50 for m in mb)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--out", type=Path, default=OUT)
    a = ap.parse_args()
    lines = [l.split("#")[0].strip() for l in URLS.read_text().splitlines()]
    lines = [l for l in lines if l]
    if a.limit:
        lines = lines[: a.limit]
    t0 = time.time()
    with cf.ThreadPoolExecutor(max_workers=6) as ex:
        rows = list(ex.map(scan_one, lines))
    for r in rows:
        print(json.dumps(r), flush=True)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps({
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "seconds": round(time.time() - t0),
        "summary": summarise(rows),
        "reports": rows,
    }, indent=1))
    print(json.dumps(summarise(rows), indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
