#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verify official / protocol-layer capability for proactive QQ group join (read-only docs)."""
import json, os, re, ssl, urllib.request
from pathlib import Path

CTX = ssl._create_unverified_context()
DOCS = [
    ("OneBot11 API", "https://raw.githubusercontent.com/botuniverse/onebot-11/master/api/public.md"),
    ("OneBot11 API list", "https://raw.githubusercontent.com/yuan71058/onebot-11/master/api/public.md"),
    ("send_group_join_request removed", "https://mknt.net/nt/api/send_group_join_request.html"),
    ("NapCat README", "https://raw.githubusercontent.com/NapNeko/NapCatQQ/main/README.md"),
    ("LLOneBot README", "https://raw.githubusercontent.com/LLOneBot/LLOneBot/main/README.md"),
    ("yunqiao-qq README", "https://raw.githubusercontent.com/x86begin-c/yunqiao-qq/main/README.md"),
    ("web-qq README", "https://raw.githubusercontent.com/dengyie/web-qq/main/README.md"),
    ("QQ Bot FAQ", "https://bot.qq.com/wiki/bot_FAQ/"),
]
KEYS = ["send_group_join_request", "set_group_add_request", "set_group_search", "join_group",
        "search_group", "get_group_search", "主动申请", "搜群", "加群", "API_REMOVED", "风控", "封号"]

def main():
    out = []
    for name, url in DOCS:
        rec = {"name": name, "url": url}
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=20, context=CTX) as r:
                txt = r.read(1_500_000).decode('utf-8', 'replace')
            rec["http"] = r.status
            rec["bytes"] = len(txt)
            rec["hits"] = {k: len(re.findall(re.escape(k), txt, re.I)) for k in KEYS
                           if re.search(re.escape(k), txt, re.I)}
            rec["excerpts"] = [ln.strip()[:220] for ln in txt.splitlines()
                               if any(k.lower() in ln.lower() for k in KEYS)][:25]
        except Exception as e:
            rec["error"] = f"{type(e).__name__}: {str(e)[:200]}"
        out.append(rec)
        print(name, rec.get("http", "ERR"), rec.get("hits", {}), flush=True)
    p = Path(os.environ.get("CLOUD_RESULT_DIR", ".")) / "api_probe.json"
    p.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print("DONE ->", p, flush=True)

if __name__ == "__main__":
    main()
