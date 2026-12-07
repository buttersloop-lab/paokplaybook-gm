import os, sys, time, urllib.request, urllib.parse
SRC = open("source.txt").read().strip().rstrip("/")
files = [l.strip() for l in open("files.txt", encoding="utf-8") if l.strip()]
ok = fail = 0
for f in files:
    data = None
    for attempt in range(3):
        try:
            data = urllib.request.urlopen(SRC + urllib.parse.quote(f), timeout=60).read(); break
        except Exception as e:
            print("retry", f, e); time.sleep(2)
    if data is None:
        fail += 1; print("FAIL", f); continue
    out = "." + f
    if os.path.dirname(out): os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "wb").write(data); ok += 1
print("ok", ok, "fail", fail, flush=True)
if fail: sys.exit(1)
