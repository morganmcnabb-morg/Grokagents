#!/usr/bin/env python3
"""Extract structured listing details from saved Vinted item HTML files.

Usage:
    python3 extract_details.py path/to/item1.html [path/to/item2.html ...]
"""

import json
import re
import sys
from html import unescape
from pathlib import Path

ATTRIBUTE_TESTIDS = [
    "item-attributes-brand-menu-button",
    "item-attributes-size",
    "item-attributes-status",
    "item-attributes-color",
    "item-attributes-material",
    "item-attributes-upload_date",
]


def textify(html_fragment: str) -> str:
    cleaned = re.sub(r"<script[\s\S]*?</script>", " ", html_fragment)
    cleaned = re.sub(r"<style[\s\S]*?</style>", " ", cleaned)
    cleaned = re.sub(r"<[^>]+>", " ", cleaned)
    cleaned = unescape(cleaned)
    return re.sub(r"\s+", " ", cleaned).strip()


def extract_item(html_path: Path) -> dict:
    text = html_path.read_text(errors="ignore")
    result = {"file": str(html_path)}

    title_match = re.search(r"<title>(.*?)</title>", text, re.I | re.S)
    result["title"] = textify(title_match.group(1)) if title_match else ""

    price_idx = text.find('data-testid="item-price"')
    result["price"] = textify(text[price_idx : price_idx + 400])[:120] if price_idx >= 0 else ""

    attributes = {}
    for attr in ATTRIBUTE_TESTIDS:
        idx = text.find(f'data-testid="{attr}"')
        if idx >= 0:
            attributes[attr] = textify(text[idx : idx + 1500])[:300]
    result["attributes"] = attributes

    desc_matches = re.findall(r'"description":"((?:\\.|[^"\\])*)"', text)
    if desc_matches:
        result["description"] = max(desc_matches, key=len)
    else:
        meta_idx = text.find('itemprop="description"')
        result["description"] = textify(text[meta_idx : meta_idx + 800])[:500] if meta_idx >= 0 else ""

    return result


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python3 extract_details.py <html_file> [...]", file=sys.stderr)
        sys.exit(1)

    items = [extract_item(Path(arg)) for arg in sys.argv[1:]]
    print(json.dumps(items, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
