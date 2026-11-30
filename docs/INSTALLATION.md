# Local preview installation (not released)

No marketplace installation, remote publication or release is required. Use a reviewed checkout of the preview branch or main after merge. The repository itself is public; do not commit personal material. Preliminary Claude Code installation and manual runtime reviews have been reported by the maintainer; exact installed commit, discovery logs and session isolation evidence remain incomplete. Other host runtime tests are pending. See [validation status](VALIDATION-STATUS.md).

## Build and inspect
From repository root, with Python 3.10+:
```sh
python tools/validation.py all
python tools/distribution.py validate
python -m unittest discover -s tests -v
python tools/package_skill.py
python -m zipfile -l dist/technical-author-preview.zip
```
The ZIP contains a single technical-author directory including LICENSE. Extract locally; inspect all contents before use. The packager refuses existing output files; pass `--output` with a fresh path for repeat builds. It does not upload anything. An allowlist excludes unrelated files but cannot detect private data accidentally placed inside allowed files. For the separate portable/Claude plugin preview archive and current specification review, see [distribution readiness](DISTRIBUTION.md).

## Local installation paths
Copy the complete canonical skills/technical-author directory plus the repository LICENSE (or its extracted ZIP equivalent, which includes LICENSE) into an empty destination in a disposable test project:
| Agent | Project-local destination | User-local destination |
|---|---|---|
| Claude Code | .claude/skills/technical-author | ~/.claude/skills/technical-author |
| Codex | .agents/skills/technical-author | ~/.agents/skills/technical-author |
| Cursor | .cursor/skills/technical-author | ~/.cursor/skills/technical-author |

On Windows, ~ means the user home directory. PowerShell example, from repository root with a disposable test directory already created:
```powershell
$dest = Join-Path $HOME ".claude/skills/technical-author"
if (Test-Path $dest) { throw "Destination already exists" }
New-Item -ItemType Directory -Force (Split-Path $dest) | Out-Null
Copy-Item -Recurse ./skills/technical-author $dest
Copy-Item ./LICENSE (Join-Path $dest "LICENSE")
```
Change the destination for Codex or Cursor. Prefer project-local scope for initial tests. Do not copy the repository root or personal profile into a skill directory. Restart the agent or open a fresh session to check discovery.

Claude Code can also load a reviewed repository or extracted plugin preview with `claude --plugin-dir <plugin-root>`; confirm the flag in your installed CLI. Optional manifest-only checks are `claude plugin validate <plugin-root>` and `claude plugin validate <repo-root>/.claude-plugin/marketplace.json`. These host checks were not run as part of distribution preparation. Avoid loading the standalone skill and plugin simultaneously. No dedicated Codex/Cursor plugin manifest is required for standalone folder installation.

The local catalog has not been registered or installed. Any later marketplace smoke test must use a disposable host environment and record the exact commit and host version. Remote marketplace installation and directory submission remain under the [release hold](RELEASE-GATE.md); no registry command is needed to run the offline checks above.

## Smoke test
1. Confirm the agent discovers technical-author and loads its SKILL.md.
2. Ask it to use technical-author to humanize: "This pattern may reduce allocations in some workloads."
3. Check that it preserves uncertainty and scope, and does not launch a full audit.
4. Ask it to fact-check a synthetic version claim with no external evidence; ensure it reports uncertainty rather than inventing sources.
5. Supply a synthetic article and request review only; confirm it returns findings without rewriting or publishing.
6. Record agent version, model, commit, discovery method, capabilities, results and limitations in a private evaluation record following TESTING.md.

For personal calibration, copy the empty author-profile template to a private location outside the repository and explicitly authorize access. No automatic synchronization or upload is configured by this project. Check the agent's own data handling and sync settings before providing real samples.

## Documentation references (reviewed 2026-11-30)
- https://agentskills.io/specification
- https://code.claude.com/docs/en/skills
- https://code.claude.com/docs/en/plugins
- https://developers.openai.com/codex/skills.md
- https://cursor.com/docs/skills

Documented paths are not proof of installation success. Other agents may support the same standard; verify their documentation and run tests before advertising compatibility.
