"""Build the content hub: writes docs/posts.js from src/posts.py, then renders every graphic
(feed 1080x1350 and story 1080x1920) with headless Chrome into site/g/.

  python3 build.py            # data + all graphics
  python3 build.py 04 07      # data + only these posts
  python3 build.py --data     # data only
"""
import json, sys, subprocess, pathlib, concurrent.futures as cf
ROOT = pathlib.Path(__file__).parent
sys.path.insert(0, str(ROOT / "src"))
import posts as S

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
TMP = pathlib.Path("/private/tmp/claude-501/coliseum-render"); TMP.mkdir(parents=True, exist_ok=True)
REEL_IMG = {"R1": "facade", "R2": "arena-live", "R3": "floor-chairs", "R4": "lobby", "R5": "court-stage", "R6": "arena-live"}

def data():
    reels = [dict(r, img=REEL_IMG.get(r["id"], "arena-live"), fmt="Reel") for r in S.REELS]
    d = dict(posts=S.P, reels=reels, phases=S.PHASES, pillars=S.PILLARS, stories=S.STORIES,
             links=dict(tickets=S.TICKETS, site=S.SITE, book=S.BOOK))
    (ROOT / "docs/posts.js").write_text("window.DATA=" + json.dumps(d, ensure_ascii=False, indent=1) + ";\n")
    return d

def shot(job):
    pid, fmt = job
    h = 1920 if fmt == "story" else 1350
    out = TMP / f"{pid}-{fmt}.png"
    url = (ROOT / "docs/card.html").as_uri() + f"?id={pid}&f={fmt}"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                    f"--window-size=1080,{h}", "--force-device-scale-factor=1", "--virtual-time-budget=6000",
                    f"--screenshot={out}", url], capture_output=True, timeout=90)
    if not out.exists():
        return out, False
    from PIL import Image
    im = Image.open(out).convert("RGB")
    im.save(ROOT / f"docs/g/{pid}-{fmt}.jpg", quality=92, optimize=True, progressive=True)
    im.thumbnail((420, 760)); im.save(ROOT / f"docs/t/{pid}-{fmt}.webp", quality=82)
    out.unlink()
    return out, True

if __name__ == "__main__":
    d = data()
    args = [a for a in sys.argv[1:]]
    if "--data" in args:
        print("data written"); sys.exit()
    ids = args or [p["id"] for p in d["posts"]] + [r["id"] for r in d["reels"]]
    (ROOT / "docs/g").mkdir(exist_ok=True); (ROOT / "docs/t").mkdir(exist_ok=True)
    jobs = []
    for i in ids:
        jobs += [(i, "story")] if i.startswith("R") else [(i, "feed"), (i, "story")]
    with cf.ThreadPoolExecutor(6) as ex:
        bad = [str(o) for o, ok in ex.map(shot, jobs) if not ok]
    print(f"{len(jobs) - len(bad)} of {len(jobs)} rendered", bad or "")
    import zipfile
    with zipfile.ZipFile(ROOT / "docs/coliseum-graphics.zip", "w", zipfile.ZIP_STORED) as z:
        for p in d["posts"] + d["reels"]:
            for f in ("feed", "story"):
                src = ROOT / f"docs/g/{p['id']}-{f}.jpg"
                if src.exists():
                    z.write(src, f"{f}/{p['date']}_{p['id']}_{f}.jpg")
        z.writestr("captions.txt", "\n\n".join(f"#{p['id']}  {p['date']} {p['time']}  {p['fmt']}\n{p['cap']}" for p in d["posts"]))
    print("zip written")
