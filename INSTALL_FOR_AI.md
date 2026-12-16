# Install reverse-prompt-anything into Your AI Agent

> 한국어 요약은 맨 아래에 있습니다. → [한국어 요약](#한국어-요약)

## The fastest way: let your AI install it

Paste this into your AI agent (Claude Code, Codex, Antigravity, Cursor, OpenCode):

```text
Install the "reverse-prompt-anything" skill from https://github.com/77JDEV/reverse-prompt-anything .
1. Detect which agent you are and pick the matching skills folder from INSTALL_FOR_AI.md in that repo.
2. git clone the repo into <skills folder>/reverse-prompt-anything (skip if it already exists; run git pull instead).
3. Confirm that <skills folder>/reverse-prompt-anything/SKILL.md exists and show me its first 5 lines.
4. Optional: if Python is available, run `pip install pillow` so scripts/analyze_image.py works. Ask me before installing.
5. Tell me how to trigger it.
```

## Manual install

Every agent below reads the same `SKILL.md`. Only the folder differs.
`~` is your home folder (`C:\Users\<you>` on Windows). The `~` commands work in macOS/Linux shells and Git Bash. On **Windows PowerShell**, replace `~` with `$HOME` (see the PowerShell block right below the table).

| Agent | Skills folder (user-wide) | Command (macOS / Linux / Git Bash) |
|---|---|---|
| **Claude Code** | `~/.claude/skills/` | `git clone https://github.com/77JDEV/reverse-prompt-anything.git ~/.claude/skills/reverse-prompt-anything` |
| **OpenAI Codex** | `~/.agents/skills/` (older builds: `~/.codex/skills/`) | `git clone https://github.com/77JDEV/reverse-prompt-anything.git ~/.agents/skills/reverse-prompt-anything` |
| **Antigravity (AGY)** | `~/.gemini/antigravity/skills/` | `git clone https://github.com/77JDEV/reverse-prompt-anything.git ~/.gemini/antigravity/skills/reverse-prompt-anything` |
| **OpenCode** | `~/.config/opencode/skills/` | `git clone https://github.com/77JDEV/reverse-prompt-anything.git ~/.config/opencode/skills/reverse-prompt-anything` |
| **Cursor** | project rule (see below) | see below |
| **Gemini app (web/desktop)** | no folder — upload | Skills → Create → Upload → Folder, pick the cloned folder, then call `@reverse-prompt-anything` |

**Windows PowerShell (`$HOME` example — pick your agent):**

```powershell
git clone https://github.com/77JDEV/reverse-prompt-anything.git "$HOME\.claude\skills\reverse-prompt-anything"
git clone https://github.com/77JDEV/reverse-prompt-anything.git "$HOME\.agents\skills\reverse-prompt-anything"
git clone https://github.com/77JDEV/reverse-prompt-anything.git "$HOME\.gemini\antigravity\skills\reverse-prompt-anything"
git clone https://github.com/77JDEV/reverse-prompt-anything.git "$HOME\.config\opencode\skills\reverse-prompt-anything"
```

Project-only install (Claude Code): clone into `<your project>/.claude/skills/reverse-prompt-anything` instead.

### Cursor

Clone the repo anywhere (for example `~/skills/reverse-prompt-anything`), then create `<your project>/.cursor/rules/reverse-prompt-anything.mdc`:

```markdown
---
description: Reverse-engineer a reference image into Clone / Template / tool-specific prompts
alwaysApply: false
---
When the user gives a reference image and asks for its prompt, a style prompt,
or "how was this made", read and follow ~/skills/reverse-prompt-anything/SKILL.md.
```

### Optional: local image pre-scan

The skill works without Python. If you want measured numbers (aspect ratio, top 5 HEX colors, brightness key, warm/cool bias), install Pillow once:

```bash
pip install pillow
python scripts/analyze_image.py path/to/reference.png   # run from the skill folder
```

### Update / uninstall

- Update: `git -C <skills folder>/reverse-prompt-anything pull`
- Uninstall: delete the `<skills folder>/reverse-prompt-anything` folder.

## Check it works

1. Restart the agent (or open a new session) so it rescans skills.
2. Attach any image and say **"reverse-prompt-anything: extract the prompt from this image"**.
3. The agent should return the v1.1 5-block output — Diagnosis & Essence Lock (medium mix ratio + 3 signature anchors), a Clone prompt (65–130 words), a Template prompt with `[SUBJECT]`/`[TEXT]`/`[COLOR]` slots, tool-specific notes, and a 5-point Guardrail — not a one-line caption.
4. Optional checks: a 2.5D/anime image should get a "not a photograph" lead in the prompt; a screenshot with app buttons should get `no UI buttons, no search icon, no text` in the negatives.

If nothing happens, check that `SKILL.md` sits directly inside `reverse-prompt-anything/` (not `reverse-prompt-anything/reverse-prompt-anything/`).

## Which file does what

- `SKILL.md`: the skill itself (English).
- `references/7-layer-rubric.md`: visual cue mappings the skill loads during diagnosis. Keep it next to `SKILL.md`.
- `scripts/analyze_image.py`: optional local measurement script (needs Pillow).

---

## 한국어 요약

- **제일 쉬운 방법**: 위 "fastest way" 프롬프트를 쓰는 AI에 그대로 붙여넣으면 AI가 알아서 설치해요.
- **직접 설치**: 쓰는 AI의 스킬 폴더에 `git clone`만 하면 됩니다.
  - Claude Code → `~/.claude/skills/reverse-prompt-anything`
  - Codex → `~/.agents/skills/reverse-prompt-anything` (구버전은 `~/.codex/skills/`)
  - Antigravity → `~/.gemini/antigravity/skills/reverse-prompt-anything`
  - OpenCode → `~/.config/opencode/skills/reverse-prompt-anything`
  - Cursor → `.cursor/rules/reverse-prompt-anything.mdc`에서 `SKILL.md`를 읽게 연결
  - Gemini 앱 → 스킬 → 만들기 → 업로드하기 → 폴더로 올리고 `@reverse-prompt-anything`
- **정량 분석(선택)**: `pip install pillow` 후 `python scripts/analyze_image.py "이미지경로.png"`. 없어도 스킬은 동작해요.
- **확인**: 새 세션에서 이미지를 붙이고 "reverse-prompt-anything: 이 이미지 프롬프트 뽑아줘" → v1.1 5블록(진단·본질 고정 / 재현본 / 가변 템플릿 / 툴별 노트 / 가드레일)이 나오면 성공.
- **업데이트**: `git -C <스킬폴더>/reverse-prompt-anything pull` · **삭제**: 폴더 삭제.
