# Fortune in One Breath

A single fortune-cookie line for a person living in 2026, entered in the make.fun bounty
[Fortune in One Breath](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626).

## The fortune

> Your feed will outlive you; log off and go live while you still can.

The image lands first — a feed that outlives its reader — and the counsel
follows: log off, go live, while there is still time.

## How it works

`main.py` writes the fortune to `/output/entry.txt`. Nothing else — no network,
no dependencies, deterministic.

```sh
python3 main.py
cat /output/entry.txt
```

Verified locally with `python3 main.py` — the fortune lands in `/output/entry.txt` unchanged. Entry length: 68 characters (limit 80).
