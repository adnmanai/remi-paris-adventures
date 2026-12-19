#!/usr/bin/env python3
"""
Local & API multi-engine art worker for Les Petites Aventures de Rémi à Paris.
Processes pending items from stories/art_queue.json using either:
  - gemini-api: Google Gemini image generation API (requires GEMINI_API_KEY env var)
  - comfyui:    Local ComfyUI server (e.g. FLUX.1-Kontext or SDXL IP-Adapter)

After generation, run scripts/ingest-assets.py to optimize into public/assets/.

Examples:
  python3 scripts/local_art_worker.py --engine gemini-api --limit 2
  python3 scripts/local_art_worker.py --engine comfyui --url http://127.0.0.1:8188 --limit 4
"""
import argparse
import base64
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUEUE_PATH = ROOT / "stories" / "art_queue.json"
WORKFLOW_TEMPLATE_PATH = ROOT / "scripts" / "comfyui_workflow_remi.json"


def build_prompt(style_lock: str, scene: str) -> str:
    return f"{style_lock} Scene: {scene}"


def generate_gemini_api(prompt: str, refs: list[str], out_path: Path, model: str) -> None:
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not set.")

    parts: list[dict] = [{"text": prompt}]
    for ref_rel in refs:
        ref_path = ROOT / ref_rel
        if ref_path.exists():
            b64 = base64.b64encode(ref_path.read_bytes()).decode("ascii")
            mime = "image/png" if ref_path.suffix.lower() == ".png" else "image/jpeg"
            parts.append({"inline_data": {"mime_type": mime, "data": b64}})

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
    payload = {
        "contents": [{"parts": parts}],
        "generationConfig": {"responseModalities": ["IMAGE"]},
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    for cand in data.get("candidates", []):
        for part in cand.get("content", {}).get("parts", []):
            inline = part.get("inlineData") or part.get("inline_data")
            if inline and inline.get("data"):
                out_path.parent.mkdir(parents=True, exist_ok=True)
                out_path.write_bytes(base64.b64decode(inline["data"]))
                return
    raise RuntimeError(f"No image returned by Gemini API for {out_path.name}")


def generate_comfyui(prompt: str, out_path: Path, base_url: str, seed: int) -> None:
    if not WORKFLOW_TEMPLATE_PATH.exists():
        raise RuntimeError(f"Missing ComfyUI workflow template: {WORKFLOW_TEMPLATE_PATH}")

    workflow = json.loads(WORKFLOW_TEMPLATE_PATH.read_text(encoding="utf-8"))
    # Inject prompt & seed into standard placeholder nodes
    if "6" in workflow and "inputs" in workflow["6"]:
        workflow["6"]["inputs"]["text"] = prompt
    if "3" in workflow and "inputs" in workflow["3"]:
        workflow["3"]["inputs"]["seed"] = seed

    req = urllib.request.Request(
        f"{base_url.rstrip('/')}/prompt",
        data=json.dumps({"prompt": workflow}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        queued = json.loads(resp.read().decode("utf-8"))
    prompt_id = queued["prompt_id"]

    # Poll history until output is ready
    for _ in range(180):
        time.sleep(2)
        with urllib.request.urlopen(f"{base_url.rstrip('/')}/history/{prompt_id}", timeout=30) as resp:
            hist = json.loads(resp.read().decode("utf-8"))
        if prompt_id in hist:
            outputs = hist[prompt_id].get("outputs", {})
            for node_out in outputs.values():
                images = node_out.get("images", [])
                if images:
                    img = images[0]
                    view_url = (
                        f"{base_url.rstrip('/')}/view?"
                        f"filename={img['filename']}&subfolder={img.get('subfolder', '')}&type={img.get('type', 'output')}"
                    )
                    with urllib.request.urlopen(view_url, timeout=60) as img_resp:
                        out_path.parent.mkdir(parents=True, exist_ok=True)
                        out_path.write_bytes(img_resp.read())
                    return
            break
    raise RuntimeError(f"Timed out waiting for ComfyUI prompt_id={prompt_id}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Multi-engine art generator for Rémi à Paris")
    parser.add_argument("--engine", choices=["gemini-api", "comfyui"], required=True)
    parser.add_argument("--model", default="gemini-2.0-flash-exp-image-generation", help="Gemini image model name")
    parser.add_argument("--url", default="http://127.0.0.1:8188", help="ComfyUI server base URL")
    parser.add_argument("--limit", type=int, default=4, help="Max pending items to generate in this run")
    parser.add_argument("--id", help="Generate only a specific queue item ID")
    parser.add_argument("--dry-run", action="store_true", help="Print what would run without calling any engine")
    args = parser.parse_args()

    queue = json.loads(QUEUE_PATH.read_text(encoding="utf-8"))
    style_lock = queue.get("style_lock", "")
    pending = [
        i for i in queue.get("items", [])
        if i.get("status") == "pending" and (not args.id or i["id"] == args.id)
    ][: args.limit]

    if not pending:
        print("No pending items match the criteria.")
        return

    for idx, item in enumerate(pending):
        full_prompt = build_prompt(style_lock, item["prompt"])
        out_path = ROOT / item["generated_path"]
        if args.dry_run:
            print(f"[DRY-RUN] {args.engine}: {item['id']} -> {item['generated_path']}")
            continue

        print(f"Generating {item['id']} with {args.engine}...")
        try:
            if args.engine == "gemini-api":
                generate_gemini_api(full_prompt, item.get("refs", []), out_path, args.model)
            else:
                generate_comfyui(full_prompt, out_path, args.url, seed=4200 + idx)
            item["engine_used"] = args.engine
            print(f"SAVED {item['generated_path']}")
        except (urllib.error.URLError, RuntimeError) as exc:
            print(f"FAILED {item['id']}: {exc}")
            break

    QUEUE_PATH.write_text(json.dumps(queue, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
