"""Show changed JSON paths without printing leaf values."""
import argparse
import json
from pathlib import Path


def changes(old, new, path=""):
    if type(old) is type(new) and isinstance(old, (dict, list)):
        if isinstance(old, list):
            old, new = dict(enumerate(old)), dict(enumerate(new))
        for key in sorted(old.keys() | new.keys()):
            token = str(key).replace("~", "~0").replace("/", "~1")
            child = f"{path}/{token}"
            if key not in old:
                yield "+", child
            elif key not in new:
                yield "-", child
            else:
                yield from changes(old[key], new[key], child)
    elif type(old) is not type(new) or old != new:
        yield "~", path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs=2, type=Path)
    args = parser.parse_args()
    try:
        before, after = (json.loads(p.read_text(encoding="utf-8-sig")) for p in args.files)
        for symbol, pointer in changes(before, after):
            print(symbol, json.dumps(pointer, ensure_ascii=False))
    except (OSError, ValueError, RecursionError) as error:
        parser.error(str(error))
