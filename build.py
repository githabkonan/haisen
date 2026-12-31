#!/usr/bin/env python3
"""CCNA のページ(index.html = kazuya89318 用)と電気工事士のページ(denko/index.html = denkoulife 用)を作る。python3 build.py
本文は pages/。名前と対応OSは App Store の実データから取る。値段の数字は出さない(konan 2026-12-30)。1本でも取れなければ何も書かずに止まる。"""
import json, html, os, re, hashlib, urllib.request
D = os.path.dirname(os.path.abspath(__file__)); rd = lambda p: open(f"{D}/{p}", encoding="utf-8").read()
PAGES = [
 dict(KEY="ccna", id=6808085723, out="index.html", ROOT="", OG="og.jpg", THEME="#7c2d22", FONT="Shippori+Mincho+B1:wght@700", SHORT="CCNA試験対策", TITLE="CCNA対策アプリ", DESC="CCNA 200-301 の試験対策アプリ。2月2日までの範囲と、2月3日からの新しい範囲の両方に対応。", ORG="Cisco Systems, Inc. ", TM="CCNA は Cisco Systems, Inc. の登録商標です。"),
 dict(KEY="denko", id=6846133897, out="denko/index.html", ROOT="../", OG="og_denko.jpg", THEME="#17212b", FONT="IBM+Plex+Sans+JP:wght@700", SHORT="電工ライフ", TITLE="電気工事士のアプリ", DESC="第二種電気工事士から第一種、電気工事施工管理技士までの道筋と、第二種の学科・技能の練習。", ORG="一般財団法人 電気技術者試験センター", TM=""),
]
live = {r["trackId"]: r for r in json.load(urllib.request.urlopen("https://itunes.apple.com/lookup?country=jp&id=" + ",".join(str(p["id"]) for p in PAGES), timeout=30))["results"]}
miss = [p["KEY"] for p in PAGES if p["id"] not in live]
if miss: raise SystemExit(f"App Store に無いアプリ: {miss}")
T = rd("template.html"); done = []
for p in PAGES:
    r = live[p["id"]]
    v = dict(p, NAME=html.escape(r["trackName"]), OS=re.sub(r"\.0$", "", r["minimumOsVersion"]), VER=hashlib.md5(rd("style.css").encode()).hexdigest()[:8],
             URL=f"https://apps.apple.com/jp/app/id{p['id']}?pt=128934847&amp;ct=haisen&amp;mt=8")
    t = T.replace("{{BODY}}", rd(f"pages/{p['KEY']}.html"))
    for k, x in v.items(): t = t.replace("{{" + k + "}}", str(x))
    assert "{{" not in t, re.findall(r"{{\w+", t)
    done.append((p["out"], t))
os.makedirs(f"{D}/denko", exist_ok=True)
for o, t in done: open(f"{D}/{o}", "w", encoding="utf-8").write(t)
print("OK", [o for o, _ in done])
