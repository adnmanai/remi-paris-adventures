#!/usr/bin/env python3
"""
Ingests raw generated illustrations from assets/generated/ into public/assets/story_XX/,
optimizing them for web & mobile (max 1400px, RGB JPEG quality 88, progressive),
and marks matching items in stories/art_queue.json as status="ready".

Usage:
  python3 scripts/ingest-assets.py
  python3 scripts/ingest-assets.py --id story_02_spread_05
  python3 scripts/ingest-assets.py --engine nano-banana
"""
import argparse
import json
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
QUEUE_PATH = ROOT / "stories" / "art_queue.json"
MAX_DIM = 1400
JPEG_QUALITY = 88


def optimize_image(src: Path, dst: Path) -> tuple[int, int, int]:
    dst.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(src) as im:
        im = im.convert("RGB")
        w, h = im.size
        if max(w, h) > MAX_DIM:
            im.thumbnail((MAX_DIM, MAX_DIM), Image.Resampling.LANCZOS)
        im.save(dst, format="JPEG", quality=JPEG_QUALITY, optimize=True, progressive=True)
        return im.size[0], im.size[1], dst.stat().st_size


def main() -> None:
    parser = argparse.ArgumentParser(description="Optimize generated story art and update art_queue.json")
    parser.add_argument("--id", help="Only ingest a specific queue item ID (e.g., story_02_spread_05)")
    parser.add_argument("--engine", default="nano-banana", help="Engine label to record if not already set")
    parser.add_argument("--force", action="store_true", help="Re-ingest even if status is already ready")
    args = parser.parse_args()

    if not QUEUE_PATH.exists():
        raise SystemExit(f"Queue file not found: {QUEUE_PATH}")

    queue = json.loads(QUEUE_PATH.read_text(encoding="utf-8"))
    ingested = 0

    for item in queue.get("items", []):
        if args.id and item["id"] != args.id:
            continue
        if item.get("status") == "ready" and not args.force:
            continue

        gen_path = ROOT / item["generated_path"]
        out_path = ROOT / item["output_path"]

        if not gen_path.exists():
            continue

        w, h, size_bytes = optimize_image(gen_path, out_path)
        item["status"] = "ready"
        item["engine_used"] = item.get("engine_used") or args.engine
        ingested += 1
        print(f"INGESTED {item['id']}: {w}x{h} ({size_bytes // 1024} KB) -> {item['output_path']}")

    QUEUE_PATH.write_text(json.dumps(queue, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    remaining = sum(1 for i in queue.get("items", []) if i.get("status") == "pending")
    print(f"Done. Ingested: {ingested}. Pending remaining: {remaining}.")


if __name__ == "__main__":
    main()
