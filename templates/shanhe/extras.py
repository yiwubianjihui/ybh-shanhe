"""Optional display families. No system installation; no network at build time."""
import argparse
import hashlib
import json
import re
from io import BytesIO
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from zipfile import ZipFile

folder = Path(__file__).resolve().parent
fonts = folder / "fonts"
catalog = json.loads((folder / "catalog.json").read_text("utf8"))
for key, row in catalog.items():
    if not re.fullmatch("[a-z]+", key) or not re.fullmatch(r"[a-zA-Z0-9._-]+\.(otf|ttf)", row["file"]):
        raise ValueError(key)


def fetch(key):
    row = catalog[key]
    fonts.mkdir(exist_ok=True)
    output = fonts / row["file"]
    source = fonts / (key + "-variable.ttf")
    if output.exists() and hashlib.sha256(output.read_bytes()).hexdigest() == row.get("localHash", row["sha256"]):
        return
    if not row["url"].startswith("https://"):
        raise ValueError(row["url"])
    if row.get("axes") and source.exists():
        data = source.read_bytes()
    else:
        import requests
        with requests.get(row["url"], timeout=(10, 45)) as response:
            response.raise_for_status()
            data = response.content
    if hashlib.sha256(data).hexdigest() != row["sha256"]:
        raise ValueError("Upstream changed: " + key)
    if row.get("member"):
        with ZipFile(BytesIO(data)) as archive:
            data = archive.read(row["member"])
    if row.get("axes"):
        from fontTools.ttLib import TTFont
        from fontTools.varLib.instancer import instantiateVariableFont
        if not source.exists():
            source.write_bytes(data)
        buf = BytesIO()
        with TTFont(BytesIO(data), recalcTimestamp=False) as vf:
            instantiateVariableFont(vf, row["axes"]).save(buf)
        data = buf.getvalue()
    if output.exists() and output.read_bytes() != data:
        raise ValueError("Different local font, move aside before updating: " + output.name)
    output.write_bytes(data)


def commands(selected, full):
    lines = [r"\xeCJKsetup{AutoFallBack=true}"]
    for key in sorted(selected):
        entry = catalog[key]
        filename = entry["file"]
        if not (fonts / filename).is_file():
            raise SystemExit("Run python templates/shanhe/extras.py " + key)
        macro = "YBH" + key
        if entry["kind"] == "latin":
            lines.append(r"\newfontfamily\%s[Path=fonts/]{%s}" % (macro, filename))
            continue
        lines.append(r"\newCJKfontfamily\%sCJK[Path=fonts/]{%s}" % (macro, filename))
        lines.append(r"\newfontfamily\%sWest[Path=fonts/]{%s}" % (macro, filename))
        pair = r"\%sWest" % macro
        chain = []
        if key == "iansui":
            if not (fonts / "LXGWWenKaiTC-Regular.ttf").is_file():
                raise SystemExit("Iansui needs LXGWWenKaiTC. Run python templates/shanhe/fetch_fonts.py")
            chain.append("[Path=fonts/]LXGWWenKaiTC-Regular.ttf")
            pair = r"\wkLatin" if full else r"\sffamily"
        if full:
            import os
            win = Path(os.environ["WINDIR"]) / "Fonts"
            chain += [r"[Path=\WF]" + n for n in ("PlangothicP1-Regular.otf", "PlangothicP2-Regular.otf") if (win / n).is_file()]
        chain.append("FandolHei-Regular.otf")
        lines.append(r"\setCJKfallbackfamilyfont{%sCJK}{%s}" % (macro, ",".join(chain)))
        lines.append(r"\newcommand\%s{%s\upshape\%sCJK}" % (macro, pair, macro))
        if key == "iansui":
            lines[-1] = r"\newcommand\YBHiansui{\upshape\YBHiansuiCJK}"
            lines.append(r"\newcommand\YBHWKtw{%s\YBHiansuiCJK}" % pair)
    return lines


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("families", nargs="*", help=", ".join(catalog))
    args = parser.parse_args()
    errors = []
    selected = list(dict.fromkeys(args.families or catalog))
    if not set(selected).issubset(catalog):
        parser.error("Unknown family")
    with ThreadPoolExecutor(max_workers=4) as pool:
        jobs = {k: pool.submit(fetch, k) for k in selected}
        for k, job in jobs.items():
            try:
                job.result()
                print("Ready", k, flush=True)
            except Exception as exc:
                errors.append((k, str(exc)))
    if errors:
        raise SystemExit(str(errors))
