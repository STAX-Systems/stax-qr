import zipfile
from pathlib import Path

ROOT_DIR = Path(__file__).parent
OUTPUT_DIR = ROOT_DIR / "dist"
INDEX_FILE = ROOT_DIR / "index.html"
CSS_FILE = ROOT_DIR / "style.css"
JS_FILE = ROOT_DIR / "app.js"
JSZIP_FILE = ROOT_DIR / "jszip.min.js"
QR_FILE = ROOT_DIR / "qrcode-generator.js"
QR_UTF8_FILE = ROOT_DIR / "qrcode-generator-utf8.js"
SHARED_DIR = ROOT_DIR.parent / "shared"


def read_utf8(path: Path) -> str:
    if not path.is_file():
        raise SystemExit(f"Missing UTF-8 source file: {path}")
    return path.read_text(encoding="utf-8")


def inline_tag(html: str, needle: str, replacement: str, label: str) -> str:
    if needle not in html:
        raise SystemExit(f"Markup is missing {label}")
    return html.replace(needle, replacement, 1)


def build():
    print("STAX QR local build")
    print("Author: Alan Woodyard")
    OUTPUT_DIR.mkdir(exist_ok=True)

    html = read_utf8(INDEX_FILE)
    css = read_utf8(CSS_FILE)
    js = read_utf8(JS_FILE)
    jszip = read_utf8(JSZIP_FILE)
    qr = read_utf8(QR_FILE)
    qr_utf8 = read_utf8(QR_UTF8_FILE)

    html = inline_tag(
        html,
        '<script src="jszip.min.js"></script>',
        f"<script>\n{jszip}\n</script>",
        "jszip.min.js",
    )
    html = inline_tag(
        html,
        '<script src="qrcode-generator.js"></script>',
        f"<script>\n{qr}\n</script>",
        "qrcode-generator.js",
    )
    html = inline_tag(
        html,
        '<script src="qrcode-generator-utf8.js"></script>',
        f"<script>\n{qr_utf8}\n</script>",
        "qrcode-generator-utf8.js",
    )

    for name in ("storefront.js", "payment.js"):
        needle = f'<script src="../shared/{name}"></script>'
        shared = SHARED_DIR / name
        if needle not in html:
            continue
        if shared.is_file():
            html = html.replace(needle, f"<script>\n{read_utf8(shared)}\n</script>", 1)
        else:
            html = html.replace(needle, "", 1)

    html = inline_tag(
        html,
        '<link rel="stylesheet" href="style.css">',
        f"<style>\n{css}\n</style>",
        "style.css",
    )
    html = inline_tag(
        html,
        '<script type="module" src="app.js"></script>',
        f'<script type="module">\n{js}\n</script>',
        "app.js",
    )

    if 'charset="UTF-8"' not in html:
        raise SystemExit("Built markup is missing a UTF-8 charset.")
    if "stringToBytesFuncs['UTF-8']" not in html:
        raise SystemExit("Built markup is missing the UTF-8 QR byte encoder.")

    single_file_path = OUTPUT_DIR / "BulkQRGenerator.html"
    single_file_path.write_text(html, encoding="utf-8", newline="\n")
    print(f"Wrote {single_file_path.name} ({single_file_path.stat().st_size / 1024:.1f} KB)")

    zip_path = OUTPUT_DIR / "BulkQRGenerator-v1.zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(single_file_path, arcname="BulkQRGenerator.html")
    print(f"Wrote {zip_path.name}")


if __name__ == "__main__":
    build()
