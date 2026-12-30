from pathlib import Path
import numpy as np
from PIL import Image


def srgb_channel_to_linear(c: np.ndarray) -> np.ndarray:
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def linear_to_srgb_channel(lin: np.ndarray) -> np.ndarray:
    lin = np.clip(lin, 0.0, 1.0)
    return np.where(lin <= 0.0031308, lin * 12.92, 1.055 * (lin ** (1.0 / 2.4)) - 0.055)


def hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    h = hex_color.strip().lstrip("#")
    if len(h) != 6:
        raise ValueError(f"Expected 6-digit hex color, got: {hex_color}")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def rgb_to_hex(rgb: np.ndarray | tuple[float, float, float]) -> str:
    r, g, b = [int(round(max(0.0, min(255.0, float(v))))) for v in rgb]
    return f"#{r:02X}{g:02X}{b:02X}"


def relative_luminance(hex_color: str) -> float:
    c = np.asarray(hex_to_rgb(hex_color), dtype=float) / 255.0
    lin = srgb_channel_to_linear(c)
    return float(0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2])


def contrast_ratio(hex1: str, hex2: str) -> float:
    l1, l2 = relative_luminance(hex1), relative_luminance(hex2)
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def wcag_status(ratio: float, threshold: float | None) -> str:
    if threshold is None:
        return "DECORATIVE (skip)"
    return "PASS" if ratio >= threshold else "FAIL"


CVD_MATRICES = {
    "Protanopia": np.array([
        [0.152286, 1.052583, -0.204868],
        [0.114503, 0.786281,  0.099216],
        [-0.003882, -0.048116, 1.051998],
    ]),
    "Deuteranopia": np.array([
        [0.367322, 0.860646, -0.227968],
        [0.280085, 0.672501,  0.047413],
        [-0.011820, 0.042940,  0.968881],
    ]),
    "Tritanopia": np.array([
        [1.255528, -0.076749, -0.178779],
        [-0.078411, 0.930809,  0.147602],
        [0.004733,  0.691367,  0.303900],
    ]),
}


def simulate_cvd(hex_color: str, matrix: np.ndarray) -> str:
    rgb = np.asarray(hex_to_rgb(hex_color), dtype=float) / 255.0
    lin = srgb_channel_to_linear(rgb)
    sim_lin = np.clip(matrix @ lin, 0.0, 1.0)
    return rgb_to_hex(linear_to_srgb_channel(sim_lin) * 255.0)


def print_top_colors(image_path: Path, n: int = 6) -> None:
    if not image_path.exists():
        print(f"  [MISSING] {image_path}")
        return
    img = Image.open(image_path).convert("RGB")
    arr = np.asarray(img, dtype=np.uint8).reshape(-1, 3)
    colors, counts = np.unique(arr, axis=0, return_counts=True)
    order = np.argsort(-counts)[:n]
    total = len(arr)
    print(f"  Top {n} colors in {image_path}:")
    for (r, g, b), c in zip(colors[order], counts[order]):
        print(f"    #{r:02X}{g:02X}{b:02X}  ({100.0 * c / total:5.2f}%)")


CHARTS = [
    {
        "name": "Chart 1: Matplotlib two-panel",
        "file": Path("charts/02-mpl-annual-final.png"),
        "pairs": [
            ("Text / white", "#000000", "#FFFFFF", 4.5),
            ("Spines / white", "#000000", "#FFFFFF", 3.0),
            ("Blue / white", "#4472C4", "#FFFFFF", 3.0),
            ("Orange / white", "#8A3B08", "#FFFFFF", 3.0),
            ("Gridlines / white", "#E7E7E7", "#FFFFFF", None),
        ],
        "cvd_colors": {
            "Blue": "#4472C4",
            "Orange": "#8A3B08",
            "Text": "#000000",
        },
        "bg": "#FFFFFF",
    },
    {
        "name": "Chart 2: Datawrapper tournaments",
        "file": Path("charts/03-dw-tournaments-final.png"),
        "pairs": [
            ("Title / white", "#000000", "#FFFFFF", 4.5),
            ("Subtitle / white", "#181818", "#FFFFFF", 4.5),
            ("Axis text / white", "#888888", "#FFFFFF", 4.5),
            ("Bars / white", "#1287ad", "#FFFFFF", 3.0),
            ("Gridlines / white", "#E7E7E7", "#FFFFFF", None),
        ],
        "cvd_colors": {"Bars": "#1287ad", "Text": "#000000"},
        "bg": "#FFFFFF",
    },
]


def main() -> None:
    for chart in CHARTS:
        print(f"\n=== {chart['name']} ===")
        print_top_colors(chart["file"])

        print("  Contrast (no rounding up):")
        for label, fg, bg, req in chart["pairs"]:
            ratio = contrast_ratio(fg, bg)
            ref = "decor" if req is None else f"{req:.1f}:1"
            print(f"    {label:20s} {fg} on {bg} -> {ratio:6.3f}:1  (ref {ref})  [{wcag_status(ratio, req)}]")

        print("  CVD simulation (vs white):")
        for cvd_name, mat in CVD_MATRICES.items():
            parts = []
            for label, col in chart["cvd_colors"].items():
                sim = simulate_cvd(col, mat)
                r = contrast_ratio(sim, chart["bg"])
                parts.append(f"{label}={sim} ({r:.2f}:1)")
            print(f"    {cvd_name:14s} " + " | ".join(parts))


if __name__ == "__main__":
    main()