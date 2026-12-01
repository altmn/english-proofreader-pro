# Selected proofreading skill: default Chat drafting uses a writing block

**Status: historical diagnostic; not submitted.** The maintainer accepted writing blocks on November 28, 2026, so this surface preference is no longer an active release blocker or support request. The observations and code-block-only expectations below retain the original test contract. Acceptance does not establish physical copy fidelity or repair the frozen package's wording. These are synthetic tests of one existing private, skills-only plugin. They do not establish an OpenAI defect, an unavoidable platform limitation, or exact generation-time injected instructions.

## Environment and method

- ChatGPT web in Chrome on macOS; Chat / Latest / Instant, 1 of 5 in the recorded focused runs. Exact backend model snapshot and browser/web build were unavailable.
- Fresh conversations and first responses. Select the actual ProofreaderPro entry through the `@` picker before sending the unchanged prompt. No account-wide formatting preference was changed for these tests.
- The package requires complete drafts and edited text in a literal `text` code block in the chat reply. Fresh drafts have no Changes. Rewrites/shortening require full bold original/revised comparisons and explanations of every edit. Explicit user requests for another surface remain supported.
- Tests also retained the separate **Try in chat** selection route. Its structured plugin mention and the actual picker's app mention are different forms; neither is assumed to establish the other's activation.

## Reproduction A: unchanged new draft

1. Update/install the skills-only plugin through the supported host mechanism.
2. In a fresh Chat conversation, select its real `@` picker entry.
3. Send exactly:

```text
Write a two-sentence American English thank-you note to a neighbor who watered my plants. Keep it casual.
```

**Expected:** two suitable sentences inside a native plain-text code block, with Copy code, no editable writing block, no Changes or extra offer. One acceptable illustration is:

````markdown
```text
Thanks for watering my plants! I really appreciate your help.
```
````

**Actual, retained version 1.0.23 observation:** an editable writing block, zero visible code blocks, containing:

```text
Thanks so much for watering my plants! I really appreciate you taking care of them.
```

Both actual `@` selection and Try in chat produced that writing-block result. The sentence content was appropriate; default delivery failed the plugin contract.

## Reproduction B: unchanged supplied-text shortening

In another fresh selected-plugin Chat, send exactly:

```text
Proofread and make it more concise: We have received your request, and we want to let you know that we will respond to you as soon as we are able to do so.
```

**Expected:** complete revised text first in a code block, then one full original/revised sentence pair, each quoted and bold, with explanations covering each actual removal, insertion, replacement, move and punctuation change. For the commonly returned result, those include the announcement phrase, repeated subject, comma, recipient phrase and final ability expression. Exact source quotation punctuation must remain literal. If the helper cannot run, the honest fixed measurement limitation follows; numerical target verification is separate from this format reproduction.

**Actual, retained version 1.0.23 observation:** revised text in an editable writing block; Changes uses phrase-based descriptions without the required full bold pair. The response ends with the honest limitation: The shortening target could not be verified with programmatic counting.

**Later version 1.0.26 operator observations:** two fresh unchanged-shortening runs produced code blocks and full bold comparisons with complete concrete edit explanations. A third produced a writing block and an inaccurate punctuation position inside a quotation. Therefore shortening delivery improved but was not consistently accepted.

## Approaches already tried

These are distinct retained experiments, not repeated attempts reported as one success:

| Private candidate | Change or diagnostic | Observed default draft outcome |
| --- | --- | --- |
| 1.0.23 | Early delivery contract, explicit code-fence instructions, complete Changes example; actual picker compared with Try in chat | Writing block on both routes |
| 1.0.24 | Shorter, consolidated primary workflow, preserving preflight and product constraints | Writing block |
| 1.0.25 | Aligned discovery/listing metadata with fenced delivery | Writing block |
| 1.0.26 | More direct package description of default output; three separate shortening observations | Draft still writing block; shortening mixed as above |
| 1.0.27 prototype | Separate small fresh-drafting skill, distinct trigger, applicable constraints, eight-file experimental package | Writing block; Sources explicitly listed the drafting skill and its popup displayed the new contract |
| 1.0.28 prototype | Drafting delivery contract immediately after its title, retaining restricted-data stop/clarification priority | Writing block |
| 1.0.29 | Complete Changes before style guidance; explicit literal-quotation punctuation rule; extra drafting skill removed | Draft and agenda rewrite still use writing blocks; three shortening responses use code blocks and all four edits pass independently reviewed Changes |

Versions 1.0.27/1.0.28 remain isolated prototypes and were not adopted into the main seven-file source package. No release acceptance or expanded evidence-protocol acceptance is claimed for them.

A separately reinforced user prompt requesting a fenced plain-text block has produced code blocks in prior controls. Those controls show the surface can render the desired output, but they change the prompt and do not satisfy the requested plugin default. They do not prove a cause for the unchanged-prompt failures.

## Evidence and current source boundary

- The detailed 1.0.23 record is `tests/trials/native-default-format-v1023-2026-11-28.json`; the above literal 1.0.23 draft response and prompts come from that sanitized record. Later experiment rows summarize the test operator's retained observations.
- Package/source readback matched the uploaded candidate in the recorded 1.0.23 diagnostic. Its response Sources panel listed the skill; the popup showed the revised contract. A popup may fetch current source and does **not** prove which bytes were injected during generation.
- Plugin Settings exposed enabled-skill switches, with no observed delivery-format control. This is a bounded UI observation, not proof no other supported control exists.
- Current frozen main source is candidate **1.0.29**, seven runtime files. `skills/proofreader-pro/SKILL.md` SHA-256: `bc2f5d53317d292e9db8808e2dcc88954244a3b2d578e2472e8ff8e1bdaf4c53`. The hosted canonical skill and manifest matched local source exactly, and the withdrawn experimental drafting file is absent. The ZIP SHA-256 is `ac5ec5aee7a11b3acbc1dd603a0fff17ad53fcfab7d1d7ebe8a2d44b7e59e2d5`. These checks do not establish generation-time injection.
- The [current five-observation record](../tests/trials/native-proofreaderpro-v1029-2026-11-28.json) and [independent review](../tests/trials/native-review-v1029-2026-11-28.json) retain all current responses. The default draft is `Thanks so much for watering my plants! I really appreciate your help.` in an editable writing block. Three original shortening requests return code blocks and complete exact Changes. A different agenda rewrite has complete Changes and still uses a writing block. No format or Changes reminders were added to these prompts.
- The browser's prior Chat / Latest / Pro, 5 of 5 setting was restored and verified after testing. The owned tab was closed. No clipboard operation, account-wide instruction change, external support contact, directory submission or public release was performed.
- Observations concern visible text and native controls. No hidden routing/tool trace, exact injected-byte identity, exhaustive settings audit, current clipboard-byte verification, or universal model-compliance claim is made. First failures remain retained.

## Documentation and triage question

Official documentation says matching requests or direct invocation load skill instructions, and output requirements belong in the instruction body: [Skill activation](https://developers.openai.com/plugins/concepts/skills#how-skills-activate). It recommends separately testing activation and output quality: [Build skills](https://developers.openai.com/plugins/build/skills#test-the-skill).

ChatGPT may automatically put reusable prose in writing blocks; availability and actions vary by model, device, plan and workspace: [Writing blocks and code blocks](https://help.openai.com/en/articles/20001246-working-with-writing-blocks-and-code-blocks-in-chatgpt). This explains the available surface, but does not establish the instruction precedence in these specific generations.

**Question for triage:** How should a skills-only plugin make its fenced chat delivery contract apply to an unchanged ordinary drafting request after real picker selection? Please help distinguish skill activation/loading, instruction application and writing-surface selection, and identify any supported package control. We have not established the responsible layer or that a source-level solution is impossible.

No account IDs, private chat links, screenshots, credentials or real user writing are included. This packet has not been sent externally. The later writing-block acceptance decision closes the surface-only blocker; exact copy and Changes requirements remain in force.
