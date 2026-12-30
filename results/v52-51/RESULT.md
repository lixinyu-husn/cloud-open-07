# Cloud Result: v52-51

- status: **failed**
- finished: 2026-12-30T03:38:45+00:00
- duration: 0.07s
- files: 1

## Files
- `job.py` (10899 bytes)

## Log tail

```

[stderr]
Traceback (most recent call last):
  File "/home/runner/work/cloud-open-07/cloud-open-07/results/v52-51/job.py", line 199, in <module>
    SPEC = {"domain": "software_ustc_mirror", "category": "software", "base": "https://mirrors.ustc.edu.cn/", "kind": "html_regex", "path": "", "regex": "href=\"([A-Za-z0-9_.+-]+)/\"", "fields": {}, "queries": ["mirror"], "pages": 1, "cloud": true, "bot": false, "prefix": "https://mirrors.ustc.edu.cn/", "opts": {}, "note": "v51 403，云端重试"}
                                                                                                                                                                                                                                                   ^^^^
NameError: name 'true' is not defined. Did you mean: 'True'?

```