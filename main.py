"""hixaz: compact net utility for spf flatten (python)"""
import sys

def run(args: list[str]) -> int:
    print("hixaz: spf-flatten ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
