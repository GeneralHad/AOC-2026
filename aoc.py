import sys
from pathlib import Path
import urllib.request

YEAR = 2026
CACHE = Path(__file__).parent / "inputs"
SESSION = (Path(__file__).parent / ".aoc_session").read_text().strip()

def get_input(day: int, year: int = YEAR) -> str:
    """Download the input once, then read it from the local cache."""
    CACHE.mkdir(exist_ok=True)
    path = CACHE / f"{year}_day{day:02d}.txt"
    if not path.exists():
        req = urllib.request.Request(
            f"https://adventofcode.com/{year}/day/{day}/input",
            headers={
                "Cookie": f"session={SESSION}",
                "User-Agent": "github.com/YOUR_USERNAME/YOUR_REPO by you@example.com",
            },
        )
        with urllib.request.urlopen(req) as r:
            path.write_text(r.read().decode())
    return path.read_text()

if __name__ == "__main__":
    day = int(sys.argv[1])
    print(get_input(day)[:500])