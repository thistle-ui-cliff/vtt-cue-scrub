import re, sys
lines = sys.stdin.read().splitlines()
kept = [l.strip() for l in lines if l.strip() and not l.startswith("WEBVTT") and not re.match(r"^\d{2}:\d{2}", l)]
if not kept:
    print("error: no subtitle text found", file=sys.stderr)
    sys.exit(1)
print("\n".join(kept))
print(f"cleaned_lines={len(kept)}", file=sys.stderr)