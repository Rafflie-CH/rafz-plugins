# mtproto_watcher.py — AyuGram4A / exteraGram (Elyx python engine)
# Merekam: outgoing MTProto requests, RPC errors, service notices dari server.
# Log: /sdcard/Download/mtproto_watcher.log
# FORWARD-ONLY: merekam sejak detik install. Tidak bisa mengungkap traffic masa lalu.

import time, json

LOG_PATH = "/sdcard/Download/mtproto_watcher.log"

def _ts():
    return time.strftime("%Y-%m-%d %H:%M:%S")

def w(kind, payload):
    line = "[%s] %s %s" % (_ts(), kind, json.dumps(payload, ensure_ascii=False, default=str))
    try:
        with open(LOG_PATH, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass

w("PLUGIN_LOADED", {"note": "watcher active from this moment"})

# ---------- engine shim: nama modul/hook beda per build ----------
api = None
for mod in ("elyx", "client.utils", "client", "extera"):
    try:
        api = __import__(mod, fromlist=["*"])
        break
    except Exception:
        continue

def _name_of(obj):
    for a in ("CLASS_NAME", "class_name", "NAME"):
        v = getattr(obj, a, None)
        if v:
            return str(v)
    return type(obj).__name__

def _on_request(req):
    n = _name_of(req)
    entry = {"method": n}
    pid = getattr(req, "peer", None)
    if pid is not None:
        entry["peer"] = str(pid)
    if n.startswith("messages.Send"):
        entry["OUTGOING_MSG"] = True
    w("REQ", entry)
    return req

def _on_response(resp):
    s = str(resp)
    low = s.lower()
    if any(k in low for k in ("rpc_error", "flood", "peer_", "banned", "restricted", "revoked", "forbidden")):
        w("RPC_ERROR", {"raw": s[:500]})
    return resp

def _on_update(upd):
    n = _name_of(upd)
    if "ServiceNotification" in n or "service_notification" in n:
        w("SERVICE_NOTICE", {"type": n, "raw": str(upd)[:800]})
    return upd

def _bind(names, fn):
    if api is None:
        return None
    for n in names:
        h = getattr(api, n, None)
        if callable(h):
            try:
                h(fn)          # style: register(fn)
                return n
            except TypeError:
                h(fn)          # style: decorator
                return n + "*"
    return None

bound = {
    "api_module": getattr(api, "__name__", None),
    "requests":  _bind(("intercept_requests", "on_request", "intercept_request", "hook_request"), _on_request),
    "responses": _bind(("intercept_responses", "on_response", "intercept_response", "hook_response"), _on_response),
    "updates":   _bind(("intercept_updates", "on_update", "intercept_update", "hook_update"), _on_update),
}
w("BIND_RESULT", bound)
if api is None or not any(bound[k] for k in ("requests", "responses", "updates")):
    w("FATAL", "no hook API matched this build; open in-app plugin docs, cek nama hook aslinya, tambahin ke tuple di _bind")
