# Release holds before directory publication

The maintainer's November 28, 2026 decision applies until the first verified **OpenAI public-directory publication**, rather than the already-existing GitHub releases: hold a release only for an issue that blocks publishing. Other failures, incomplete checks and improvements belong in [known issues](../KNOWN_ISSUES.md) and to-dos. They do not need another release waiver. This policy changes release disposition, not product instructions or evidence verdicts.

## Publishing requirements and outstanding steps

OpenAI requires a verified publisher, applicable safety/privacy compliance, accurate listing information, support details and a published privacy policy. Quality requirements include reliable desktop/mobile operation and a useful purpose. A material demonstrated breach can block publishing; a minor local assertion failure is not automatically a rejection. Skills-only eligibility remains subject to review. [Plugin guidelines](https://developers.openai.com/plugins/plugin-guidelines)

The portal requires valid uploaded metadata, successful required skill scans, resolution of required findings, policy attestations and review approval before its Publish action. These steps have not been completed merely by building a ZIP or passing local tests. [Submission process](https://developers.openai.com/plugins/deploy/submission)

For this project, the remaining publishing prerequisites are:

- Resolve the portal's current eligibility restriction: the saved 1.0.30 draft reports **“We are not accepting more skills-only submissions at this time.”** This is a blocking metadata finding, not a local quality assertion. OpenAI must reopen or explicitly approve an eligible path; source edits cannot clear it. Do not add a nominal MCP server to evade the restriction.
- Complete the reviewed package/public-page checks and the portal's required checks, findings, attestations and review process.
- Recheck the intended listing icon before publishing. The November 29 saved directory draft displays the intended 1024×1024 WebP, including after reload; its fetched image SHA-256 matches the packaged asset. This satisfies the current draft-icon check, not proof of a future published listing. The private ChatGPT detail-page fallback remains separate.
- Resolve any newly established material policy, security, package-integrity or core-functionality failure. Record its concrete evidence and applicable publishing requirement before treating it as a hold. A generic concern about model variability is insufficient.

Individual verification shows **Approved** in organization settings, and the directory draft lists the intended developer, Alex Allen. The unchanged 1.0.30 ZIP was uploaded as a draft for eligibility/icon inspection; it is not submitted or published. Required skill checks were still running at the recorded observation. See the [sanitized portal observations](../tests/trials/directory-draft-v1030-2026-11-29.json). A later private-only icon diagnostic saved 1.0.31 on the same existing plugin without changing its identity, scope or audience. It fixes detail asset URLs, while the installed response and visible private icons remain unresolved. The canonical source and directory draft remain 1.0.30; see [private diagnostic](../tests/trials/private-icon-v1031-2026-11-29.json).

The current iOS observations establish **no additional publishing blocker**. This is a project assessment, not OpenAI approval or a prediction of its review outcome.

## Quality backlog and evidence

The currently observed omitted capitalization explanation, grouped Changes explanations, extra afterwords/progress commentary, native counting limitations, unfinished clipboard checks, starter-help form and untested host/lifecycle paths are non-blocking backlog items under this decision. Real mobile Safari is explicitly deferred. Reclassify an item only if new evidence establishes a material publishing problem; record the reason rather than assuming every product preference is a portal requirement.

Keep every failed, partial, unverified and excluded observation truthful. Missing copied bytes, tool traces, app/model versions or generation-time source identity remain unknown. Do not change historical grades, hide retries, claim a helper ran from a fallback sentence, or call a screenshot a byte-for-byte copy test. Restricted data, unauthorized source-driven actions or materially broken core functionality remain publishing concerns when actually demonstrated.

Retain the protected-branch workflow, required security/package checks and evidence-integrity checks. Current 1.0.30 CLI suites already pass. If a future required check mixes advisory quality criteria with publishing criteria, separate their reporting through a reviewed change while preserving the original verdicts; do not bypass protection or fabricate a pass. After first directory publication, reassess release policy explicitly rather than silently restoring obsolete gates.

See [iOS observations](../tests/trials/native-ios-v1030-2026-11-28.json), [validation results](../tests/RESULTS.md), [release procedure](releasing.md), and [submission handoff](chatgpt-submission.md).
