import os
from pathlib import Path

JOKE = "I accepted a 30-minute 'Quick Chat' invite with no agenda, no location, and my manager's manager cc'd — so it's either a promotion or an ambush."

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
