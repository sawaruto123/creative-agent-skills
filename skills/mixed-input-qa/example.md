# Pin a photo · 相簿置頂

A sample gallery puts pinned photos first. Its star toggles only on release over the same photo. Dragging scrolls the filmstrip.

| Gesture | Expected final state | Fictional observation |
|---|---|---|
| Click the star on B | B pinned once | B moved to the front |
| Press B, drag to C, release | No changes | C was pinned |
| Tab to C and press Space | C toggles once | One change |
| Tap B twice intentionally | B returns to its starting state | Two changes |

Reset the sample between rows. The drag row fails. Log the photo ID on press and release, then repeat with sorting disabled to separate movement from reordering. No real device result is implied.

重試時先固定排列。即使座標一樣，放手嗰陣都可能已經換咗另一張相。
