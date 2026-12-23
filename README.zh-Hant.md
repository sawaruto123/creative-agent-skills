![Creative Agent Skills](assets/banner.svg)

[English](README.md) · [作品集](https://wasi-shah.vercel.app/)

我喺香港做剪接，亦會寫互動工具。呢度收錄五個我會交畀 AI 助手做嘅工作。每個都有一個虛構例子，唔使下載素材就可以試。

### 試改一場戲

> 阿晴：「你覆咗人哋未？」<br>
> 阿朗：「仲有兩日先到期。」

阿晴問佢覆咗未，阿朗就淨係講期限。試吓叫助手將兩姊弟寫得親近啲，同時保留呢個懸念。

| 技能 | 可以點問 | 例子 |
| --- | --- | --- |
| [中文對白](skills/chinese-dialogue/SKILL.md) | 換成香港口語，唔好講穿佢嘅決定。 | [尾班船](skills/chinese-dialogue/example.md) |
| [剪接節奏](skills/video-pacing/SKILL.md) | 保留鎖匙特寫，喺邊度剪走兩秒？ | [後備鎖匙](skills/video-pacing/example.md) |
| [混合輸入測試](skills/mixed-input-qa/SKILL.md) | 由一張相拖到另一張再放手，邊張會置頂？ | [相簿置頂](skills/mixed-input-qa/example.md) |
| [多輪驗收](skills/qa-review-rounds/SKILL.md) | 新版仲會唔會重複印相？邊部分未驗？ | [相片列印](skills/qa-review-rounds/example.md) |
| [交付檔案比對](skills/verify-release-artifact/SKILL.md) | 兩個字幕檔大小一樣，內容有冇改過？ | [字幕交付](skills/verify-release-artifact/example.md) |

### 安裝

先睇 [技能內容](skills/)，再確認專案有冇同名資料夾。電腦有 Node.js 同 Git 嘅話，可以喺專案目錄執行以下指令，單獨安裝中文對白技能到 Codex。

```sh
npx skills@1.12.2 add sawaruto123/creative-agent-skills --skill chinese-dialogue --agent codex --copy
```

想自己揀技能可以執行 `npx skills add sawaruto123/creative-agent-skills`。亦可以直接將其中一個技能資料夾連同例子複製到專案嘅 `.agents/skills/`，再開新對話，叫助手用技能名處理你嘅素材。

技能主體以英文撰寫，附繁中提示。前四個只有 Markdown。交付驗收另附可選用嘅 [Python 3.10+ 比對工具](skills/verify-release-artifact/scripts/compare.py)，只讀取指定兩份檔案，喺本機列出大小同 SHA-256，無需第三方套件。安裝工具需要連網，助手可以用到嘅權限就視乎你嘅設定。

[MIT License](LICENSE) © 2026 Syed Wasi Shah
