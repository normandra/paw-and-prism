#!/usr/bin/env python3
"""Post-export PWA finalizer for Paw & Prism Web builds."""

import json
import os
import shutil
import subprocess
import sys
import time


def compute_cache_version(repo_dir: str) -> str:
    sha = "nogit"
    try:
        sha = subprocess.check_output(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=repo_dir,
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip() or "nogit"
    except Exception:
        pass
    return f"{sha}-{int(time.time())}"


def main() -> None:
    repo_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out_dir = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(repo_dir, "builds", "web"))
    build_dir = os.path.join(repo_dir, "build")

    os.makedirs(out_dir, exist_ok=True)

    shutil.copy2(os.path.join(build_dir, "icon-192x192.png"), os.path.join(out_dir, "index.192x192.png"))
    shutil.copy2(os.path.join(build_dir, "icon-maskable-512x512.png"), os.path.join(out_dir, "index.maskable-512x512.png"))

    manifest = {
        "id": "./",
        "name": "Paw & Prism",
        "short_name": "Paw & Prism",
        "description": "Card-forging survivors arena roguelite starring Mochi the Shiba.",
        "start_url": "./",
        "scope": "./",
        "display": "standalone",
        "display_override": ["standalone", "fullscreen"],
        "orientation": "any",
        "background_color": "#1c1412",
        "theme_color": "#1c1412",
        "categories": ["games"],
        "icons": [
            {"src": "index.144x144.png", "sizes": "144x144", "type": "image/png", "purpose": "any"},
            {"src": "index.180x180.png", "sizes": "180x180", "type": "image/png", "purpose": "any"},
            {"src": "index.192x192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
            {"src": "index.512x512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
            {"src": "index.maskable-512x512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
        ],
    }
    with open(os.path.join(out_dir, "index.manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, separators=(",", ":"))

    version = compute_cache_version(repo_dir)
    with open(os.path.join(build_dir, "pwa_service_worker.js"), "r", encoding="utf-8") as f:
        sw_src = f.read().replace("__CACHE_VERSION__", version)
    with open(os.path.join(out_dir, "index.service.worker.js"), "w", encoding="utf-8") as f:
        f.write(sw_src)

    print(f"Finalized PWA artifacts in {out_dir} (cache_version={version})")


if __name__ == "__main__":
    main()
