import json, re, time, urllib.request

CTX = {"client": {"clientName": "WEB", "clientVersion": "2.20261201.00.00", "hl": "en", "gl": "US"}}


def post(path, body):
    req = urllib.request.Request("https://www.youtube.com/youtubei/v1/" + path + "?prettyPrint=false",
                                 data=json.dumps({"context": CTX, **body}).encode(),
                                 headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0", "Origin": "https://www.youtube.com"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())


def walk(o, key):
    if isinstance(o, dict):
        if key in o:
            yield o[key]
        for v in o.values():
            yield from walk(v, key)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v, key)


def count(vid):
    d = post("updated_metadata", {"videoId": vid})
    for r in walk(d, "videoViewCountRenderer"):
        for part in (r.get("viewCount"), r.get("extraShortViewCount")):
            t = (part or {}).get("simpleText") or "".join(x.get("text", "") for x in (part or {}).get("runs", []))
            if t.lower().startswith("no "):
                return 0
            m = re.match(r"([\d,]+)(?:\s|$)", t)
            if m:
                return int(m.group(1).replace(",", ""))
    return None


def counts(ids):
    out, bad = {}, 0
    for i in ids:
        try:
            out[i] = count(i)
        except Exception as e:
            out[i] = None
            print("views", i, type(e).__name__, str(e)[:120])
        bad = bad + 1 if out[i] is None else 0
        if bad >= 8:
            break
        time.sleep(0.3)
    return out
