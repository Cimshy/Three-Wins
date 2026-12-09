import json, re, io, sys, os

SRC = os.path.join(os.path.dirname(__file__), "_v1", "index.html")
TPL = os.path.join(os.path.dirname(__file__), "template2.html")
OUT = os.path.join(os.path.dirname(__file__), "三格窗-v3.html")

if not os.path.exists(SRC):
    SRC = os.path.join(os.path.dirname(__file__), "v1", "index.html")

# 可选：--out 指定输出路径（CI 里用来生成 dist/index.html）
if "--out" in sys.argv:
    OUT = sys.argv[sys.argv.index("--out") + 1]

html = io.open(SRC, encoding="utf-8").read()

def grab(name):
    m = re.search(r"const\s+" + name + r"\s*=\s*", html)
    if not m:
        raise SystemExit("not found: " + name)
    i = m.end()
    open_ch = html[i]
    close_ch = "]" if open_ch == "[" else "}"
    depth = 0
    in_str = False
    quote = ""
    esc = False
    j = i
    while j < len(html):
        c = html[j]
        if in_str:
            if esc:
                esc = False
            elif c == "\\":
                esc = True
            elif c == quote:
                in_str = False
        else:
            if c in "\"'":
                in_str = True
                quote = c
            elif c in "[{":
                depth += 1
            elif c in "]}":
                depth -= 1
                if depth == 0:
                    j += 1
                    break
        j += 1
    return html[i:j]

data = {}
for k in ["MEMES", "EMO_SRC", "EMO", "STORIES"]:
    raw = grab(k)
    data[k] = json.loads(raw)
    print(k, len(data[k]))

EXTRA = os.path.join(os.path.dirname(__file__), "extra_data.json")
if os.path.exists(EXTRA):
    ex = json.load(io.open(EXTRA, encoding="utf-8"))
    data["EMO_SRC"].update(ex.get("emosrc", {}))
    have_story = set(s["t"] for s in data["STORIES"])
    add_s = [s for s in ex.get("stories", []) if s["t"] not in have_story]
    have_emo = set(e["x"] for e in data["EMO"])
    add_e = [e for e in ex.get("emo", []) if e["x"] not in have_emo]
    data["EMO"] += add_e
    data["STORIES"] += add_s
    print("extra emo", len(add_e), "story", len(add_s))

def dump(v):
    s = json.dumps(v, ensure_ascii=False, separators=(",", ":"))
    return s.replace("</", "<\\/")

tpl = io.open(TPL, encoding="utf-8").read()
out = (tpl
       .replace("__MEMES__", dump(data["MEMES"]))
       .replace("__EMOSRC__", dump(data["EMO_SRC"]))
       .replace("__EMO__", dump(data["EMO"]))
       .replace("__STORIES__", dump(data["STORIES"])))

_dir = os.path.dirname(os.path.abspath(OUT))
if _dir and not os.path.isdir(_dir):
    os.makedirs(_dir)
io.open(OUT, "w", encoding="utf-8", newline="\n").write(out)
print("written", OUT, len(out))