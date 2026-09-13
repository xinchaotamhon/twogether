#!/usr/bin/env python3
"""Keep the static deployment's browser-critical MIME contract explicit."""

from pathlib import Path


REQUIRED = {
    "/": "text/html; charset=UTF-8",
    "/index.html": "text/html; charset=UTF-8",
    "/sw.js": "application/javascript; charset=UTF-8",
    "/manifest.webmanifest": "application/manifest+json; charset=UTF-8",
    "/assets/*.js": "application/javascript; charset=UTF-8",
    "/assets/*.css": "text/css; charset=UTF-8",
    "/icon-*.svg": "image/svg+xml",
}


def parse_headers(path: Path) -> dict[str, str]:
    rules: dict[str, str] = {}
    current: str | None = None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if raw[:1].isspace():
            if current is None or ":" not in line:
                raise AssertionError(f"invalid header line: {raw!r}")
            name, value = line.split(":", 1)
            if name.strip().lower() == "content-type":
                rules[current] = value.strip()
            continue
        current = line
    return rules


def main() -> int:
    paths = [Path("public/_headers"), Path("dist/_headers")]
    for path in paths:
        assert path.is_file(), f"missing {path}"
        observed = parse_headers(path)
        for pattern, expected in REQUIRED.items():
            assert observed.get(pattern) == expected, (
                f"{path}: {pattern} must map to {expected!r}, "
                f"got {observed.get(pattern)!r}"
            )
    config = Path("wrangler.jsonc").read_text(encoding="utf-8")
    assert '"name": "twogether"' in config
    assert '"directory": "./dist"' in config
    assert '"binding": "ASSETS"' in config
    assert '"not_found_handling": "single-page-application"' in config
    assert '"run_worker_first": false' in config
    assert Path("cloudflare/twogether-assets.mjs").is_file()
    print("[PASS] Static asset MIME contract is explicit in source and dist")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
