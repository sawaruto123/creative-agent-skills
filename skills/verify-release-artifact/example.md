# Two subtitle exports · 字幕交付

Save this fictional cue as two separate UTF-8 files, approved.srt and received.srt, with matching line endings.

```srt
1
00:00:01,000 --> 00:00:03,000
Last ferry at nine.
```

From the skill folder, run `python scripts/compare.py approved.srt received.srt`. Expect exit 0. Change only “nine” to “five” in the received copy. Expect exit 1 despite the identical length. Supply approved.srt twice to see exit 2.

This checks the file contents. To verify playback, load the delivered caption file in a trusted player with a sample video. Check the first cue at 1.5 s and its disappearance after 3 s.

同一份檔案重複傳入，無法證明收件人攞到正確版本。
