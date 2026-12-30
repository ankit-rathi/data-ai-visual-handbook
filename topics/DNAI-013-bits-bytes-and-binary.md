# DNAI-013 — Bits, Bytes and Binary

**Part:** 2 — Understanding computers and software  
**Position:** Concept 13  
**Prerequisites:** DNAI-009 — Representation, Formats and Encoding; basic familiarity with numbers  
**Selected image:** [`bits-bytes-and-binary-v02.png`](../assets/bits-bytes-and-binary-v02.png)  
**Status:** Teaching text and visual brief remain author-approved. The manually uploaded v02 visual note is author-approved and selected for the published reader page; v01 remains preserved as an earlier approved version.

## Purpose

Explain how digital computers represent information using two-state symbols, how bits group into bytes, and why binary is a practical foundation for digital representation. Connect the abstract idea to familiar content—text, images and sound—without turning the page into a binary-arithmetic or electronics lesson.

This is the bridge from Part 1's idea of representation to the computer itself. The reader should leave understanding that computers do not store words, photographs or sounds in the same form humans experience them: those things are represented through patterns of bits.

## Core teaching

- A **bit** is a binary digit: one of two possible values, conventionally written as 0 or 1.
- **Binary** is a base-2 number system. Each position represents a power of two, just as decimal positions represent powers of ten.
- A **byte** is a group of eight bits. It is a widely used unit for describing digital data size.
- Bits can be grouped into larger units and interpreted according to agreed representation and encoding rules.
- A pattern of bits has no inherent meaning by itself. The system interpreting it must know what the pattern represents and which conventions apply.
- Text, images, audio and other digital content can all be represented as bit patterns, but they use different structures and interpretation rules.
- A bit's two values are a useful abstract model. Physical systems implement them using distinguishable states; do not imply that every computer literally contains tiny switches labelled 0 and 1.

A simple numeric illustration:
- In binary, `101` represents five in decimal: `1×4 + 0×2 + 1×1 = 5`.
- Eight bits make one byte, for example `01000001`. Do not claim that this sequence always means the letter A; it does under a particular character-encoding convention such as ASCII-compatible UTF-8 for that character.

## Simple running example

Use one digital photograph of the Maple plant as the anchor.

Show:
1. A person sees a photograph as a continuous-looking image.
2. A computer stores and processes digital image information as a very large pattern of bits.
3. A tiny illustrative group of bits is enlarged as a teaching magnifier; it is a fragment, not the complete photograph.
4. The same idea applies to text and sound, each interpreted using its own representation rules.

A small side note may show the binary number `101` and its decimal value `5`. Keep the arithmetic to this one example.

## Why it matters

Bits and bytes are the basic language for describing digital data size and representation. Understanding them makes later topics—memory, storage, files, networks, compression and data processing—less mysterious. It also helps readers understand why a computer needs rules to interpret a sequence of bits.

## Important boundaries

This page introduces digital representation at the bit-and-byte level only.

Do not:
- Teach logic gates, Boolean algebra, transistors, voltage thresholds or circuit design.
- Teach binary addition, subtraction, signed integers, floating-point arithmetic or two's complement.
- Teach detailed character encoding, Unicode code points or UTF-8 byte sequences; DNAI-009 introduced encoding conceptually, and deeper treatment belongs in a later technical context if needed.
- Teach image pixels, colour depth, audio sampling or compression in detail.
- Teach RAM, disks, file systems or storage devices; DNAI-015 owns memory and storage.
- Teach network transmission or protocols.
- Suggest that a byte always represents one character.
- Suggest that a bit pattern has meaning without an agreed interpretation.
- Confuse data size units with transmission speed.

Clarify the distinction:
- **DNAI-009:** representation, formats and encoding as concepts.
- **DNAI-013:** the binary bit patterns used by digital computers.
- **DNAI-015:** where data is held while a computer works and where it is kept persistently.

## Suggested page structure

Build one visual journey from a familiar photograph to its digital representation:

1. Draw a clear Maple photograph as the large central object.
2. Show a magnified strip of 0s and 1s emerging from it, labelled **digital representation**.
3. Enlarge one single 0/1 pair and label **bit — one binary digit**.
4. Group eight small bit marks into a bracket labelled **byte — 8 bits**.
5. Add a tiny place-value example showing `101₂ = 5₁₀`.
6. Finish with a short note that the same bit-based foundation can represent text, images and sound when the correct rules are used.

Keep the photograph dominant. The bit strip is a conceptual zoom, not a claim that a whole image is a short binary string.

## Suggested wording

- **Bit:** One binary digit, with a value of 0 or 1.
- **Byte:** A group of eight bits.
- **Binary:** A number system that uses two digits: 0 and 1.

Central takeaway:

**Computers represent digital information as patterns of bits, interpreted using shared rules.**

## What the reader should remember

A bit is a binary digit; eight bits form a byte. Digital content is represented through patterns of bits, and those patterns become meaningful only when interpreted using the appropriate rules.

## Review gates and author approval

- [ ] Bit, byte and binary are distinguished accurately.
- [ ] The byte is shown as exactly eight bits.
- [ ] The binary example `101₂ = 5₁₀` is correct.
- [ ] The photograph-to-bits illustration is clearly a conceptual zoom, not a literal complete encoding.
- [ ] The page explains that bit patterns require interpretation rules.
- [ ] It does not imply that a byte always equals one character.
- [ ] It does not drift into electronics, logic gates or advanced binary arithmetic.
- [ ] It does not pre-teach memory and storage.
- [ ] It is understandable to a complete beginner and uses concise, legible wording.
- [ ] The visual plan has one dominant idea and balanced density.
- [x] Author has approved the text and visual plan.

## Author-approved visual note

The author-uploaded assets/bits-bytes-and-binary-v02.png is the latest author-approved production image and is selected for the published reader page. Preserve v01 unchanged as an earlier approved version; any future revision must use the next version number and retain all earlier versions.

The author has approved both the visual note and companion teaching text. The companion page is published at [DNAI-013 — Bits, Bytes and Binary](../pages/013_bits-bytes-and-binary.md).
