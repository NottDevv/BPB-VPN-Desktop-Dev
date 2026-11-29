from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
MAIN_PNG = ROOT / "images" / "icon" / "NotDev-VPN.png"
CONNECTED_PNG = ROOT / "images" / "icon" / "Tray-Connected.png"
ICO = ROOT / "windows" / "runner" / "resources" / "app_icon.ico"

SIZES = [(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]


def prepare_icon(path: Path) -> Image.Image:
    if not path.is_file():
        raise SystemExit(f"Icon source is missing: {path}")
    with Image.open(path) as source:
        image = source.convert("RGBA")
    # Preserve the supplied artwork and transparency; fit it without cropping or redesigning.
    image.thumbnail((256, 256), Image.Resampling.LANCZOS)
    canvas = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    canvas.alpha_composite(image, ((256 - image.width) // 2, (256 - image.height) // 2))
    if canvas.getchannel("A").getbbox() is None:
        raise SystemExit(f"Icon source is fully transparent: {path}")
    return canvas


main_icon = prepare_icon(MAIN_PNG)
connected_icon = prepare_icon(CONNECTED_PNG)

ICO.parent.mkdir(parents=True, exist_ok=True)
main_icon.save(ICO, format="ICO", sizes=SIZES)
connected_ico = ICO.with_name("app_icon_connected.ico")
connected_icon.save(connected_ico, format="ICO", sizes=SIZES)

print(f"Generated app, taskbar, and disconnected tray icon from: {MAIN_PNG}")
print(f"Generated connected tray icon from: {CONNECTED_PNG}")
