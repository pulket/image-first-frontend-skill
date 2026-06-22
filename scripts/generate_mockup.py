#!/usr/bin/env python3
"""Generate a UI mockup image with the OpenAI Images API.

This helper is intentionally small and dependency-free so the skill can still
work when Codex does not have a native image-generation tool available.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import sys
import urllib.request
from pathlib import Path
from urllib.error import HTTPError, URLError


ASPECT_SIZES = {
    "portrait": "1024x1536",
    "landscape": "1536x1024",
    "square": "1024x1024",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate an image mockup with OpenAI.")
    prompt_group = parser.add_mutually_exclusive_group(required=True)
    prompt_group.add_argument("--prompt", help="Prompt text to send to the image model.")
    prompt_group.add_argument("--prompt-file", help="Path to a UTF-8 text file containing the prompt.")
    parser.add_argument("--aspect", choices=ASPECT_SIZES, default="portrait")
    parser.add_argument("--size", help="Override generated size, e.g. 1024x1536.")
    parser.add_argument("--model", default="gpt-image-2")
    parser.add_argument("--out", required=True, help="Output PNG path.")
    return parser.parse_args()


def read_prompt(args: argparse.Namespace) -> str:
    if args.prompt is not None:
        return args.prompt.strip()
    return Path(args.prompt_file).read_text(encoding="utf-8").strip()


def request_image(api_key: str, model: str, prompt: str, size: str) -> bytes:
    payload = {
        "model": model,
        "prompt": prompt,
        "size": size,
    }
    request = urllib.request.Request(
        "https://api.openai.com/v1/images/generations",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )

    with urllib.request.urlopen(request, timeout=180) as response:
        body = json.loads(response.read().decode("utf-8"))

    item = body.get("data", [{}])[0]
    if item.get("b64_json"):
        return base64.b64decode(item["b64_json"])
    if item.get("url"):
        with urllib.request.urlopen(item["url"], timeout=180) as image_response:
            return image_response.read()
    raise RuntimeError(f"No image payload found in API response: {body}")


def main() -> int:
    args = parse_args()
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print("OPENAI_API_KEY is required when using scripts/generate_mockup.py", file=sys.stderr)
        return 2

    prompt = read_prompt(args)
    if not prompt:
        print("Prompt is empty.", file=sys.stderr)
        return 2

    size = args.size or ASPECT_SIZES[args.aspect]
    output_path = Path(args.out)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    try:
        image_bytes = request_image(api_key, args.model, prompt, size)
    except HTTPError as exc:
        error_body = exc.read().decode("utf-8", errors="replace")
        print(f"OpenAI API error {exc.code}: {error_body}", file=sys.stderr)
        return 1
    except URLError as exc:
        print(f"Network error: {exc}", file=sys.stderr)
        return 1

    output_path.write_bytes(image_bytes)
    print(str(output_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
