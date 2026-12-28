"""이미 나간 판(docs/index.html, docs/archive/*.html)에 지금 template.html 의 머리와 스타일을 입힌다.

본문(<main>)과 날짜·기준 글은 나간 그대로 옮긴다. 가격을 다시 읽지 않으므로 숫자가 바뀌지 않는다. 여러 번 돌려도 결과가 같다.
    python tools/restyle_docs.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
rd = lambda p: p.read_bytes().decode("utf-8").replace("\r\n", "\n")
T = rd(ROOT / "template.html")
one = lambda pat, s: re.search(pat, s, re.S).group(1)
n = 0
for f in sorted((ROOT / "docs" / "archive").glob("20??-??-??.html")) + [ROOT / "docs" / "index.html"]:
    old = rd(f)
    main = one(r'(<main class="wrap">.*?</main>)', old)
    page = T[:T.index('<main class="wrap">')] + "{{MAIN}}" + T[T.index("</main>") + 7:]
    date, basis = one(r'<div class="basis">(.*?)</div>', old).split("<br>", 1)
    for k, v in {"{{VERDICT}}": one(r'<meta name="description" content="(.*?) — 결정', old), "{{DATE}}": date, "{{BASIS}}": basis,
                 "{{BASE}}": "../" if f.parent.name == "archive" else "", "{{MAIN}}": main}.items():
        page = page.replace(k, v)
    assert "{{" not in page.replace(main, ""), f
    f.write_bytes(page.encode("utf-8")); n += 1
print("다시 입힘:", n)
