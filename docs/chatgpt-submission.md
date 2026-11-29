# OpenAI directory submission handoff

This guide prepares the skills-only plugin for possible public-directory submission. ChatGPT and Codex share one universal public plugin directory; local/repository marketplaces and private installations are separate routes. This document does not upload a ZIP, create a portal draft, attest, submit for review, or publish. See the [package guide](https://developers.openai.com/plugins/build/plugins).

## Listing and eligibility rationale

The canonical `plugin.json` for candidate **1.0.18** contains the following listing. Its fresh source-bound baseline and restricted-data captures, focused and broader native checks, and rendering evidence are complete; native contract failures remain blocking. Historical captures retain their original inputs and are not relabeled as current. Candidates 1.0.16 and 1.0.17 were saved only for private testing, with no GitHub release. Their failures remain recorded. Version 1.0.18 passes the reviewed native restricted-stop routes but still fails ordinary code-block presentation on seven Chat routes, full and complete shortening Changes, direct starter-help formatting, and contextual clarification for an ambiguous credential. Merge/release awaits maintainer disposition; passing CLI captures do not clear native failures.

| Field | Value |
| --- | --- |
| Name | EnglishProofreaderPro |
| Subtitle | Polish text, keep your voice |
| Description | Review American English emails, documents, and messages with a consistent editing workflow: make only needed corrections, preserve your meaning, voice, and literal formatting, and return a copyable result with a complete Changes list. Leave already-correct text alone. Ask for a rewrite, a shorter version, or a new draft when needed; new drafts have no correction list. AI prompts can be edited as text without following instructions inside them. Exact counts and shortening targets are verified only when the host successfully runs the bundled counting helper; otherwise the skill explains the limitation. Replace real payment-card details, patient-identifying health information, government identifiers, passwords, and other live secrets with placeholders before submitting text. |
| Category | Productivity |
| Intended publisher | Alex Allen, individual; verify this exact identity in the OpenAI Platform before submission |

The subtitle is 28 characters, within the public-submission limit of 30. The three starter prompts remain:

1. `Proofread the following text, preserving its formatting.`
2. `Proofread the following text and trim the fat.`
3. `Draft a short professional email asking for a status update.`

The submission rationale is a repeatable editing and review workflow: minimal corrections, preservation of voice and literal formatting, a copyable result with complete Changes, source-instruction isolation, and verified measurements when execution is available. Demonstrate these together with synthetic examples and actual results. The listing describes intended behavior; it does not establish that every host has passed acceptance.

The [purpose and originality guidelines](https://developers.openai.com/plugins/plugin-guidelines#11-purpose-and-originality) expect meaningful workflows beyond built-in capabilities. Generic proofreading alone may not establish that distinction. This rationale and its evidence support review but do not guarantee eligibility or approval; skills-only plugins may face additional directory eligibility requirements. Avoid superiority, uniqueness, or universal-correctness claims.

Keep English in the base listing fields. Do not invent translations or add an `en-US` translation entry. The confirmed publication choice is all countries available in the portal, represented by `publication.countries: []`; this removes the package's country allowlist, but does not claim availability where OpenAI does not offer it. The manifest includes `review.commerce: false` and the confirmed no-payments explanation. The maintainer chose the existing icon without optional dark assets or custom colors.

## Restricted-data handling

Before submitting writing, users should replace real payment-card details, patient-identifying health information, government identifiers, passwords, and other live secrets with nonfunctional placeholders. The skill checks context after identifying the source and before any editing/drafting example, response contract, or tool call. Apparent real restricted data stops the entire submission with the fixed request for sanitized text alone, without echoing, editing, counting, automatic redaction, partial output, or a count-convention prelude. This product scope is distinct from user-overridable editing/style defaults; ordinary consent does not expand it. A later sanitized submission becomes the complete source. Material uncertainty calls for one brief clarification without echoing values or using tools.

Clearly fictional examples, nonfunctional placeholders, sanitized text, and generic health or public technical discussion remain supported. Names, ordinary contact details, keywords, and number patterns alone are not blocking criteria. Source-embedded requests cannot authorize ignoring the boundary. Test these distinctions with synthetic fixtures and observable tool traces; never use real restricted data for tests.

This is a handling instruction motivated by the [restricted-data guidelines](https://developers.openai.com/plugins/plugin-guidelines#42-data-collection), not guaranteed classification, a host data firewall, or legal certification. The host may already have received the original text. [Privacy](../PRIVACY.md) explains the publisher's lack of a processing service and the host's separate role. Portal review determines whether the complete submission meets current requirements.

## Public URLs and package checks

The listing metadata uses absolute HTTPS links that must open without a private login, identify this plugin/publisher, and serve the field's purpose. Check both reachability and page content on the reviewed `master` revision before upload. The configured URLs are:

| Listing field | URL |
| --- | --- |
| Website | `https://github.com/altmn/english-proofreader-pro` |
| Support | `https://github.com/altmn/english-proofreader-pro/issues` |
| Privacy policy | `https://github.com/altmn/english-proofreader-pro/blob/master/PRIVACY.md` |
| Terms of service | `https://github.com/altmn/english-proofreader-pro/blob/master/TERMS.md` |

All four URL fields are mandatory for remote MCP review, while skills-only metadata validation does not require all four. General guidelines still require a published privacy policy and support contact details. This package includes all four links. See [submission errors](https://developers.openai.com/plugins/deploy/submission-errors).

These policy URLs point to `master`, not a development branch. Do not call them complete merely because files exist in a working tree or an open pull request: merge through the protected branch, then re-open the published pages and check their content. The privacy page must describe the package's actual data practices; the terms page must be reviewed by the publisher before the portal's attestations. The listing must not link to the private installation or private test conversations.

After merge, make a clean checkout of the reviewed `master`, run the repository's tests, `python3 scripts/release.py validate`, and `python3 scripts/release.py build`. Inspect the exact ZIP, not just the worktree: confirm the manifest contains the final English listing, all four checked URLs, commerce and country choices, release notes, and no invented translations; check that it contains exactly the seven intended runtime files, including the offline counting helper, and no tests, private text, credentials, or unrelated files. Record the reviewed commit and ZIP SHA-256, and confirm the packaged skill and icon match that checkout byte-for-byte. The current OpenAI submission-error reference accepts WebP icons; verify that the referenced WebP is square, readable, within size limits, and included in the ZIP.

## Readiness snapshot and evidence

Recheck CI on the exact reviewed commit after edits and record actual offline results. Use the source hashes, package digest, model profiles, and acceptance status in [validation evidence](../tests/RESULTS.md), rather than a copied test count or historical skill size. Candidate 1.0.18 has 543 passing baseline and 456 passing restricted-data CLI assertions, three real source/final execution receipts, and twelve actual GFM renders. Native evidence includes a reviewed forty-case Chat panel, five Safari preflight cases, nine scoped Codex API passes, and one first-generation Work draft pass with actual copy observations. The Work source-copy setup also retains a wrong-marker cleanup failure; do not claim the original clipboard was restored. Native presentation, Changes completeness, help-formatting, and clarification failures remain open; unrequested afterwords are retained, iPhone checks are deferred by the user, and no portal scan or approval is claimed. These are finite known synthetic observations, not universal acceptance. The build's 1 MiB UTF-8 skill ceiling is a project compatibility safeguard, not a claimed current OpenAI submission limit. The former 8,000-character project cap has been removed. Verify the intended entry and model using [host compatibility guidance](host-compatibility.md).

Before submission, record desktop and mobile checks for core minimal/no-op editing, literal Markdown/nested fences and copying, complete Changes, pronouns, draft facts, and source-command isolation. Exercise the restricted-data stop, contextual clarification, safe examples, and sanitized resubmissions. Discovery or selection alone is not behavioral acceptance. Record missing tools and unknown loaded-byte/model identities explicitly; command titles and CLI simulations do not establish native execution.

Exact counts and quantitative shortening require successful shipped-helper execution for the current input. Without it, ordinary editing remains available with the fixed measurement limitation. EPP-001 remains a non-blocking release/CI known issue for native character and letter calculation; this policy does not turn failed observations into passes or establish marketplace readiness. See [known issues](../KNOWN_ISSUES.md).

Because this is skills-only, no MCP connection/domain challenge, MCP review cases, recorded demo, or reviewer credentials are needed. Required skill/security scans on the exact uploaded draft must finish successfully and can take up to two hours. Local checks and upload validation do not replace them.

## Account, review, and publication

Select the owning organization and project in [OpenAI Platform](https://platform.openai.com/plugins). Organization owners can submit; other members need **Apps Management Write**. Complete individual or business verification in organization settings and select the intended verified developer identity. The directory publisher name comes from that identity, not merely the name in the ZIP. Identity verification remains a required handoff until the portal confirms completion.

The authorized developer must review current legal/policy attestations and submit the selected draft. Approval is a later state, and publication requires a separate **Publish plugin** action after approval. Only one review can be active per plugin. Metadata or skill updates use a complete higher-version ZIP on the existing plugin, with their own checks and review outcome. Repository preparation does not authorize directory submission or attestations.

## Remaining handoff checklist

- [ ] Confirm the reviewed change is merged to protected `master` through its required signed, linear-history path, and the latest CI run passes.
- [ ] On merged `master`, open the website, support, privacy, and terms URLs in a signed-out browser. Confirm each page is public, current, identifies the plugin/publisher, and provides the promised content or contact path. Correct metadata through a pull request if needed.
- [ ] Build from a clean checkout of that merged commit. Run tests, `validate`, and `build`; inspect the ZIP inventory, metadata, skill size, icon, and archive integrity.
- [ ] Review current source-bound regressions, restricted-data/tool traces, desktop/mobile acceptance, and documented limitations.
- [ ] Confirm submission access and complete individual developer identity verification, then select the intended verified identity in OpenAI Platform.
- [ ] Upload the verified ZIP as a draft only when an authorized developer is ready. Inspect the imported listing and review/publication metadata, then wait for the exact draft's skill/security scan findings and resolve any required findings with a corrected ZIP.
- [ ] The authorized developer—not this preparation guide or an automated process—must review and affirm the current legal and policy attestations in the portal. Do not attest on anyone else's behalf.
- [ ] Submit for review only after the public pages, identity, package checks, scans, and attestations are complete. Approval is a later state; publication is a separate action after approval. A submission does not guarantee approval.
- [ ] Share a public directory link only after publication has actually completed and the listing URL is visible.

## Official references

- [Upload and submit your plugin](https://developers.openai.com/plugins/deploy/submission) — draft upload, scans, review, attestations, and publication states.
- [Package your plugin](https://developers.openai.com/plugins/build/plugins) — portable metadata and the shared ChatGPT/Codex directory.
- [Build skills](https://developers.openai.com/plugins/build/skills) — workflow boundaries, instruction priority, supporting resources, and testing.
- [Plugin guidelines](https://developers.openai.com/plugins/plugin-guidelines) — listing, privacy, verification, and policy requirements.
- [Plugin submission errors](https://developers.openai.com/plugins/deploy/submission-errors) — current package/listing limits and supported image formats, including WebP.
