![Creative Agent Skills by Syed Wasi Shah](assets/banner.svg)

[繁體中文](README.zh-Hant.md) · [Portfolio](https://wasi-shah.vercel.app/)

I edit Cantonese dialogue and build interactive projects in Hong Kong. These are five ways I ask an agent to help with a scene, a cut or a release. Each comes with a small fictional example you can try without my files.

### Try a scene

> 阿晴：「你覆咗人哋未？」<br>
> 阿朗：「仲有兩日先到期。」

She asks whether he replied. He tells her the deadline. The audience still has to guess.

Give your agent the [ferry scene](skills/chinese-dialogue/example.md) and ask it to make the siblings sound closer without revealing his decision.

### Pick a skill

| Skill | A prompt to try | Worked example |
| --- | --- | --- |
| [Chinese dialogue](skills/chinese-dialogue/SKILL.md) | Keep the evasion. Would a younger brother say this in Cantonese? | [Last ferry](skills/chinese-dialogue/example.md) |
| [Video pacing](skills/video-pacing/SKILL.md) | Find two seconds to cut while keeping the key visible. | [The spare key](skills/video-pacing/example.md) |
| [Mixed-input QA](skills/mixed-input-qa/SKILL.md) | Drag across two photos. Which one gets pinned? | [Pin a photo](skills/mixed-input-qa/example.md) |
| [QA review rounds](skills/qa-review-rounds/SKILL.md) | Did the new build fix the duplicate print? What remains untested? | [Print queue](skills/qa-review-rounds/example.md) |
| [Verify release artifact](skills/verify-release-artifact/SKILL.md) | Compare two subtitle exports with identical file sizes. | [Last ferry captions](skills/verify-release-artifact/example.md) |

### Install in a project

Review the [skill files](skills/) first. With Node.js and Git available, run this from a project folder to copy one skill for Codex.

```sh
npx skills@1.12.2 add sawaruto123/creative-agent-skills --skill chinese-dialogue --agent codex --copy
```

To select from all five, run `npx skills add sawaruto123/creative-agent-skills`. Check for matching folder names before replacing an existing skill. Start a new agent session and ask it to use the skill by name.

You can also copy a single folder under [skills](skills/) into your project's `.agents/skills/` directory. Keep the example beside its SKILL.md.

### What runs

Four skills contain Markdown only. The fifth includes an optional [Python 3.10+ file comparison script](skills/verify-release-artifact/scripts/compare.py). It reads two files you specify and logs their sizes and SHA-256 digests locally. The script has no network calls or external packages. The installer uses the network. The agent runs with the permissions you give it.

All examples are fictional. The worked results illustrate the method. They are separate from any tests on your own build.

[MIT License](LICENSE) © 2026 Syed Wasi Shah
