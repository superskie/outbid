"""Build data/corpus.txt from public-domain Project Gutenberg books (~20 MB).

The Gutenberg header/footer is stripped; text is reduced to printable ASCII so
the character vocabulary stays small (~95 symbols).
  python3 trainer/build_corpus.py
"""

import os
import re
import time
import urllib.request

BOOKS = {
    100: "Complete Works of Shakespeare",
    2600: "War and Peace",
    1184: "The Count of Monte Cristo",
    135: "Les Miserables",
    2701: "Moby Dick",
    145: "Middlemarch",
    996: "Don Quixote",
    1342: "Pride and Prejudice",
    98: "A Tale of Two Cities",
    1400: "Great Expectations",
}

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def xmission(b, suffix):
    d = str(b)
    path = "/".join(d[:-1]) + "/" + d if len(d) > 1 else "0/" + d
    return f"https://mirrors.xmission.com/gutenberg/{path}/{d}{suffix}.txt"


MIRRORS = [
    lambda b: xmission(b, "-0"),
    lambda b: xmission(b, ""),
    lambda b: xmission(b, "-8"),
    "https://www.gutenberg.org/cache/epub/{b}/pg{b}.txt",
    "https://www.gutenberg.org/files/{b}/{b}-0.txt",
    "https://gutenberg.pglaf.org/cache/epub/{b}/pg{b}.txt",
    "https://aleph.gutenberg.org/cache/epub/{b}/pg{b}.txt",
]


def fetch(bid):
    last = None
    for attempt in range(1):
        for m in MIRRORS:
            try:
                url = m(bid) if callable(m) else m.format(b=bid)
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 outbid/0.1"})
                return urllib.request.urlopen(req, timeout=40).read()
            except Exception as e:  # noqa: BLE001 - try the next mirror
                last = e
        time.sleep(5)
    raise RuntimeError(f"book {bid}: {last}")


def strip_gutenberg(t):
    s = re.search(r"\*\*\* ?START OF (THE|THIS) PROJECT GUTENBERG.*?\*\*\*", t)
    e = re.search(r"\*\*\* ?END OF (THE|THIS) PROJECT GUTENBERG", t)
    return t[s.end() if s else 0:e.start() if e else len(t)]


def clean(t):
    t = t.replace("\r\n", "\n").replace("\u2019", "'").replace("\u2018", "'")
    t = t.replace("\u201c", '"').replace("\u201d", '"').replace("\u2014", "--").replace("\u2013", "-")
    t = "".join(c for c in t if c == "\n" or 32 <= ord(c) < 127)
    return re.sub(r"\n{3,}", "\n\n", t)


def main():
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    parts = []
    for bid, title in BOOKS.items():
        raw = fetch(bid)
        txt = clean(strip_gutenberg(raw.decode("utf-8", "ignore")))
        print(f"{bid:5d} {title:32s} {len(txt)/1e6:5.2f} MB")
        parts.append(txt)
    out = "\n\n".join(parts)
    open(os.path.join(ROOT, "data", "corpus.txt"), "w").write(out)
    print(f"total {len(out)/1e6:.2f} MB, vocab {len(set(out))}")


if __name__ == "__main__":
    main()
