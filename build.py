#!/usr/bin/env python3
"""CCNA・電気工事士のアプリのページを作る。python3 build.py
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
<div class="head"><img src="icons/{a["key"]}.jpg" width="180" height="180" alt=""><div><h3>{e(live[a["id"]]["trackName"])}</h3><span class="get">App Storeで入手</span></div></div>
<p>{e(a["for"])}</p><ul>{sp}</ul></a></section>'''
t = open(f"{D}/template.html", encoding="utf-8").read().replace("{{ITEMS}}", "\n".join(map(item, apps)))
assert "{{" not in t
open(f"{D}/index.html", "w", encoding="utf-8").write(t); print("OK", len(apps), "本")
