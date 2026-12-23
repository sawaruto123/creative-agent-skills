---
name: qa-review-rounds
description: "Plan a product review, retest reported issues and track regressions across builds. Use when several findings need stable IDs and reproducible evidence. 多輪驗收及回歸測試。"
license: MIT
---

# Keep a review log across builds

Name the build, environment, starting data and the task a person needs to finish. Separate permission to review from permission to change the product. If only a screenshot is available, mark interaction claims as hypotheses.

## Round one

Complete the task through the ordinary entry point. Record the first visible mismatch and its effect on completion. Give each distinct failure an ID. Attach the shortest repeatable steps, expected result, observation and evidence. Use invented records for examples and remove private fields from captures.

Use impact to order the list. Put data loss and blocked tasks ahead of recoverable friction. Keep aesthetic preferences in a separate note.

## Retest

Start with fresh sample data on the candidate build. Repeat the original steps, one neighbouring path that uses the same component, and one action that should be refused. Keep the same ID when the same behaviour reappears. If the cause is uncertain, cross-link similar symptoms until you can distinguish them.

Mark each finding open, verified, regressed or blocked. A code change by itself leaves a finding open. For an intermittent defect include attempts and failures. Finish with the highest unresolved risk and the exact boundary of the review.

每輪保留舊結果，寫清楚邊個版本重試過。冇裝置或者缺少測試資料時，列明未能驗收嘅部分。

[Worked example · 實例](example.md)
