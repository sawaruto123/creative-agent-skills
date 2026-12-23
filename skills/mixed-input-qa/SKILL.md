---
name: mixed-input-qa
description: "Test pointer, touch and keyboard interactions that share a control. Use for drag conflicts, stale focus, click-through and duplicate actions. 觸控、滑鼠及鍵盤交叉測試。"
license: MIT
---

# Follow one gesture through the interface

Choose a reversible action on a disposable item. Write the expected outcome as a count and a target, such as “one star on photo B”. Use the normal product entry point.

| Pass | Action | Observe |
|---|---|---|
| Baseline | Activate once with a single input | Which item changed and where focus landed |
| Interruption | Press, then drag away or cancel before release | Whether an abandoned gesture still commits |
| Handoff | Switch from touch to keyboard after a panel opens | Whether the new focus owns the next action |
| Recovery | Return after focus loss, then activate twice on purpose | Whether a stale press survived or a valid action was swallowed |

Choose cases that fit the interface. Agree on drag and cancellation rules before judging the result. For a changing list, record the item identity at press and release even if the pointer never moves. Never test with real orders or messages.

Record each event sequence beside the visible result. Keep synthetic events, browser emulation and physical-device observations separate. A missing event in a log alone cannot prove a user-visible failure. Retest the smallest failing case plus an ordinary click on another item.

驗收時記低「邊一項改咗幾多次」。用滑鼠模擬觸控，結果要另外標明。

[Worked example · 實例](example.md)
