# Changelog

All notable changes to this project are documented here. Versions follow
[Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html); the policy is in VERSIONING.md.

## [0.9.2] - 2026-11-29

### Documentation

- **todo:** Record the emaea push and the Windows relink as ops items (087f481)
- **sources:** Register the Google new-SDLC whitepaper and its co-author's post (0036ab8)

## [0.9.1] - 2026-11-28

### Documentation

- **harness:** Make AGENT-INSTRUCTIONS.md conform to the structural STE rules (1c30bd9)

## [0.9.0] - 2026-11-28

### Added

- **skills:** Add the ste-vocab skill (c8042c6)

### Documentation

- **guidance:** Keep the STE glossary free of dictionary text (a79707d)
- **harness:** Make AGENTS.md pass the STE vocabulary check (441c021)

## [0.8.0] - 2026-11-28

### Added

- **harness:** Add the STE glossary and rewrite AGENTS.md in STE (d855d40)
- **harness:** Check AGENTS.md adjectives and adverbs against STE100 (dffb6dd)

### Documentation

- **register:** Name the converted STE100 Issue 9 markdown copy (2b624f5)

## [0.7.1] - 2026-11-28

### Fixed

- **skills:** Drop Mintlify CardGroup wrapper in clean_publisher_md (2c27e64)

## [0.7.0] - 2026-11-28

### Added

- **harness:** Treat corpus text as data, align AGENTS.md with Claude prompting guidance (41d28de)

### Documentation

- **register:** Add Claude and OpenAI prompting guides, note the STE100 licensed copy (8ac6ae0)

## [0.6.2] - 2026-11-18

### Documentation

- **plan:** Refresh development plan against current sources (14bf3fa)
- Close TODO 63-66 from the plan refresh (a5f28e5)

## [0.6.1] - 2026-11-14

### Documentation

- **versioning:** Name the remote instead of assuming origin (1324b36)

## [0.6.0] - 2026-11-14

### Added

- **skills:** Add check-links, a deterministic Markdown link checker (44b7c54)

### Fixed

- **agent:** Name ste-lint.py as the plugin's linter, not a repo path (5455a33)

## [0.5.1] - 2026-11-14

### Fixed

- **review:** Pre-push suites no longer inherit the pushed repo's GIT_DIR (83e5667)

## [0.5.0] - 2026-11-14

### Added

- **agent:** **BREAKING** Require ASD-STE100 replies; list gate-free steps; drop the token-count stop (f701b56)

### Fixed

- **skills:** Resolve review findings on skill consistency (0304af7)

### Changed

- **skills:** Move evidence logs and maintainer tables to references/ (6f0428e)

## [0.4.2] - 2026-11-14

### Fixed

- **cli:** Probe pdftohtml with -v; refresh the macOS machine inventory (8e399df)

## [0.4.1] - 2026-11-14

### Fixed

- **cli:** Clear two false REFUTED path claims blocking pre-push (c5ba143)

### Documentation

- **agent:** Register ASD-STE100 and record the asd-ste100 skill's plugin route (03cc786)
- **agent:** Record the asd-ste100 plugin install as verified on macOS (1d40f6f)

## [0.4.0] - 2026-11-14

### Added

- **skills:** Build-html-presentation global skill; Reveal.js registered as the HTML deck framework (fbe7def)

### Fixed

- Correct Atlassian MCP metadata (9ff046e)

### Documentation

- Clarify Copilot Langfuse integration (557a1f8)
- Add Atlassian MCP setup (059ff83)
- Register Atlassian MCP at user scope (c727469)
- Close TODO 53 — atlassian-mcp Confluence search verified in both clients (e84d402)
- **cli:** Add psql, the PostgreSQL client that databricks psql starts (5d34b5d)
- **agent:** Classify TODO items; GFM replaces the Zed rendering rule (ed9b258)
- **agent:** Number the key principles 1-6; "concise" spelt right (02e9666)
- **agent:** The review and verify-docs skills and the README name MAX_REPLY_CEILING (a9d8bde)
- **agent:** Run Python as uv run --no-sync python -m; binary-only tools as uv run --no-sync <tool> (c57a2dc)
- **agent:** "commit and push" is the first-commit OK; "verbatim" means the full output inline (72c1969)
- **todo:** Record the && flag-attribution gap (#54) and the /ship skill design (#55) (9f1ad5d)
- **cli:** Poppler, the PDF text utilities, with its version floor (1acd700)
- **presentations:** Reveal.js info-session deck on the workbench, with vendored Reveal.js 5.1.0 (db7b800)
- **agent:** Expand TODO classification to six dimensions; resolve item-id clash with origin (a429cb4)
- **sources:** Register architecture and requirements sources, including ArchiMate 101 (c235ab5)
- **sources:** Register the draw.io ArchiMate 3.2 shape library (5d46f8d)
- **plan:** Mark spec-kit and Kiro Specs as registered (b5b8db2)
- Add ASD-STE100 guidance with harness architecture and tool recommendations (b553121)
- **cli:** Add markdownlint-cli2, the Markdown linter (91cb5dc)

### Other

- Update response brevity instructions (760bfcc)

## [0.3.0] - 2026-10-12

### Added

- **scripts:** Generated copies instead of Windows hardlinks for home config, add ~/.agentic-workbench/AGENTS.md (6c4faa9)

### Fixed

- **verify:** Exempt the hypothetical verify-docs-openai.py path (f7fbc42)
- **docs:** Anchor the confluence-sync-md user_guide.md cross-repo reference (f81b70e)

### Documentation

- Clarify skills-location rule, document the confluence-sync-md exe quarantine (a14f366)
- **agent:** Restrict agent-built apps to user-local data folders (59787e0)
- **machines:** Record quarantined venv launchers and the python -m route on windows-ema-pf5n4xe7 (5ba2261)
- **agent:** Never commit a Windows skill link, after confirming core.symlinks breaks it (8188940)
- **agent:** Keep machine-specific symlink/junction facts out of the shared instructions (7174186)

## [0.2.0] - 2026-10-09

### Added

- **skills:** Add global session-signature skill (eef6df6)
- **agent:** Move the machine note to ~/.agentic-workbench and add settings_delta.py (e8de848)
- **workstation:** Add scoop and brew to the CLI tool register (de3bba3)

### Fixed

- **fetch-to-markdown:** Strip publisher frontmatter, ignore nested SVG titles (7eaeb56)
- **gate:** Make the pre-push suites pass on macOS as well as Windows (ffc032b)
- **mcp:** Keep X-MCP-Readonly on every ado-remote-mcp route (9ef442d)
- **verify-docs:** Check python claims where only python3 is on PATH (22e6daf)
- **pre-push:** Check claims on a first push whose tip is the default branch (24e768f)

### Documentation

- Add author/version frontmatter to every skill, guide and the harness (749afee)
- **readme:** Guide Claude Code / Copilot CLI setup through both routes (35435a4)
- **skills:** Use an absolute path in the plugin install commands (f677dc9)
- Document Langfuse session tracking for Claude Code, Copilot and Kiro (904e69a)
- **sources:** Register SDLC versioning sources and route Microsoft Learn markdown (b0b23fd)
- **machines:** Record that the Mac cannot reach the Azure Databricks workspace (1c6603d)
- **databricks:** Document re-login with databricks auth login -p (bf545da)
- **machines:** Regenerate the macos-workstation CLI inventory (9223ce4)
- Correct stale README rows, document missing script flags (82eab28)
- **machines:** Re-probe the Windows toolchain and record macOS validation gaps (cfb7fe4)
- **cli:** Drop command from quick_start frontmatter (2e81060)
- **ingest-source:** Point to the register's ingestion invariant (7ab9669)
- **docling:** Only DrawingML shapes need LibreOffice in a .docx (3d8f58f)
- **todo:** Track the macOS re-run of the .docx LibreOffice comparison (d33d0e5)
- **docling:** Record the macOS .docx LibreOffice re-run on 2.134.0 (cacd2a5)
- **todo:** Close item 46, record item 33's drawio-mcp re-check (817936f)

### Maintenance

- **verify:** Exempt the Databricks MCP URL path from path claims (d29eadd)
- **verify:** Exempt the Databricks MCP endpoint subpaths (466250c)
- **machine-note:** Drop the ~/.claude/machine.md fallback (61f064d)

### Other

- Exempt git-cliff's venv paths and ea-data-model's guide path from verify_claims (442cdfa)
- Correct TODO 46: v0.1.0 is already tagged and pushed (491ce18)
- Close TODO 49: session-signature now linked into global skills dirs (749728e)

## [0.1.0] - 2026-10-05

### Added

- **fetch-to-markdown:** Add the frontmatter step to the extractor route (e173312)
- **setup:** Write CLAUDE.md per clone instead of tracking it (98ac066)
- Assess toolchain during agent setup (1f5fc9b)
- ADO pipeline and render_page.py; record batch 1 session results (e2f4bf2)
- Add a nothing-to-change branch to setup-agents (ab23e02)
- Add workstation/validation with docx fixtures and hydrated-page list (730ab39)
- **review:** Add the register check and the --corpus ledger to repo_check.py (c271056)
- **verify-docs:** Say which flag exemptions a run is applying (0249fc6)
- **pre-push:** Opt-in ruff step via .pre-push-ruff (2be7cef)
- **pre-push:** Windows shim that runs the tracked hook (be26683)
- **status:** Name the skills each tool serves; README install steps (4798ac7)
- **status:** Detect all installed Python/Node/npm versions; add --csv, --persist (fc82e41)
- **status:** Show progress on stderr while probing (status.py takes a while) (44c0ae4)
- **mcp:** Register the Azure DevOps remote MCP server for Claude + Copilot CLI (af7fb07)
- **sources:** Register six agent-harness references (fca62d9)
- **fetch-to-markdown:** Add the publisher-markdown route (e4b3330)
- **sources:** Register the plan's Claude Code and MCP references (2b1bc0d)
- **workstation:** Install global Python CLIs with uv tool, Python 3.12 (b917483)
- **mcp:** Add the Databricks MCP family for Claude Code and Copilot CLI (75e1860)
- **workstation:** Add confluence-sync-md and its publish/export skills (014e00c)
- **review:** Hold the register's relative links to an allow-list (660a9ca)
- **skills:** Package the global skills as a plugin for Claude Code and Copilot CLI (a2257eb)

### Fixed

- **verify-docs:** Keep the POSIX-path verdict host-independent (f047c25)
- **fetch-to-markdown:** Strip Antora breadcrumbs and pagination (71eb912)
- **fetch-to-markdown:** Cover Doxia, angular.dev, Gatsby and minified links (6d1a1ad)
- **fetch-to-markdown:** Unwrap figures, hrefless anchors and named decorative images (cee3cd0)
- Preserve extracted image formats (8612331)
- **review:** Point the key-document schema at the plan's real path (5ee30ce)
- **verify-docs:** Handle Windows venv alternatives (c47c1f6)
- Support Python 3.12 (cadc739)
- Extend inventory timeout (ba9fcb3)
- Apply workstation review — Copilot machine note, typst, pipx exception (e9b3263)
- Close TODO 3, 7, 11; prove fetch routes; record VS Code and hook settings (b94d704)
- Match Copilot's apply_patch tool in the ruff post-edit hook (dae4ab4)
- Windows path in render_page's missing-playwright message, close item 5 (f3dfe2b)
- **verify-docs:** Wait 120s for a tool probe, and name docling's convert subcommand (b4ce085)
- **verify-docs:** Match git's bracket flag form, exempt an undocumented synonym (9dea3da)
- **machines:** The pre-push hook is installed — correct today's false record (8816462)
- **status:** Python floor matches requires-python (b18592a)
- **status:** Python row probes PATH when the repo has no .venv (968b2b6)
- **types:** Pyright reports 0 errors (317e356)
- **mcp:** Pinned must be a boolean in ado-remote-mcp's setup.md frontmatter (cdfe2d9)
- **fetch-to-markdown:** Resolve every relative target against the page URL (23ca3ef)
- **fetch-to-markdown:** Close omitted end tags, trim link attributes, resolve bare links (5c3e0c6)
- **verify-docs:** Stop reading a command's flags at a bare `--` (59f6143)
- **deps:** Install git-cliff as a dev-group uv dependency, not a dependency (c37d59f)
- **skills:** Add the required owner field to both marketplace manifests (7852ced)

### Changed

- **verify-docs:** One component owns the exemptions (4a53fce)

### Documentation

- Refresh Windows machine state (a950adb)
- Align workstation guidance (a7215f6)
- Clarify bootstrap interpreter usage (82ce640)
- List all linked global skills (8905c5e)
- Point the machine-note fallback at agentic-workbench (837cc39)
- Correct the file-role tables (f91534e)
- **setup-agents:** Route commands through the venv interpreter (111d249)
- State the settings.json merge rule once (80c0b17)
- State the SKILLS-tuple rule once, drop hand-copied skill lists (d786d48)
- State the lifetime, artefact and corpus rules once (c174b0d)
- Close the last two review items (83fab9e)
- **todo:** Close item 1 — ingest-source has run end to end (57748bd)
- **sources:** Add the production stack (5477ef1)
- **todo:** Mark the raw README route proven (c5bd644)
- **sources:** Rename the stacks to experimentation and enterprise (be24da5)
- **sources:** Rename the LLM section to the LLM and agent stack (cc0f1c9)
- Clarify bootstrap and dependencies (4b63a46)
- **guidance:** Add the development plan, remapped to this workbench (7fa6d1b)
- **guidance:** Give the plan's workstation-tooling reference its full path (a3cf4ee)
- Clarify Copilot skill loading (3cae1ea)
- Clarify global skill locations (98c8b07)
- Move repo structure out of AGENTS.md into README (4ab87c1)
- Centralize Windows machine-note linking (09be666)
- Correct prerequisite wording (672b815)
- Fold reviewed new additions into agent instructions (287c5e9)
- Add Code over prompt and Design before build principles (24431c9)
- Record unfinished work in TODO.md and widen the rule to cover it (4bb949d)
- Record ruff hook firing in Claude Code and Copilot CLI on macOS (061565b)
- Trigger-based Design before build, completion table, batch and commit rules (4e251f3)
- Allow subagents for deterministic, approved or bounded work; drop N5 (ab2edcf)
- Allow bounded delegation (9c8ec66)
- Record merged ruff hook and VS Code instruction keys on macOS (0c101a3)
- Record setup-agents' nothing-to-change branch running as written (bdfc693)
- Relink Windows config and re-probe toolchain, narrow item 16 (86781d4)
- Close item 16, VS Code loads global instructions on Windows (d419f95)
- Close item 18, Playwright's Chromium browser is installed (ebb6f57)
- **verify-docs:** List verify_claims.py in the Scripts table, widen the allowlist (7e51b31)
- **workstation:** Settle the Windows SVG question and six text defects (187af2c)
- Record this session's measured state — gates, corpus, machine note (4344474)
- **machines:** Record the Azure DevOps credential setting, correct the pre-push claim (3fa773d)
- **review:** The pre-push hook is copied, not linked, on Windows (7bd6084)
- Close TODO 19, and record the one exemption the hook does not echo (6572b7b)
- README and TODO fixes from the repo review (51ba260)
- **machines:** Align Python requirement (6dc3753)
- **machines:** Bring both machine notes up to date (9d48ba2)
- **setup:** Note that a diverged machine.md is usually staleness, not conflict (6be89f5)
- **fetch-to-markdown:** Word the relative-target rule without path literals (9dc454b)
- Apply the repo review — stale pipx route, dead references, corpus count (61fc46d)
- **todo:** Close item 29, drop the Closed section (bdf9015)
- **mcp:** Explain the Copilot-vs-Claude Entra gap and oauth scope choice for ado-remote-mcp (9b1c681)
- **review:** Allow jqlang.org in the download terminology exception (aab8af2)
- **skills:** Note the repo-root cwd and add a verify step to the plugin install (09d9231)

### Tests

- Check .python-version satisfies requires-python (7849688)

### Maintenance

- Force LF line endings on shell scripts (8587a69)
- Align the project description with README (003cd2b)
- Register jq and the DPACT paper, fix python3 on Windows, refresh TODO item 28 (576236a)
- Adopt SemVer 2.0.0 and a git-cliff changelog (c2b008d)

### Other

- Initial import of the agentic workbench (871ac3c)
- Rename workstation/claude to workstation/agent (9f4af83)
- Add the four-route agent setup index (5c936de)
- Retitle AGENT-INSTRUCTIONS.md for the agent-neutral tree (1888d9c)
- Retitle the agent tree away from one agent's name (5551035)
- Track docs/guidance and retire the last docs/sources references (c1b51fb)
- Rename the corpus to docs/landing-zone, and drop the patterns note (81d701b)
- Apply review findings 1, 3, 4 and 8 (0e14b29)
- Scope the Bedrock requirement to machine state (c429334)
- Apply review findings 3, 4 and 5 (0e7e820)
- Clear the 17 ruff findings (730c327)
- Add a [tool.ruff.lint] config enabling E402 (b5a0451)
- Stop recording tool versions in hand-written prose (f5a6837)
- Sync uv.lock with the dropped ruff floor (a824c51)
- Resolve the install.md version contradiction (12e32e7)
- Move ingestion into a skills/ingest-source skill (7766159)
- Promote pdf-deliverables guidance to a global skill (dc1a27d)
- Split fetch-to-markdown out of ingest-source (3235698)
- Promote fetch-to-markdown to the global skills tree (74c62b2)
- Make skill discoverability a principle, and ignore .claude/ (175451f)
- Correct the pre-push note: stdin, and the half that silently skips (8e62813)
- Stop pre-push hanging when it is not invoked by git (0dc27ba)
- Record the git remote in the machine note (9c0ef86)
- Close three gaps fetch-to-markdown's first real page exposed (a447887)
- Collapse fetch-to-markdown's routing to one server-rendered row (161ae09)
- Add TODO.md for work carried between sessions (3148ac6)
- Add setup-agents skill and link skills into ~/.copilot (3c03358)
- Clear the two ruff findings the installed ruff reports (e86647e)
- Link repo skills with link_config --project; drop hand-written link loops (b6d467d)
- Record that the Copilot CLI loads ~/.copilot/skills (05b4f95)
- Carry the setup-agents open items in TODO.md (5898094)
- Carry the stale README skill list and the Copilot path mismatch in TODO.md (f23e904)
- Point README's global skill list at SKILLS instead of enumerating it (1623345)
- Repoint references after moving INGESTION_GUIDE.md to docs/guidance/INGESTION.md (18b121e)
- Remove docs/guidance/INGESTION.md and restore the three points it alone still held (9244770)
- Add an executive summary to README.md: capabilities and skills (f917bd5)
- Refocus README on agent-enabled workstations; test its skill table (a494556)
- Replace CLAUDE.md's Spec-Driven Development opening with the repo's objective (cb95949)
- Run repo-named unit tests in the pre-push hook (0ebe7d2)
- Run every skill's test suite on push (55ca173)
- State the README's prerequisites: an AI assistant, and a package manager (133e2fb)
- Changes to be committed: (3138991)
- Add TODO item for an Azure DevOps pipeline beside the GitHub workflow (b36d48b)
- Widen TODO.md to committed new work, and correct the ADO item against Microsoft Learn (7beeb7c)
- Rename CLAUDE.md to AGENTS.md (d104e87)
- Route Claude Code and Antigravity to AGENTS.md through one-line imports (e691084)
- Record Copilot's double load of AGENTS.md in TODO item 10, and accept it (4bc06f6)
- Record Copilot's double load of AGENTS.md and the 1.0.83 version in the macOS machine note (f56543b)
- Update TODO item 8 to Copilot CLI 1.0.83, and show Homebrew did not upgrade it (ff43473)
- Fix Windows review portability (3ee7429)
- Align source register title (34a7baa)
- Handle dangling Windows junctions (26a4c22)
- Fix cross-platform claim verification (76310ed)
- Remove stale verifier timing claims (46fbd34)
- Format Python sources with Ruff (f9f8913)
- Changes to be committed: (7446333)
- Changes to be committed: (1da3f94)
- Add approve-each, failing-test-first and TODO recording to Apply mode (5949ef5)
- Strip man-page overstrike before matching help text (7b0daf4)
- Add ruff post-edit hook for Claude Code and Copilot CLI (e4f4c00)
- Add legacy .doc/.ppt route to fetch-to-markdown (8144295)
- Configure Copilot global instructions (9db8863)
- Add workstation readiness status skill (b9e001a)
- Fix workstation skill documentation path (255d633)
- Prevent browser-opening Git help probes (37f1c71)
- **scripts:** Make status.py executable, format test_status.py (0dea5be)
- Changes to be committed: (2f16dc9)
- Add DPACT adoption roadmap (1e726a5)
- Fix jq terminology (61db516)
- Document Windows Git help behavior (2e63f62)
- Discover available Databricks MCP services (a840693)
- Add MCP server setup skill (c2c5df7)
- Correct Unity Gateway setup guidance (0e36e11)
- Integrate MCP setup into agent setup (84e2894)
- Add persisted workstation status reports (3c6b37d)
- Add persisted workstation reports (33f2f91)
- Ignore persisted workstation reports (70e2a48)
- Fix MCP setup skill frontmatter (40ced52)
- Record Copilot MCP validation (638cfcf)
- Changes to be committed: (5cd41e5)
- Bind documentation flags to commands (76045a3)
- Document project validation commands (08ce087)
- Run Pyright through project venv (8bf4ee9)
- Record Windows fresh-clone validation (f1cea8e)
- Clarify Windows validation evidence (3c1908f)
- Harden the pre-push hook and repo_check (355b88f)
- Fix verify-docs version matching, shims and empty scopes (3226a6b)
- Fix workstation scripts, ruff hook and article extractor (184050a)
- Align register, plan markers and ingestion docs (929b6e0)
- Correct workstation docs and name the interpreter per platform (b9a656c)
- Record open items from the repo review (324959b)
- Generate Databricks Genie Agent, AI Search and SQL registrations (c5ac0e0)
- Point the Databricks MCP guide and register at Azure Databricks (cd1f06d)
- Explain where each Databricks value comes from in databricks_mcp.py --help (b85e632)
- Run verify_claims help and version probes in a scratch directory (6bb3748)
- Read only inline code as a command on a prose line; keep git's repo context (cd41649)
- Never probe git with --help in verify_claims (46ffb3b)
- Verify a dotless version claim against a standalone integer (3cc16e8)
- Record that the workspace has no Genie space or AI Search index for TODO 41 (5e1c18e)
- Register Fabric-family MCP servers and pilot fabric-iq-mcp and powerbi-modeling-mcp (c8c38e5)
- Fix the terminology gate and TODO 45's miscount from the Fabric MCP commit (6cc7a39)
- Record the live plugin-route verification on EMA-PF5N4XE7 (56f7012)
- Close TODO 47: the plugin route is installed and verified on both tools (2ccbaba)

