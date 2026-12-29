# DNAI-095 — Tokens and Tokenisation

## 1. Identity and place in the book
- **Topic ID and exact title:** DNAI-095 — Tokens and Tokenisation
- **Part / position:** Part 7 — Generative AI; second concept.
- **Required visual header label:** `GENERATIVE AI • DNAI-095`.
- **Prerequisites:** DNAI-009 Representation, Formats and Encoding; DNAI-094 Neural Networks and Sequence Models.
- **Previous and next:** DNAI-094 → DNAI-095 → DNAI-096.

## 2. Teaching responsibility
- **Teaching shape:** Foundational / process.
- **Why this concept needs its own page:** Language models process numerical sequences, not words as people visually see them. Readers need to understand how text is divided into tokens and mapped to identifiers before learning how a language model predicts the next one.
- **Central idea:** Tokenisation divides text into model-specific units called tokens and maps those units to identifiers that a model can process.
- **Beginner-friendly explanation:** A **token** is a unit used by a language model to represent part of an input or output. A tokenizer divides text into tokens and maps them to numerical identifiers from a vocabulary. A token may represent a whole word, part of a word, punctuation, a space or another text fragment. It is not necessarily the same as a word or a character.

Different models can use different tokenizers and vocabularies, so the same sentence may be divided into different token sequences. Common words may be represented compactly, while rare names, unusual spellings, symbols or mixed-language text may be split into several pieces. The model receives the token identifiers and uses them as the sequence it processes; generated text is converted back from tokens into readable form.
- **Why it matters:** Tokenisation affects how text is represented, how much content fits into a model's context window, and—depending on the service—how usage and cost are counted.
- **Example:** The word “unhelpful” might be represented as one token by one tokenizer and as smaller parts by another. A reader sees one word, but the model processes the token sequence chosen by its tokenizer. The exact split is model-specific.
- **Limits / common confusion:** A token is not always a word, syllable or fixed number of characters. Token counts cannot be estimated reliably by counting words alone. Text tokenisation is not the whole story for multimodal systems: images, audio and video may be represented through patches, chunks or other modality-specific units, depending on the model.
- **What the reader should remember:** A tokenizer turns text into a model-specific sequence of tokens and numerical identifiers; tokens are not the same as words.

### Conceptual completeness check
- Explain why models use token identifiers instead of directly processing written words.
- Distinguish tokens from words and characters.
- Recognise that tokenisation differs between models and languages.
- Connect token counts to context capacity and usage.
- Avoid implying all modalities use the same text-token process.

## 3. Boundaries and coherence
- **This page teaches:** Text tokenisation, token vocabularies and the mapping between text fragments and model inputs.
- **It does not teach:** Language-model prediction, context-window limits in detail, decoding strategies, embeddings, image encoders or audio-generation internals.
- **Earlier ideas:** DNAI-009 explains representation and encoding; DNAI-094 introduces neural networks and ordered sequences.
- **Later ideas:** DNAI-096 explains next-token prediction; DNAI-102 explains context windows and positional information.
- **Related topics and distinction:** DNAI-009 covers general data representation and encoding; this page applies tokenisation to model inputs. DNAI-091 explains learned vector embeddings, not the tokenizer's vocabulary IDs. DNAI-102 covers how much sequence context a model can process, not how text is split.
- **Sequence hand-off:** Once text has been represented as tokens, the next concept explains how an autoregressive language model uses preceding tokens to estimate what may come next.
- **Architecture decision:** Keep as-is.

## 4. Visual brief
- **Central mental model:** Written text is divided into model-specific pieces; each piece is mapped to a token identifier that becomes part of the model's input sequence.
- **Main visual:** A short example sentence broken into clearly separated token pieces, each paired with a simple ID marker, then shown as an ordered row entering a model. Use a deliberately illustrative split, not a claim about a named model's tokenizer.
- **Reading path:** Written text → token pieces → token IDs → ordered model input.
- **Essential labels:** TEXT; TOKEN; TOKENIZER; TOKEN ID; MODEL INPUT.
- **Takeaway:** Models process token sequences, not necessarily whole words.
- **Must show:** Tokens may be parts of words, full words or punctuation; the split depends on the tokenizer.
- **Must not imply:** One token equals one word or a fixed number of letters; all models use the same vocabulary.
- **Omit:** Byte-pair encoding algorithms, vocabulary-training internals, token-count tables and provider-specific examples.
- **Density intention:** One short text example with a clear text-to-token-to-ID transformation.

## 5. Companion reader page
Explain vocabularies, token IDs, subword units, why rare or multilingual text can use more tokens, and why token counts influence context capacity and usage. Briefly note that multimodal models may have modality-specific representations. Link DNAI-009, DNAI-094, DNAI-096 and DNAI-102.

## 6. Review and approval
- Teaching text: Author-approved following integrated Pass 11 review — 28 December 2026.
- Architecture and boundary review: Reviewed — integrated Pass 11 review complete; canonical architecture retained.
- Visual brief: Author-approved for editorial direction; image-generation release remains separately gated.
- Image: Not generated.
- Reader page: Not created.
- Author review date: 28 December 2026.

## 7. Production record
Teaching text and visual brief are author-approved following the integrated Pass 11 review. No image has been generated and no image-generation authorisation is implied.
