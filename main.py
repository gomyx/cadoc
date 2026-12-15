"""cadoc - host ascii for URLs, in Python"""
import sys

def run(args: list[str]) -> int:
    print("cadoc: host-ascii ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
