import os
from pathlib import Path

LINE = "I kept the left sock as rent: you feed me muddy jeans at midnight, lose the detergent cap weekly, and that sock looked at my drum like it owned the place."

def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
