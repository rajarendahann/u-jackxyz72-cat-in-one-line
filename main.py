import os
import pathlib
import shutil
import sys

def main():
    src = pathlib.Path(os.environ.get('MAKEFUN_BOT_DIR', '.')) / 'entry.txt'
    if not src.exists():
        print(f"Error: entry.txt not found at {src}", file=sys.stderr)
        sys.exit(1)
    out_dir = pathlib.Path('/output')
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / 'entry.txt'
    shutil.copy(src, dst)
    text = dst.read_text(encoding='utf-8')
    print(text)
    print(len(text.encode('utf-8')))

if __name__ == '__main__':
    main()
