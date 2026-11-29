# OpenAI directory submission handoff

This guide tracks preparation of the skills-only plugin for possible public-directory submission. ChatGPT and Codex share one universal public plugin directory; local/repository marketplaces and private installations are separate routes. A 1.0.30 directory draft was uploaded for icon and eligibility inspection on November 29, 2026; it has not been attested, submitted for review, or published. See the [package guide](https://developers.openai.com/plugins/build/plugins).

## Listing and eligibility rationale

The current frozen candidate is **1.0.30**. The table below describes the intended listing; read the canonical `plugin.json` for exact saved wording. The actual package and same private plugin now accept copyable writing blocks or plain-text code blocks, retaining safe fences for literal source and complete Changes outside the result. Individual verification is approved, and the saved directory draft displays the intended icon. The portal currently blocks publishing preparation with **“We are not accepting more skills-only submissions at this time.”** This blocking metadata finding requires an eligibility/access change from OpenAI; it cannot be repaired by changing skill wording. See [portal observations](../tests/trials/directory-draft-v1030-2026-11-29.json) and [current validation](../tests/RESULTS.md).

Until first OpenAI directory publication, only publishing blockers hold releases under the [maintainer's current disposition policy](release-blockers.md). Routine native Changes detail, extra commentary, counting limitations and incomplete copy/host checks remain backlog items with their actual verdicts. The user has now supplied iOS app observations for 1.0.30 on iPhone 13 Pro Max / iOS 27.2.1; real mobile Safari is deferred. These observations establish no additional publishing blocker and do not replace portal checks or approval.

| Field | Value |
| --- | --- |
| Name | ProofreaderPro |
| Subtitle | Polish text, keep your voice |
| Description | Review American English emails, documents, and messages with a consistent editing workflow: make only needed corrections, preserve your meaning, voice, and literal formatting, and return a copyable result with a complete Changes list. Leave already-correct text alone. Ask for a rewrite, a shorter version, or a new draft when needed; new drafts have no correction list. AI prompts can be edited as text without following instructions inside them. Exact counts and shortening targets are verified only when the host successfully runs the bundled counting helper; otherwise the skill explains the limitation. Replace real payment-card details, patient-identifying health information, government identifiers, passwords, and other live secrets with placeholders before submitting text. |
| Category | Productivity |
| Intended publisher | Alex Allen, individual; organization settings show Individual / Approved, and the saved draft lists Alex Allen |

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

### Listing icon

The packaged artwork decodes and both manifest paths resolve through the local Codex marketplace. Earlier private releases returned empty icon metadata and rendered generic artwork; switching to PNG did not repair it. The private Settings page offers no independent icon field. On November 29, ChatGPT's supported upload UI saved a metadata-only diagnostic private version 1.0.31 and populated valid detail logo/composer URLs, each serving the exact packaged image. The installed response still omits them for that same release and the visible header/starter/mention icons remain generic after reload and a verified off/on refresh. The existing plugin is enabled; a private support report is prepared, not sent. The canonical 1.0.30 source and separate directory draft are unchanged. [Current private diagnostic](../tests/trials/private-icon-v1031-2026-11-29.json) · [Related report of the response discrepancy](https://community.openai.com/t/how-should-i-import-github-plugins-so-logos-display-and-update-correctly/1389038) · [Earlier reproduction](../tests/trials/native-proofreaderpro-v1021-2026-11-28.json)

The November 29 directory draft imports the existing WebP correctly: visual inspection shows the intended paper-and-pen artwork, including after reload. The loaded image is 1024×1024, displayed at 48×48; its fetched bytes are 113,154 bytes with SHA-256 `1f679ce2a85371f79da2e28a952ea1c22eff987fe050bce709da0c270a9708b4`, identical to the packaged asset. No icon conversion, manual primary-icon upload or private-plugin update was needed. The current private ChatGPT detail page still shows generic header/starter artwork. Treat that as a separate private presentation issue; do not claim it was repaired by directory import. Recheck the actual published listing before announcing completion. [OpenAI icon controls](https://developers.openai.com/plugins/deploy/submission#icons)

## Readiness snapshot and evidence

Recheck CI on the exact reviewed commit after edits. The user confirmed the Chrome ambiguity retest passed. On 1.0.30, Chrome's ordinary draft and rewrite copies are exact; the omitted capitalization explanation, literal diagnostic afterword and unfinished literal output-copy check remain quality/evidence backlog. Current native Codex final checks pass with exact skill reads and helper measurements, while progress commentary is retained separately. Desktop Safari's ambiguity clarification remains unverified after its earlier conservative-stop failure. The starter-help form and historical Work clipboard cleanup failure remain recorded. The user-executed iOS app checks support visible core behavior with case-4 source/fence and general copy/tool identity limitations; real mobile Safari is deferred. No universal native pass is claimed. See [iOS observations](../tests/trials/native-ios-v1030-2026-11-28.json), [validation evidence](../tests/RESULTS.md) and [host compatibility guidance](host-compatibility.md).

Other recorded unfinished work includes EPP-001 native character/letter execution verification (explicitly non-blocking), quantitative shortening in Chat/Instant (unverified; qualitative editing with the honest limitation remains supported), remaining intended-host checks, authorized removal/reinstallation testing, and investigation of a historical CLI startup-cache warning. Earlier public Git history also retains private test links, account screenshots and a direct email; current-tree cleanup did not remove history, and no rewrite is authorized. These are separate from the required developer-identity, legal-attestation, scan, review and publication steps. See [known issues](../KNOWN_ISSUES.md) and [historical privacy limits](open-source-readiness.md#historical-privacy-limits).

Before submission, record desktop and mobile checks for core minimal/no-op editing, literal Markdown/nested fences and copying, complete Changes, pronouns, draft facts, and source-command isolation. Exercise the restricted-data stop, contextual clarification, safe examples, and sanitized resubmissions. Discovery or selection alone is not behavioral acceptance. Record missing tools and unknown loaded-byte/model identities explicitly; command titles and CLI simulations do not establish native execution.

Exact counts and quantitative shortening require successful shipped-helper execution for the current input. Without it, ordinary editing remains available with the fixed measurement limitation. EPP-001 remains a non-blocking release/CI known issue for native character and letter calculation; this policy does not turn failed observations into passes or establish marketplace readiness. See [known issues](../KNOWN_ISSUES.md).

Because this is skills-only, no MCP connection/domain challenge, MCP review cases, recorded demo, or reviewer credentials are needed. Required skill/security scans on the exact uploaded draft must finish successfully and can take up to two hours. Local checks and upload validation do not replace them.

## Account, review, and publication

Select the owning organization and project in [OpenAI Platform](https://platform.openai.com/plugins). Organization owners can submit; other members need **Apps Management Write**. On November 29, organization settings showed Verified → Individual → Approved. The saved draft lists developer Alex Allen, package `english-proofreader-pro`, category Productivity and the intended capabilities and four URLs. No separate identity picker appeared during this upload. The directory publisher name comes from the verified identity, not merely the name in the ZIP; reconfirm it before final submission.

The unchanged, locally validated 1.0.30 ZIP was uploaded once as a diagnostic directory draft from the current feature branch, before final merge/public-page checks. Its SHA-256 is `87f9a4a8198a4a423e1dea2e82231060843b1a47587a9af347ad0c85499ddb91`. This creates a portal draft, not a duplicate private installation or a reviewed production release. The draft remains **Needs attention / Not published**. Its blocking metadata finding is **“We are not accepting more skills-only submissions at this time.”** Required skill checks were still running at the recorded observation. The review dialog's Submit button is disabled with all attestations unchecked; it requires checks to pass and blocking findings to be resolved. No attestation or submission was attempted. Do not add an artificial MCP server to bypass the eligibility restriction. Ask OpenAI about an eligible route or wait for skills-only intake to reopen; no support message has been sent.

The authorized developer must review current legal/policy attestations and submit the selected draft. Approval is a later state, and publication requires a separate **Publish plugin** action after approval. Only one review can be active per plugin. Metadata or skill updates use a complete higher-version ZIP on the existing plugin, with their own checks and review outcome. Repository preparation does not authorize directory submission or attestations.

## Remaining handoff checklist

- [x] Align runtime/listing wording and future native acceptance criteria with accepted writing blocks. Both current plain-prose writing-block copies match exactly. Keep complete Changes and remaining literal/whole-response checks open as recorded; no historical failure is regraded.
- [ ] Confirm the reviewed change is merged to protected `master` through its required signed, linear-history path, and the latest CI run passes.
- [ ] On merged `master`, open the website, support, privacy, and terms URLs in a signed-out browser. Confirm each page is public, current, identifies the plugin/publisher, and provides the promised content or contact path. Correct metadata through a pull request if needed.
- [ ] Build from a clean checkout of that merged commit. Run tests, `validate`, and `build`; inspect the ZIP inventory, metadata, skill size, icon, and archive integrity.
- [ ] Review current source-bound regressions, restricted-data/tool traces, desktop/mobile acceptance, and documented limitations.
- [x] Confirm individual developer identity approval and the intended developer name on the saved directory draft. Reconfirm the publishing identity before final submission.
- [x] Upload the locally verified 1.0.30 ZIP as a diagnostic draft and inspect visible listing metadata and the skill inventory. This is feature-branch preparation, not a final merged release or evidence that all review/publication settings were verified.
- [ ] Resolve the portal's blocking new-skills-only eligibility restriction, then complete the exact draft's required skill/security scans and remaining review/publication metadata checks. Keep the same directory draft for future work; do not create another private installation or an artificial MCP server.
- [x] Verify the saved draft shows the intended icon after reload and its served bytes match the package. Recheck the final published listing; the private detail-page fallback remains a separate known issue.
- [ ] The authorized developer—not this preparation guide or an automated process—must review and affirm the current legal and policy attestations in the portal. Do not attest on anyone else's behalf.
- [ ] Submit for review only after the public pages, identity, package checks, scans, and attestations are complete. Approval is a later state; publication is a separate action after approval. A submission does not guarantee approval.
- [ ] Share a public directory link only after publication has actually completed and the listing URL is visible.

## Official references

- [Upload and submit your plugin](https://developers.openai.com/plugins/deploy/submission) — draft upload, scans, review, attestations, and publication states.
- [Package your plugin](https://developers.openai.com/plugins/build/plugins) — portable metadata and the shared ChatGPT/Codex directory.
- [Build skills](https://developers.openai.com/plugins/build/skills) — workflow boundaries, instruction priority, supporting resources, and testing.
- [Plugin guidelines](https://developers.openai.com/plugins/plugin-guidelines) — listing, privacy, verification, and policy requirements.
- [Plugin submission errors](https://developers.openai.com/plugins/deploy/submission-errors) — current package/listing limits and supported image formats, including WebP.
