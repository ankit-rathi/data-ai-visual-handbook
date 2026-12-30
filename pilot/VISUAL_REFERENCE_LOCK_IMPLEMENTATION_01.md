# Visual Reference Lock Implementation 01

**Date:** 30 December 2026  
**Status:** Repository controls implemented; master-image selection intentionally pending author visual confirmation.  
**Scope:** Cross-account visual consistency controls for all future concept visual-note generation.

## 1. Finding

The existing Project Bible and VISUAL-PROMPT v1.2 described the intended notebook identity and warned against corporate infographic layouts. They did not make an actual approved PNG a mandatory generator input, identify a single master reference, define a portable cross-account hand-off, or make direct image comparison an auditable acceptance gate. A text-only prompt cannot guarantee that an image model has seen or reproduced the approved visual language.

## 2. Changes made

- Added `VISUAL_REFERENCE_STANDARD.md` as the single operational authority for master selection, reference inputs, cross-account procedure, style invariants, acceptance, metadata and change control.
- Updated `PROJECT_BIBLE.md` to point to the reference standard without changing VISUAL-IDENTITY v1.1 or its teaching principles.
- Updated `templates/VISUAL_NOTE_PROMPT.md` so actual image references are mandatory and generation stops if the master is not locked or cannot be supplied to the generator.
- Updated `VISUAL_PRODUCTION_PLAN.md` to make reference supply and direct comparison a production gate.
- Updated `README.md` and `CONTEXT_HANDOFF.md` so another account/chat can discover and follow the same process.
- Updated `templates/TOPIC_TEMPLATE.md` so every future image-production record can capture the master, neighbour references, actual image supply, model/interface and direct comparison outcome.

## 3. Important decision deliberately not made

No master image was selected in this implementation. The repository contains multiple approved versions, but the strongest visual master must be selected by inspecting the actual artwork side by side. Declaring one from filenames, version numbers or written descriptions would repeat the original governance failure.

DNAI-008 v02 remains author-approved artwork and is preserved. It is not automatically the master. No image binary, selected asset, topic blueprint, reader page or approval status was changed.

## 4. New generation gate

New visual generation is blocked until the author selects the master and the register records:
- concept and exact asset path;
- immutable Git commit URL;
- SHA-256 checksum;
- author lock date.

For every generation, the master and available previous/next approved concept PNGs must be attached as image inputs in that generation session. Merely mentioning a URL or filename is not enough. The candidate must be compared directly at full resolution, normal page size and thumbnail. Candidates that look like a different publication or drift into corporate/card-based layouts must be rejected and regenerated.

## 5. Validation

- Confirmed all referenced governance files exist and are linked from the project guide.
- Confirmed the standard explicitly separates teaching authority, master visual authority, neighbour continuity references and concept-led composition.
- Confirmed it does not mandate identical page composition or fixed panel counts.
- Confirmed it preserves all approved artwork and does not promote or demote DNAI-008 v02.
- Confirmed the unresolved master selection is visible as a blocking status in the standard, prompt and production plan.

## 6. Outcome and next action

The repository is now portable across accounts and chats at the procedure level. It cannot force an external image generator to obey; consistency is controlled by supplying the same image references and enforcing a direct visual acceptance gate.

**Next:** author visually selects one master from the existing approved artwork. Then record its immutable source and checksum, lock the register, and use it for every subsequent generation. No new image should be generated before that selection.
