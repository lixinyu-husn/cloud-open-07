# Cloud Result: v52-21

- status: **failed**
- finished: 2026-12-30T03:30:55+00:00
- duration: 0.07s
- files: 1

## Files
- `job.py` (11086 bytes)

## Log tail

```

[stderr]
Traceback (most recent call last):
  File "/home/runner/work/cloud-open-07/cloud-open-07/results/v52-21/job.py", line 199, in <module>
    SPEC = {"domain": "social_mastodon", "category": "text", "base": "https://mastodon.social/api/v2/search?q={q}&type=statuses&limit=40", "kind": "json_path", "path": "statuses", "regex": {"id": "id", "title": "content", "summary": "spoiler_text", "url": "url", "author": "account"}, "fields": {}, "queries": ["artificial intelligence", "machine learning", "open source", "climate change", "quantum computing", "biotechnology", "robotics", "cybersecurity"], "pages": 1, "cloud": true, "bot": false, "prefix": "", "opts": {}, "note": ""}
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                ^^^^
NameError: name 'true' is not defined. Did you mean: 'True'?

```