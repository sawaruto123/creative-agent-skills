# A print queue · 相片列印

A fictional kiosk offers one free print per ticket. Use the preview queue with printing disabled.

**Q-07 · Duplicate print request**

Build A, desktop. Choose a sample photo, press Enter twice while the confirmation fades, then inspect the queue. Expected one job. Two appeared in 2 of 5 attempts. Mark open because a duplicate would waste a print.

| Build B, fresh ticket per attempt | Result |
|---|---|
| Repeat the original Enter sequence | 1 job each time, 10 attempts |
| Use the on-screen button once | 1 job |
| Submit an expired ticket | 0 jobs |

Mark Q-07 verified on desktop for these cases. Physical printer and touchscreen behaviour remain untested. If the duplicate returns in build C, reopen Q-07 and keep both earlier rows.

測試只到預覽佇列，未有實際印相。
