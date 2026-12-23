# Changelog

This file records notable changes to the repository's distributable package. An `Unreleased` entry is repository history, not evidence that a package has been publicly published.

## [Unreleased]

## [1.0.35] - 2026-12-22

### Changed

- Request silence from skill selection through delivery, including during checks and tool use. Keep required replies, questions, limitations and Changes lists intact.
- Test intermediate assistant messages separately from the final reply and host activity indicators.

## [1.0.34] - 2026-12-22

### Changed

- Ordinary proofreading checks each proposed edit for a specific defect and reverts unnecessary edits before delivery. Correct formal, technical and wordy prose keeps its original voice. Explicit rewrites and shortening still apply.
- Add synthetic regression cases for correct technical and formal prose, an isolated agreement error, a conversational rewrite and a genuine usage error.

## [1.0.33] - 2026-12-18

### Added

- Ship a separate Claude skill ZIP with the bundled counting helper. For routine proofreading, Claude recommends its default model and effort. Updated setup and upgrade instructions cover the Plugins menu.
- Claude web smoke tests covered a Markdown count, minimal correction, embedded instructions, unchanged prose, setup advice and shortening. Clipboard fidelity and remote helper identity remain unverified.
- The OpenAI package changes only its version and release notes. Its behavioral evidence remains historical.

## [1.0.32] - 2026-12-17

### Changed

- Align the package with private ProofreaderPro 1.0.32. Only the version and release notes changed since the merged 1.0.30 candidate. The icon is unchanged and its display in ChatGPT remains unverified.
- Since the last GitHub release (1.0.15), the skill accepts writing blocks for ordinary prose, protects literal formatting with safe fences, and checks for restricted data before editing. See the intervening entries for details.
- Reuse the retained 1.0.30 evidence against the merged source. No new behavioral acceptance is claimed.

### Documentation and evidence

- Investigate the private icon through ChatGPT's supported upload UI. Diagnostic private version 1.0.31 populates valid detail icon URLs, but the installed response still omits them and the visible icon remains generic. Record the failed reload/off-on refresh and prepare an unsent support report. Canonical source/directory candidate 1.0.30 and behavioral evidence remain unchanged; 1.0.31 is not a public package release.
- Confirm individual identity approval and the intended icon on the saved 1.0.30 directory draft. Record the portal's blocking restriction on new skills-only submissions; retain the private ChatGPT icon fallback and pending skill scans separately. No review submission or publication occurred.
- Record user-provided 1.0.30 iOS app results on iPhone 13 Pro Max / iOS 27.2.1, preserving case 4's uncertain source/fence transfer and all copy/tool/version limitations. Keep account screenshots out of the repository.
- Until first OpenAI directory publication, limit release holds to publishing blockers; retain other failures and incomplete checks in known issues and to-dos. Real mobile Safari remains deferred; the later identity and directory-icon checks above supersede their earlier deferral.

## [1.0.30] - 2026-11-28

### Changed

- Accept native writing blocks or plain-text code blocks for ordinary prose without extra prompt instructions. Keep complete Changes outside the result and omit Changes for fresh drafts.
- Retain safe fences for literal Markdown, code, nested fences and formatting that a writing block could interpret. Exact copied text and all editing, source-isolation, restricted-data and verified-count requirements remain in force.
- Update the iPhone test prompts for both accepted surfaces; iPhone execution and icon work remain deferred.

## [1.0.29] - 2026-11-28

### Changed

- Put complete Changes accounting before general style detail, retain one full comparison pair per one-sentence transformation, and keep explanatory punctuation outside exact quoted spans.
- Withdraw the unsuccessful separate drafting-skill experiment. Native default formatting remains an explicit release blocker.

## [1.0.28] - 2026-11-28

### Private diagnostic

- Put the separate drafting skill's format contract first. The unchanged default Chrome Chat draft still used a writing block.

## [1.0.27] - 2026-11-28

### Private diagnostic

- Tested a focused drafting skill inside the same private plugin. Sources listed that new skill, but the unchanged ordinary draft still used a writing block.

## [1.0.26] - 2026-11-28

### Changed

- Consolidate the skill into a shorter workflow with one delivery contract for ordinary drafting and editing requests, after the source and restricted-data preflight.
- Keep each full original/revised comparison and all its edit explanations in the same Changes bullet.
- Remove the extra formatting instruction from the email starter.
- Align plugin descriptions with the skill's default fenced chat delivery and full bold Changes.

## [1.0.25] - 2026-11-28

### Private diagnostic

- Aligned the plugin descriptions with the consolidated skill. The ordinary shortening response used a code block and full bold comparisons, but its Changes explanation remained generic. The draft still used a writing block.

## [1.0.24] - 2026-11-28

### Private diagnostic

- Tested a shorter, consolidated skill on ordinary prompts through the actual Chrome Chat picker. The first draft still used an editable writing block.

## [1.0.23] - 2026-11-28

### Private diagnostic

- Tested the early delivery contract with the unchanged ordinary draft prompt. Chrome Chat/Instant still returned an editable writing block.

## [1.0.22] - 2026-11-28

### Changed

- Compare source and result in both directions before sending Changes. Explain small insertions, deletions, and reordering within rewritten clauses.
- Ask for a fenced plain-text reply in the email starter. Check fresh drafts for unsupported details or offers before sending.

## [1.0.21] - 2026-11-28

### Changed

- Rename the plugin's ChatGPT and Codex display name to **ProofreaderPro**, matching the bundled skill. Keep the package ID and `$proofreader-pro` command.
- Use the original WebP artwork after the private PNG check also showed the generic ChatGPT detail-page and starter icons.

## [1.0.20] - 2026-11-28

### Private diagnostic

- Tested the new display name and the same artwork as a 1024×1024 PNG. The new name appeared on the plugin page. ChatGPT still showed the generic detail-page and starter icons. This diagnostic was not published on GitHub.

## [1.0.19] - 2026-11-28

### Changed

- Put the chat reply's opening text fence on the first line for edits and drafts. End after the required content.
- For rewriting and shortening, use complete before and after sentences or paragraphs and explain each edit, including small deletions. Answer help-only questions directly with inline starter prompts.
- Ask one status question for genuinely uncertain restricted data. Keep the fixed stop for apparent real data.

## [1.0.18] - 2026-11-28

### Changed

- Move the contextual restricted-data preflight immediately after Activation, before editing or drafting examples, while identifying the complete source first. Summarize the stop in skill discovery and distinguish product scope from user-overridable editing/style defaults.
- Require the fixed sanitized-resubmission request alone: no automatic redaction, partial safe-sentence edit, count convention, or measurement prelude. Ordinary consent does not expand this scope; fictional/nonfunctional examples and contextual clarification remain supported.

### Validation

- The 1.0.17 native Chat check automatically redacted and edited a live-secret fixture before the fixed stop, and added a count-convention prelude in a separate count fixture. All fixture values were synthetic. Preserve these failures; 1.0.18 needs the focused native preflight gate before broader fresh captures. No fresh acceptance is claimed by this entry. The native fresh-draft format failure remains separate, and EPP-001's existing non-blocking policy is unchanged.

## [1.0.17] - 2026-11-28

### Private candidate

- Saved for private acceptance testing; no GitHub release was published. Native Chat and Safari fresh-draft format failures remain recorded. A later native live-secret check violated the fixed-stop-only contract, leading to the focused 1.0.18 preflight change.

### Changed

- Make fresh drafts use the ordinary-chat plain-text code-block route in the skill discovery description and an early example, including emails and thank-you notes. Keep editable output available when the actual user explicitly requests it. Preserve supplied facts, the existing pronoun rule, and the absence of fictional Changes lists.

### Validation

- The private 1.0.16 Safari check returned a fresh draft in an editable writing block, violating the default output contract. The 1.0.17 prominence change did not clear that failure in native Chat/Safari. Preserve those outcomes and earlier source-bound checks as historical evidence; they do not accept changed 1.0.18 bytes. EPP-001 remains the existing non-blocking native-counting issue.

## [1.0.16] - 2026-11-28

### Private candidate

- Saved for private acceptance testing; no GitHub release was published. A native Safari fresh-draft output-format failure led to the 1.0.17 repair.

### Changed

- Present the preservation, copyable-output, and complete-Changes workflow with the subtitle "Polish text, keep your voice." Keep exact counts and quantitative shortening conditional on successful bundled-helper execution.
- Stop the whole submission when context indicates apparent real restricted personal information or live secrets. Request a sanitized resubmission before editing, quoting, counting, or using tools; do not silently redact or partially return the source. Use contextual clarification for material uncertainty and preserve normal handling of fictional examples, placeholders, sanitized text, and generic discussion.
- Explain the new handling boundary in setup, privacy, architecture, and submission guidance without promising guaranteed detection, legal compliance, or directory approval.

### Validation and release policy

- Changed skill and manifest bytes require fresh source-bound evidence; historical passes are retained for their recorded candidates. See [validation evidence](tests/RESULTS.md) for actual results and remaining native-host limits.
- EPP-001 remains a non-blocking known issue for native character and letter calculation. Deterministic helper correctness, evidence integrity, source isolation, literal clipboard fidelity, complete Changes, and other required regressions retain their existing checks.

## [1.0.15] - 2026-11-28

### Fixed

- Keep revised text literal in Copy code output and encode punctuation in bold Changes quotations with HTML character references. Preserve Markdown delimiters and original backslashes.

### Release policy

- Track native character and letter calculation failures under EPP-001 as a non-blocking known issue and to-do item. Further releases and CI do not require a fresh waiver for this issue. Deterministic helper correctness, evidence integrity, and editing regressions retain their required checks.

## [1.0.13–1.0.14] - 2026-11-28

### Private diagnostic

- Tested revised rendering instructions and a paired output example in the existing private plugin. Later Copy message checks showed that the test setup had pre-escaped submitted Markdown, so those samples do not establish an output escape failure. These candidates were superseded before GitHub release publication.

## [1.0.12] - 2026-11-28

### Fixed

- Add missing vocative commas and choose context-appropriate punctuation for standalone greetings.
- Preserve literal backslashes and other Markdown characters through rendering.
- Explain every independent deletion in Changes, including redundant wording visible in the quoted comparison.

## [1.0.11] - 2026-11-27

### Documentation

- Publish the current README and documented release and existing-installation update workflow.
- Update version and publication notes only; retain the 1.0.9 behavioral baseline without claiming fresh native acceptance.

## [1.0.10] - 2026-11-27

### Documentation

- Present the skill with a short introduction and proofreading example, followed by concise usage, installation, troubleshooting, and maintenance prompts.
- Clarify skill selection in ChatGPT and Codex, and distinguish Claude web from Claude Code setup.
- Preserve existing section links and improve mobile readability.

### Package

- Update the version and release notes. The skill instructions, counting helper, UI metadata, icon, and notices are byte-for-byte unchanged from 1.0.9.
- Retain 1.0.9 behavioral evidence as historical evidence; this documentation release does not establish new model or native-host acceptance. Existing limitations remain unchanged.

## [1.0.9] - 2026-11-25

### Added

- Measure exact text counts and shortening budgets with the bundled offline Python helper when the host can execute it. Preserve literal copyable blocks and full bold Changes quotations.
- Verify saved CLI results against actual source and final measurement commands, with independently reviewed regression and Markdown-rendering evidence.

### Fixed

- Keep the ZIP and local installation consistent by building both from the same validated runtime snapshot.
- Distinguish intentional fragments from agreement errors in regression cases, and document disabling, removal and reinstallation.

### Known limitations

- Chat/Instant still fails the counting fallback and full output/Changes contract. Native shortening verification and complete native copy/source-isolation acceptance remain open. Work-mode smoke checks and passing CLI evaluations do not clear those gaps. See [known issues](KNOWN_ISSUES.md).

## Earlier unreleased preparation

- Add a bundled offline Python helper for exact text measurements, shortening budgets, safe literal blocks, and escaped Changes quotations. Bind helper bytes in new evaluation snapshots and records. Accept CLI captures only after independently collected source/final execution results pass the protected controller and portable CI gate; preserve prior protocol failures. Fix empty and trailing-newline block round trips. Private candidate updates and Safari observations remain separate from behavioral acceptance.

- Build ZIP and local staging from one validated immutable runtime snapshot, and compare payload bytes before promotion. Add regressions for source edits during preparation and corrupted prepared outputs. Add explicit fragment/finite-clause fixtures with reviewer calibration, document host-managed removal, and tighten the counting-execution and shortening-budget acceptance gates. Advertise standalone counting in skill discovery. Retain authorized private Safari candidate tests, including unresolved counting-evidence and shortening failures; native acceptance has not passed.

- Require programmatic counts and candid limitations when counting tools are unavailable; strengthen isolation of source URLs and tool/app commands. Forbid adding recipients or circumstances to meet a word budget, following a recorded simulation failure. Prefer plain-text code blocks with copy and soft-wrap controls where the host supports them. Replace "prose" with "text" in current instructions and listing metadata. Recommend the latest ChatGPT Instant model at its normal setting without claiming package-level model control.

- Replace the generic `$proofread` skill with `$proofreader-pro`; expose `EnglishProofreaderPro` and `ProofreaderPro` as plugin and skill picker labels. Remove the project-specific 8,000-character cap, retain a 1 MiB UTF-8 build safeguard, and migrate the known generated staging layouts through the builder. Add synthetic host/counting cases and a tool-enabled simulation protocol with retained counting and renderer evidence. Recommended-model and installed-host acceptance remain pending.

- Preserve literal Markdown inside bold Changes quotations with display-only escaping; add combined rewrite/shortening regressions. Refuse concurrent evaluation overwrites, require structured evaluation profiles and distinct run evidence, reject empty skill bodies and forbidden raw YAML characters, and tie submission guidance to the reviewed artifact instead of stale counts.

- Reorganize the editing workflow around calculated shortening budgets, complete source wrappers, a before/after edit ledger with bold quoted spans, supported drafting facts, and a final safe-fence check. Preserve all original behavioral assertions and failed captures; record baseline controls, both candidate revisions, and model/effort-specific reruns. At that revision, stronger-model simulations passed; Luna gaps and pending intended-host acceptance remain documented.

- Prepare package 1.0.1: preserve fenced example payloads unless explicitly selected for editing, harden manifest/YAML/icon/character-limit validation, preserve verified outputs on failed builds, and bind new behavioral records to exact inputs and per-assertion verdicts. Historical host observations remain historical; the revised skill requires fresh intended-host acceptance before publication.

- Prepare ChatGPT directory metadata with public policy/support links, worldwide targeting, and a no-commerce declaration; keep portal verification and submission separate.

- Prepare the repository for open-source contributions with community guidance, issue and pull-request templates, and maintainer/security reporting instructions.
- Add deterministic tests and release validation/build tooling; package metadata and release guidance are maintained through pull requests.

The package version is maintained in `plugin.json`. A prepared changelog entry is not proof of publication; verify the matching GitHub release and its attached archive.
