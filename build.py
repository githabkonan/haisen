#!/usr/bin/env python3
"""CCNA のページ(index.html = kazuya89318 用)と電気工事士のページ(denko/index.html = denkoulife 用)・語学のページ(gogaku/index.html = quan171718 用)・ワンライフのページ(onelife/index.html = sakuttotyokobi 用)・健康と睡眠のページ(kenko/index.html = martaupeace 用)・TASK LEVELING のページ(task/index.html = unknownfreedom.1 用)を作る。python3 build.py
本文は pages/。名前は App Store の実データから取る。値段の数字は出さない(konan 2026-12-30)。1本でも取れなければ何も書かずに止まる。"""
import json, html, os, re, hashlib, urllib.request, datetime
D = os.path.dirname(os.path.abspath(__file__)); rd = lambda p: open(f"{D}/{p}", encoding="utf-8").read()
# 文面は日付で切り替わる(毎日 daily.yml が作り直す)。本文の <!--if a b-->…<!--end--> は、その時期だけ残る。TODAY=2027-02-03 で先の日の見え方を試せる
TODAY = os.environ.get("TODAY") or datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).date().isoformat()
CC = "a" if TODAY <= "2027-02-02" else "b"  # v2.0 は 2/3 から
DE = "a" if TODAY <= "2027-07-18" else "b"  # 令和9年度上期の技能試験は 7/17・18
PAGES = [
 dict(KEY="ccna", id=6808085723, out="index.html", ROOT="", OG="og.jpg", TITLE="CCNA試験対策 200-301（v2.0対応）", PH=CC, DESC="新しいCCNA（v2.0）の29項目すべてに章があるiPhoneアプリ。", ORG="このアプリの開発元のページです。Cisco Systems, Inc. とは関係ありません。CCNA は同社の登録商標です。"),
 dict(KEY="denko", id=6846133897, out="denko/index.html", ROOT="../", OG="og_denko.jpg", TITLE="電工ライフ", PH=DE, DESC="電気工事士と電気工事施工管理技士の試験対策アプリ。第二種・第一種の学科、2級・1級の第一次検定、第二種の技能が入っています。", ORG="このアプリの開発元のページです。"),
 dict(KEY="gogaku", id=6791685174, id2=6793410091, out="gogaku/index.html", ROOT="../", OG="og_gogaku.jpg", TITLE="ひたすら英単語・韓国語脳トレーナー", PH="a", DESC="英単語を1画面1語でめくるアプリと、ハングルの読み方から始める韓国語アプリ。", ORG="このアプリの開発元のページです。"),
 dict(KEY="onelife", id=6823197281, out="onelife/index.html", ROOT="../", OG="og_onelife.jpg", TITLE="ワンライフ：80億分の1の人生", PH="a", DESC="どこかに生まれた1人の一生を、最初から最後まで見届けるシミュレーションゲーム。", ORG="このアプリの開発元のページです。"),
 dict(KEY="kenko", id=6782221037, id2=6803121721, out="kenko/index.html", ROOT="../", OG="og_kenko.jpg", TITLE="睡眠改善・BIO HACK", PH="a", DESC="眠りを見直すアプリと、健康年齢が分かるアプリ。", ORG="このアプリの開発元のページです。"),
 dict(KEY="task", id=6791684373, out="task/index.html", ROOT="../", OG="og_task.jpg", TITLE="TASK LEVELING", PH="a", DESC="やる事をゲームにするアプリ。", ORG="このアプリの開発元のページです。"),
]
live = {r["trackId"]: r for r in json.load(urllib.request.urlopen("https://itunes.apple.com/lookup?country=jp&id=" + ",".join(str(p[k]) for p in PAGES for k in ("id", "id2") if k in p), timeout=30))["results"]}
miss = [p["KEY"] for p in PAGES if p["id"] not in live or p.get("id2", p["id"]) not in live]
if miss: raise SystemExit(f"App Store に無いアプリ: {miss}")
T = rd("template.html"); done = []
for p in PAGES:
    r = live[p["id"]]
    css = "shop.css" if p["KEY"] in ("kenko", "task", "onelife") else "style.css"
    fonts = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Marcellus&family=Zen+Kaku+Gothic+New&family=Zen+Old+Mincho&display=swap">\n' if css == "shop.css" else ""
    v = dict(p, CSS=css, FONTS=fonts, NAME=html.escape(r["trackName"]).replace("200-301", "200\u2011301"), VER=hashlib.md5(rd(css).encode()).hexdigest()[:8],
             URL=f"https://apps.apple.com/jp/app/id{p['id']}?pt=128934847&amp;ct=haisen&amp;mt=8",
             URL2=f"https://apps.apple.com/jp/app/id{p.get('id2', p['id'])}?pt=128934847&amp;ct=haisen&amp;mt=8")
    t = T.replace("{{BODY}}", re.sub(r"<!--if ([a-z ]+)-->\n?(.*?)<!--end-->\n?", lambda m: m[2] if p["PH"] in m[1].split() else "", rd(f"pages/{p['KEY']}.html"), flags=re.S))
    for k, x in v.items(): t = t.replace("{{" + k + "}}", str(x))
    assert "{{" not in t, re.findall(r"{{\w+", t)
    # 買う人に不利な印象を与える但し書きは公開しない(konan 2027-01-03)。Cisco の商標の一文だけは残す
    bad = re.findall(r"追加購入|別売|公式(?:の)?アプリでは|非公式|診断ではありません|診断や治療|医師にご相談|端末の中だけ|(?<!Inc\. とは)関係ありません|入っていません|未収録", re.sub(r"<script.*?</script>", "", t, flags=re.S))
    if bad: raise SystemExit(f"{p['KEY']}: 但し書きが入っている {bad}")
    done.append((p["out"], t))
for d in ("denko", "gogaku", "onelife", "kenko", "task"): os.makedirs(f"{D}/{d}", exist_ok=True)
for o, t in done: open(f"{D}/{o}", "w", encoding="utf-8").write(t)
print("OK", [o for o, _ in done])
