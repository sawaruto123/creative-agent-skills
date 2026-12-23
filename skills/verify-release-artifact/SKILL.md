---
name: verify-release-artifact
description: "Compare an approved file with a delivered copy and separate byte identity from installation or playback. Use for stale downloads, exports and release checks. 比對交付檔案及驗收版本。"
license: MIT
---

# Check what arrived

Identify the approved artifact and record where the recipient actually gets it. Use a fresh copy from that route when authorised. Record the version and whether a cache, redirect or export step could change the file. Never include a signed URL in a report.

For two ordinary local files, run the bundled Python 3.10+ helper from this skill directory. It reads both files in chunks without writing or uploading either one.

```sh
python scripts/compare.py "approved.zip" "received.zip"
```

| Exit | Meaning | Next step |
|---|---|---|
| 0 | Same length and SHA-256 | Check that the received copy opens as expected |
| 1 | Different bytes | Confirm version and transfer path. Check for an intentional conversion. |
| 2 | Invalid input, read failure or same underlying file | Obtain two independent files and retry |

A matching file can still be the wrong version if the reference was wrong. A regenerated archive can differ only in metadata. When transformations are expected, agree on a content check before comparing. For example, compare the selected subtitle cue, language and timing after a platform converts captions.

Report reference provenance, comparison result and functional check separately. Never execute an unfamiliar download merely to verify it. Ask for a safe test environment if needed.

先確認驗收樣本係邊一版。兩個檔案內容吻合，仍要分開記低有冇開啟、播放或者安裝。

[Worked example · 實例](example.md)
