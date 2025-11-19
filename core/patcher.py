from pathlib import Path

def apply_patches(file_path, patches):
    file = Path(file_path)
    lines = file.read_text().splitlines()

    patches_sorted = sorted(patches, key=lambda p: p["start_line"], reverse=True)

    for p in patches_sorted:
        start = p["start_line"] - 1
        end = p["end_line"]
        replacement = p["replacement"]
        lines[start:end] = replacement

    file.write_text("\n".join(lines), encoding="utf-8")
