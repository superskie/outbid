"""Send one prompt file to several Orbio chat models in parallel; writes <outdir>/<model>.md.
usage: ORBIO_API_KEY must be set in the environment.
       python3 council_chat.py prompt.md outdir model [model ...]
Retries 429/402/5xx with backoff; if reasoning eats the answer (<200 chars) it retries with reasoning disabled.
"""
import json, os, sys, time, urllib.request, urllib.error, concurrent.futures as cf

URL = "https://api.orbio.so/api/v1/chat/completions"


def call(m, prompt, reason):
    body = {"model": m, "max_tokens": 12000, "messages": [{"role": "user", "content": prompt}], "reasoning": reason}
    req = urllib.request.Request(URL, data=json.dumps(body).encode(),
                                 headers={"Authorization": "Bearer " + os.environ["ORBIO_API_KEY"],
                                          "Content-Type": "application/json", "User-Agent": "Mozilla/5.0"})
    err = ""
    for a in range(4):
        try:
            return json.loads(urllib.request.urlopen(req, timeout=600).read())
        except urllib.error.HTTPError as e:
            err = f"HTTP {e.code}"
            if e.code in (429, 402, 500, 502, 503, 504):
                time.sleep(5 + 10 * a)
                continue
            return {"error": err}
        except Exception as e:
            err = type(e).__name__
            time.sleep(5)
    return {"error": err}


def text(r):
    return ((r.get("choices") or [{}])[0].get("message") or {}).get("content") or ""


def main():
    p, out, *models = sys.argv[1:]
    prompt = open(p).read()
    os.makedirs(out, exist_ok=True)

    def one(m):
        t = time.time()
        r = call(m, prompt, {"effort": "low"})
        txt = text(r)
        if len(txt) < 200:
            r = call(m, prompt, {"enabled": False})
            txt = text(r)
        open(os.path.join(out, m.strip('~').replace('/', '__') + '.md'), 'w').write(txt or str(r.get("error")))
        return m, len(txt), round(time.time() - t), (r.get("usage") or {}).get("cost"), r.get("error")

    with cf.ThreadPoolExecutor(6) as ex:
        for x in ex.map(one, models):
            print(*x, flush=True)


if __name__ == "__main__":
    main()
