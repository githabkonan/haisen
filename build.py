#!/usr/bin/env python3
"""CCNA のページ(index.html = kazuya89318 用)と電気工事士のページ(denko/index.html = denkoulife 用)を作る。python3 build.py
名前は App Store の実データから取る。値段の数字は出さない(konan 2026-12-30)。1本でも取れなければ何も書かずに止まる。"""
import json, html, os, urllib.request
D = os.path.dirname(os.path.abspath(__file__)); e = html.escape
apps = json.load(open(f"{D}/apps.json", encoding="utf-8"))
ids = ",".join(str(a["id"]) for a in apps)
live = {r["trackId"]: r for r in json.load(urllib.request.urlopen(f"https://itunes.apple.com/lookup?id={ids}&country=jp", timeout=30))["results"]}
miss = [a["key"] for a in apps if a["id"] not in live]
if miss: raise SystemExit(f"App Store に無いアプリ: {miss}")
def item(a):
    u = f"https://apps.apple.com/jp/app/id{a['id']}?pt=128934847&amp;ct=haisen&amp;mt=8"
    sp = "".join(f"<li>{e(s)}</li>" for s in a["spec"])
    return f'''<section class="run {a["key"]}"><div class="wire" aria-hidden="true"><i></i><i></i></div>
<a href="{u}"><h2>{e(a["h2"])}</h2>
<div class="head"><img src="{{ROOT}}icons/{a["key"]}.jpg" width="180" height="180" alt=""><div><h3>{e(live[a["id"]]["trackName"])}</h3><span class="get">App Storeで入手</span></div></div>
<p>{e(a["for"])}</p><ul>{sp}</ul></a></section>'''
T = open(f"{D}/template.html", encoding="utf-8").read(); by = {a["key"]: a for a in apps}
PAGES = [
 dict(key="ccna", out="index.html", ROOT="", PATH="", OG="og.jpg", TITLE="CCNA対策アプリ", DESC="CCNA 200-301 の試験対策アプリ。", ORG="Cisco Systems, Inc. ", TM="CCNA は Cisco Systems, Inc. の登録商標です。"),
 dict(key="denko", out="denko/index.html", ROOT="../", PATH="denko/", OG="og_denko.jpg", TITLE="電気工事士のアプリ", DESC="第二種電気工事士から第一種、電気工事施工管理技士までの道筋と、第二種の学科・技能の練習。", ORG="一般財団法人 電気技術者試験センター", TM=""),
]
os.makedirs(f"{D}/denko", exist_ok=True)
for p in PAGES:
    t = T.replace("{{ITEMS}}", item(by[p["key"]]).replace("{ROOT}", p["ROOT"])).replace("{{ICON}}", p["key"])
    for k in ("ROOT", "PATH", "OG", "TITLE", "DESC", "ORG", "TM"): t = t.replace("{{" + k + "}}", p[k])
    assert "{{" not in t and "{ROOT}" not in t
    open(f"{D}/{p['out']}", "w", encoding="utf-8").write(t)
print("OK", [p["out"] for p in PAGES])
