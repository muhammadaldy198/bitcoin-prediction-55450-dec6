from pathlib import Path

ENTRY = (
    "BTC closes Dec 6 at $55,450: half the $58,857-to-$52,033 flush retraced "
    "($52,033+$3,412). $1.8B of long liquidations and negative funding squeeze "
    "shorts, while $190M ETF inflow ended 10 outflow days; broken $55,500 caps "
    "it. Wrong under $52,000 toward $49,665."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    assert ENTRY.strip()
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        local = Path("output")
        local.mkdir(parents=True, exist_ok=True)
        (local / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
