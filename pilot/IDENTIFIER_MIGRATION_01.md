# Book-wide concept identifier migration — Stage 2 and non-image completion

**Project:** The Visual Handbook of Data & AI  
**Author:** Ankit Rathi  
**Branch target:** `main`  
**Migration baseline:** `54f74aa720e157f315f4e7fa8a37e9e7b90bcf0a`  
**Status:** Non-image migration prepared and locally validated; GitHub commit/push verification remains outstanding.

## 1. Locked identifier convention

The permanent, section-independent concept identifier is `DNAI-NNN`, with exactly three digits. Its number is the concept's existing position in `KNOWLEDGE_ARCHITECTURE.md`. Part/series labels remain separate classifications. No concept was renumbered, added, removed, moved or re-scoped.

The former `FND-N` identifiers are represented by the legacy numeric suffixes below. For suffixes 1–99, the former written form used two digits; suffixes 100–112 used three. Each suffix now maps to the same numeric concept position in the permanent DNAI scheme.

## 2. Complete legacy-suffix to permanent-ID mapping

| Legacy numeric suffix | Permanent concept ID |
|---:|---|
| `01` | `DNAI-001` |
| `02` | `DNAI-002` |
| `03` | `DNAI-003` |
| `04` | `DNAI-004` |
| `05` | `DNAI-005` |
| `06` | `DNAI-006` |
| `07` | `DNAI-007` |
| `08` | `DNAI-008` |
| `09` | `DNAI-009` |
| `10` | `DNAI-010` |
| `11` | `DNAI-011` |
| `12` | `DNAI-012` |
| `13` | `DNAI-013` |
| `14` | `DNAI-014` |
| `15` | `DNAI-015` |
| `16` | `DNAI-016` |
| `17` | `DNAI-017` |
| `18` | `DNAI-018` |
| `19` | `DNAI-019` |
| `20` | `DNAI-020` |
| `21` | `DNAI-021` |
| `22` | `DNAI-022` |
| `23` | `DNAI-023` |
| `24` | `DNAI-024` |
| `25` | `DNAI-025` |
| `26` | `DNAI-026` |
| `27` | `DNAI-027` |
| `28` | `DNAI-028` |
| `29` | `DNAI-029` |
| `30` | `DNAI-030` |
| `31` | `DNAI-031` |
| `32` | `DNAI-032` |
| `33` | `DNAI-033` |
| `34` | `DNAI-034` |
| `35` | `DNAI-035` |
| `36` | `DNAI-036` |
| `37` | `DNAI-037` |
| `38` | `DNAI-038` |
| `39` | `DNAI-039` |
| `40` | `DNAI-040` |
| `41` | `DNAI-041` |
| `42` | `DNAI-042` |
| `43` | `DNAI-043` |
| `44` | `DNAI-044` |
| `45` | `DNAI-045` |
| `46` | `DNAI-046` |
| `47` | `DNAI-047` |
| `48` | `DNAI-048` |
| `49` | `DNAI-049` |
| `50` | `DNAI-050` |
| `51` | `DNAI-051` |
| `52` | `DNAI-052` |
| `53` | `DNAI-053` |
| `54` | `DNAI-054` |
| `55` | `DNAI-055` |
| `56` | `DNAI-056` |
| `57` | `DNAI-057` |
| `58` | `DNAI-058` |
| `59` | `DNAI-059` |
| `60` | `DNAI-060` |
| `61` | `DNAI-061` |
| `62` | `DNAI-062` |
| `63` | `DNAI-063` |
| `64` | `DNAI-064` |
| `65` | `DNAI-065` |
| `66` | `DNAI-066` |
| `67` | `DNAI-067` |
| `68` | `DNAI-068` |
| `69` | `DNAI-069` |
| `70` | `DNAI-070` |
| `71` | `DNAI-071` |
| `72` | `DNAI-072` |
| `73` | `DNAI-073` |
| `74` | `DNAI-074` |
| `75` | `DNAI-075` |
| `76` | `DNAI-076` |
| `77` | `DNAI-077` |
| `78` | `DNAI-078` |
| `79` | `DNAI-079` |
| `80` | `DNAI-080` |
| `81` | `DNAI-081` |
| `82` | `DNAI-082` |
| `83` | `DNAI-083` |
| `84` | `DNAI-084` |
| `85` | `DNAI-085` |
| `86` | `DNAI-086` |
| `87` | `DNAI-087` |
| `88` | `DNAI-088` |
| `89` | `DNAI-089` |
| `90` | `DNAI-090` |
| `91` | `DNAI-091` |
| `92` | `DNAI-092` |
| `93` | `DNAI-093` |
| `94` | `DNAI-094` |
| `95` | `DNAI-095` |
| `96` | `DNAI-096` |
| `97` | `DNAI-097` |
| `98` | `DNAI-098` |
| `99` | `DNAI-099` |
| `100` | `DNAI-100` |
| `101` | `DNAI-101` |
| `102` | `DNAI-102` |
| `103` | `DNAI-103` |
| `104` | `DNAI-104` |
| `105` | `DNAI-105` |
| `106` | `DNAI-106` |
| `107` | `DNAI-107` |
| `108` | `DNAI-108` |
| `109` | `DNAI-109` |
| `110` | `DNAI-110` |
| `111` | `DNAI-111` |
| `112` | `DNAI-112` |

## 3. Repository inventory and source-of-truth reconciliation

The remote `main` branch was checked before editing. Its head was `54f74aa720e157f315f4e7fa8a37e9e7b90bcf0a` and its recursive tree contained 236 blobs. The uploaded ZIP also contained 236 files, 210 Markdown files, 112 topic blueprints, 23 reader pages and 26 PNG files. Key governing-file Git blob hashes in the ZIP matched the remote tree, including `README.md`, `KNOWLEDGE_ARCHITECTURE.md`, `CONTEXT_HANDOFF.md` and the first topic blueprint. The ZIP was therefore consistent with the inspected remote baseline for the sampled content and tree inventory; remote `main` remains the authority.

The canonical architecture contains 132 concepts across nine Parts. Existing topic blueprints cover DNAI-001–112. DNAI-113–132 remain planned concepts with no topic blueprint file in this repository snapshot. They were not fabricated or renumbered.

## 4. Topic blueprint migration

All 112 topic blueprint files were renamed to the `topics/DNAI-NNN-[slug].md` convention. In-file IDs, headings, topic metadata, Part labels, prerequisite references, previous/next references, related-concept references and Markdown links were updated. The topic slug and teaching content were preserved.

### Renamed topic files

- `topics/DNAI-001-reality-events-and-observations.md`
- `topics/DNAI-002-observation-and-measurement.md`
- `topics/DNAI-003-entities-attributes-and-relationships.md`
- `topics/DNAI-004-data.md`
- `topics/DNAI-005-information.md`
- `topics/DNAI-006-context-and-meaning.md`
- `topics/DNAI-007-knowledge.md`
- `topics/DNAI-008-data-types-values-and-units.md`
- `topics/DNAI-009-representation-formats-and-encoding.md`
- `topics/DNAI-010-structured-semi-structured-and-unstructured-data.md`
- `topics/DNAI-011-metadata.md`
- `topics/DNAI-012-schemas-semantics-and-vocabularies.md`
- `topics/DNAI-013-bits-bytes-and-binary.md`
- `topics/DNAI-014-computer-hardware.md`
- `topics/DNAI-015-memory-and-storage.md`
- `topics/DNAI-016-operating-systems-and-processes.md`
- `topics/DNAI-017-programming-languages.md`
- `topics/DNAI-018-algorithms.md`
- `topics/DNAI-019-data-structures.md`
- `topics/DNAI-020-software-applications-and-services.md`
- `topics/DNAI-021-networks-the-internet-and-protocols.md`
- `topics/DNAI-022-apis-and-interfaces.md`
- `topics/DNAI-023-distributed-systems-and-failure.md`
- `topics/DNAI-024-cloud-computing.md`
- `topics/DNAI-025-containers-and-serverless-computing.md`
- `topics/DNAI-026-identity-authentication-and-authorisation.md`
- `topics/DNAI-027-files-and-object-storage.md`
- `topics/DNAI-028-databases-and-database-management-systems.md`
- `topics/DNAI-029-data-modelling.md`
- `topics/DNAI-030-relational-data-tables-keys-and-constraints.md`
- `topics/DNAI-031-non-relational-databases.md`
- `topics/DNAI-032-sql-and-queries.md`
- `topics/DNAI-033-data-ingestion.md`
- `topics/DNAI-034-data-transformation.md`
- `topics/DNAI-035-etl-and-elt.md`
- `topics/DNAI-036-batch-processing.md`
- `topics/DNAI-037-streaming-events-and-change-data-capture.md`
- `topics/DNAI-038-data-pipelines-and-orchestration.md`
- `topics/DNAI-039-warehouses-data-lakes-and-lakehouses.md`
- `topics/DNAI-040-data-formats-partitioning-and-compression.md`
- `topics/DNAI-041-distributed-processing-and-query-engines.md`
- `topics/DNAI-042-testing-data-systems.md`
- `topics/DNAI-043-deploying-and-operating-data-systems.md`
- `topics/DNAI-044-data-architecture.md`
- `topics/DNAI-045-data-domains-and-ownership.md`
- `topics/DNAI-046-data-products.md`
- `topics/DNAI-047-data-mesh.md`
- `topics/DNAI-048-data-fabric.md`
- `topics/DNAI-049-self-service-data-platforms.md`
- `topics/DNAI-050-data-contracts-and-interoperability.md`
- `topics/DNAI-051-data-catalogues-and-business-glossaries.md`
- `topics/DNAI-052-data-lineage-and-provenance.md`
- `topics/DNAI-053-data-quality-and-validation.md`
- `topics/DNAI-054-data-observability.md`
- `topics/DNAI-055-master-and-reference-data.md`
- `topics/DNAI-056-data-lifecycle-retention-and-archival.md`
- `topics/DNAI-057-data-stewardship-and-governance.md`
- `topics/DNAI-058-descriptive-diagnostic-predictive-and-prescriptive-analytics.md`
- `topics/DNAI-059-measurement-metrics-and-kpis.md`
- `topics/DNAI-060-data-visualisation.md`
- `topics/DNAI-061-mathematical-thinking-algebra-and-notation.md`
- `topics/DNAI-062-functions-graphs-and-change.md`
- `topics/DNAI-063-vectors-and-matrices.md`
- `topics/DNAI-064-calculus-gradients-and-optimisation.md`
- `topics/DNAI-065-probability.md`
- `topics/DNAI-066-distributions.md`
- `topics/DNAI-067-sampling.md`
- `topics/DNAI-068-descriptive-statistics.md`
- `topics/DNAI-069-estimation-and-uncertainty.md`
- `topics/DNAI-070-hypothesis-testing.md`
- `topics/DNAI-071-correlation-regression-and-causation.md`
- `topics/DNAI-072-experiments-and-ab-testing.md`
- `topics/DNAI-073-bias-and-confounding.md`
- `topics/DNAI-074-forecasting-and-time-series.md`
- `topics/DNAI-075-decision-analysis.md`
- `topics/DNAI-076-artificial-intelligence-machine-learning-and-deep-learning.md`
- `topics/DNAI-077-ml-problem-framing-labels-and-features.md`
- `topics/DNAI-078-supervised-learning.md`
- `topics/DNAI-079-unsupervised-learning.md`
- `topics/DNAI-080-reinforcement-learning.md`
- `topics/DNAI-081-training-validation-and-test-data.md`
- `topics/DNAI-082-models-parameters-loss-and-objectives.md`
- `topics/DNAI-083-model-training-and-optimisation.md`
- `topics/DNAI-084-generalisation.md`
- `topics/DNAI-085-overfitting-underfitting-and-regularisation.md`
- `topics/DNAI-086-data-leakage.md`
- `topics/DNAI-087-distribution-shift-and-model-drift.md`
- `topics/DNAI-088-classification-and-regression.md`
- `topics/DNAI-089-clustering-and-dimensionality-reduction.md`
- `topics/DNAI-090-decision-trees-and-ensemble-methods.md`
- `topics/DNAI-091-vectors-and-embeddings.md`
- `topics/DNAI-092-model-evaluation-and-calibration.md`
- `topics/DNAI-093-model-deployment-and-monitoring.md`
- `topics/DNAI-094-neural-networks-and-sequence-models.md`
- `topics/DNAI-095-tokens-and-tokenisation.md`
- `topics/DNAI-096-language-models-and-next-token-prediction.md`
- `topics/DNAI-097-attention-and-self-attention.md`
- `topics/DNAI-098-transformers.md`
- `topics/DNAI-099-foundation-models-large-language-models-and-multimodal-models.md`
- `topics/DNAI-100-pre-training.md`
- `topics/DNAI-101-fine-tuning-instruction-tuning-and-alignment.md`
- `topics/DNAI-102-context-windows-and-positional-information.md`
- `topics/DNAI-103-prompting.md`
- `topics/DNAI-104-sampling-temperature-and-decoding.md`
- `topics/DNAI-105-information-retrieval-and-semantic-search.md`
- `topics/DNAI-106-vector-search.md`
- `topics/DNAI-107-retrieval-augmented-generation-rag.md`
- `topics/DNAI-108-hallucinations-and-model-limitations.md`
- `topics/DNAI-109-generative-ai-evaluation.md`
- `topics/DNAI-110-inference-and-cost.md`
- `topics/DNAI-111-deploying-and-operating-generative-ai-systems.md`
- `topics/DNAI-112-human-centred-ai-applications-and-interaction.md`

## 5. Reader-page migration

All 23 existing reader-page files retain their original numeric filenames. Their `topic_id`, headings, blueprint paths, previous/next references and other concept references were updated. Image paths and page content were preserved.

### Updated reader-page files

- `pages/001_reality-events-and-observations.md`
- `pages/002_observation-and-measurement.md`
- `pages/003_entities-attributes-and-relationships.md`
- `pages/004_data.md`
- `pages/005_information.md`
- `pages/006_context-and-meaning.md`
- `pages/007_knowledge.md`
- `pages/008_data-types-values-and-units.md`
- `pages/009_representation-formats-and-encoding.md`
- `pages/010_structured-semi-structured-and-unstructured-data.md`
- `pages/011_metadata.md`
- `pages/012_schemas-semantics-and-vocabularies.md`
- `pages/013_bits-bytes-and-binary.md`
- `pages/014_computer-hardware.md`
- `pages/015_memory-and-storage.md`
- `pages/016_operating-systems-and-processes.md`
- `pages/017_programming-languages.md`
- `pages/018_algorithms.md`
- `pages/025_containers-and-serverless-computing.md`
- `pages/028_databases-and-database-management-systems.md`
- `pages/037_streaming-events-and-change-data-capture.md`
- `pages/044_data-architecture.md`
- `pages/112_human-centred-ai-applications-and-interaction.md`

Page statuses were preserved exactly: 12 `published`, 9 `editorial-placeholder`, and 2 `blocked`. The root README now distinguishes these groups rather than listing the two blocked pages as published.

## 6. Documentation, navigation and historical records

All Markdown content containing legacy concept identifiers was migrated: 194 Markdown files in total (112 topic blueprints, 23 reader pages, 13 Part pages, 45 pilot/audit records and `book-pages/README.md`). The following non-topic files contained legacy concept references and were updated:

- `book-pages/README.md`
- `pages/001_reality-events-and-observations.md`
- `pages/002_observation-and-measurement.md`
- `pages/003_entities-attributes-and-relationships.md`
- `pages/004_data.md`
- `pages/005_information.md`
- `pages/006_context-and-meaning.md`
- `pages/007_knowledge.md`
- `pages/008_data-types-values-and-units.md`
- `pages/009_representation-formats-and-encoding.md`
- `pages/010_structured-semi-structured-and-unstructured-data.md`
- `pages/011_metadata.md`
- `pages/012_schemas-semantics-and-vocabularies.md`
- `pages/013_bits-bytes-and-binary.md`
- `pages/014_computer-hardware.md`
- `pages/015_memory-and-storage.md`
- `pages/016_operating-systems-and-processes.md`
- `pages/017_programming-languages.md`
- `pages/018_algorithms.md`
- `pages/025_containers-and-serverless-computing.md`
- `pages/028_databases-and-database-management-systems.md`
- `pages/037_streaming-events-and-change-data-capture.md`
- `pages/044_data-architecture.md`
- `pages/112_human-centred-ai-applications-and-interaction.md`
- `parts/part-01-overview.md`
- `parts/part-01-recap.md`
- `parts/part-02-overview.md`
- `parts/part-02-recap.md`
- `parts/part-03-overview.md`
- `parts/part-03-recap.md`
- `parts/part-04-overview.md`
- `parts/part-04-recap.md`
- `parts/part-05-overview.md`
- `parts/part-06-overview.md`
- `parts/part-06-recap.md`
- `parts/part-07-overview.md`
- `parts/part-07-recap.md`
- `pilot/ARP_01_ASSET_AND_PUBLICATION_INTEGRITY.md`
- `pilot/ARP_02_TECHNICAL_CORRECTION_BRIEFS.md`
- `pilot/ASSET_ALIGNMENT_AUDIT_01.md`
- `pilot/EVALUATION_PILOT_DNAI-044-054-064-074-084.md`
- `pilot/FND-SP-01-data-vs-information.md`
- `pilot/IDENTIFIER_MIGRATION_01.md`
- `pilot/PART_6_INTEGRATED_REVIEW_AND_APPROVAL_01.md`
- `pilot/PASS_0_REPOSITORY_AND_PRODUCTION_BASELINE.md`
- `pilot/PASS_10_PART_6B_COMPLETION.md`
- `pilot/PASS_11_INTEGRATED_REVIEW_AND_APPROVAL_01.md`
- `pilot/PASS_11_PART_7A_COMPLETION.md`
- `pilot/PASS_12_PART_7B_COMPLETION.md`
- `pilot/PASS_1_REPOSITORY_AUDIT.md`
- `pilot/PASS_2_LEARNING_ARCHITECTURE_AUDIT.md`
- `pilot/PASS_2_PART_1_COMPLETION_REVIEW.md`
- `pilot/PASS_3A_FOUNDATIONS_AND_COMPUTING_BLUEPRINT_AUDIT.md`
- `pilot/PASS_3B_PART_2_AND_PART_3_BLUEPRINT_AUDIT.md`
- `pilot/PASS_3C_FND_111_112_BLUEPRINT_AUDIT.md`
- `pilot/PASS_3_PART_2_READER_SYNTHESIS.md`
- `pilot/PASS_4A_PUBLISHED_READER_PAGE_AUDIT.md`
- `pilot/PASS_4B_PLACEHOLDER_AND_NAVIGATION_AUDIT.md`
- `pilot/PASS_4_PART_3_READER_SYNTHESIS.md`
- `pilot/PASS_5_BLUEPRINT_INTEGRATION_AND_READINESS_AUDIT.md`
- `pilot/PASS_5_PART_4A_BLUEPRINTS.md`
- `pilot/PASS_5_VISUAL_PRODUCTION_SYSTEM_AUDIT.md`
- `pilot/PASS_6_PAIRED_REVIEW_AND_SEQUENTIAL_AUTHORING.md`
- `pilot/PASS_6_PART_4B_COMPLETION.md`
- `pilot/PASS_6_PILOT_AND_DECISION_RECORD_AUDIT.md`
- `pilot/PASS_7_PART_2_COMPLETION.md`
- `pilot/PASS_7_PART_5A_COMPLETION.md`
- `pilot/PASS_7_REPOSITORY_INTEGRATION_AUDIT.md`
- `pilot/PASS_8_PART_3_COMPLETION.md`
- `pilot/PASS_8_PART_5B_COMPLETION.md`
- `pilot/PASS_9_PART_6A_COMPLETION.md`
- `pilot/READINESS_PASS_1_EDITORIAL_ARCHITECTURE_AUDIT.md`
- `pilot/READINESS_PASS_2_TEACHING_QUALITY_AUDIT.md`
- `pilot/READINESS_PASS_3_VISUAL_INDEPENDENCE_AND_STORYTELLING_AUDIT.md`
- `pilot/READINESS_PASS_4_VISUAL_IDENTITY_AND_PRODUCTION_PILOT.md`
- `pilot/READINESS_PASS_5_CONTROLLED_PRODUCTION_BATCH_01.md`
- `pilot/VISION_COHERENCE_AUDIT_01.md`
- `pilot/VISION_COHERENCE_AUDIT_02.md`
- `pilot/VISION_COHERENCE_AUDIT_03.md`
- `pilot/VISION_COHERENCE_AUDIT_04.md`
- `pilot/VISUAL_NOTE_AUDIT_AND_REVISION_PLAN.md`
- `pilot/VISUAL_NOTE_RCA_AND_REWORK_REGISTER_01.md`

Additional targeted documentation alignment:
- `README.md` — updated migration status and separated published, placeholder and blocked reader-page lists.
- `assets/README.md` — added a complete 26-PNG asset register and clarified the distinction between permanent concept ID, Part/series label, filename, version and approval/publication status.
- `CONTEXT_HANDOFF.md` — updated repository inventory and added this migration's scope, validation, preservation boundary and continuation instructions.
- `pilot/IDENTIFIER_MIGRATION_01.md` — updated this existing record; no duplicate migration-status file was created.

The evaluation-pilot filename was renamed from `EVALUATION_PILOT_FND-44-54-64-74-84.md` to `EVALUATION_PILOT_DNAI-044-054-064-074-084.md`, and all references were updated. Other historical pilot-record filenames were retained as stable record identifiers. The separate `FND-SP-01` pilot code was also retained because it is a special pilot-record identifier, not a permanent concept ID. Historical dates, review outcomes, author approvals and decision meaning were not rewritten.

## 7. Artwork and asset preservation boundary

No image binary, image filename, embedded visible label, illustration, composition or asset version was changed. All 26 PNG SHA-256 hashes match the pre-migration snapshot.

The visible concept-ID labels inside those PNG files still use the legacy FND form. They require a later artwork-only pass when the complete binary assets are available for inspection. That pass must update only the embedded concept label to the correct DNAI identifier and preserve the Part/series label and all other artwork content.

The two swapped-content v01 assets remain unchanged and unselected:
- `algorithms-v01.png` is associated by filename with DNAI-018 but actually depicts DNAI-112.
- `human-centred-ai-applications-and-interaction-v01.png` is associated by filename with DNAI-112 but actually depicts DNAI-018.

Their corresponding reader pages remain `blocked`. This migration does not resolve the separate asset-integrity issue.

## 8. Validation results

| Check | Result |
|---|---|
| Topic blueprint count | 112 |
| Topic IDs | DNAI-001–DNAI-112; all unique; no gaps in the existing 1–112 sequence |
| Topic filename ↔ in-file ID | All 112 match |
| Topic title ↔ canonical architecture | All 112 match |
| Planned concepts DNAI-113–132 | Retained in architecture; no topic files invented |
| Reader pages | 23; all topic IDs match their page-number identity |
| Reader-page blueprint paths | All resolve |
| Markdown links after renames | 0 broken local links found |
| Reader-page image paths | 0 broken paths found |
| Old topic paths in Markdown | 0 |
| Current legacy FND-N IDs in Markdown text | 0 |
| Malformed DNAI numeric widths | 0 |
| Duplicate/missing topic IDs | 0 |
| Reader-page statuses | Preserved: 12 published, 9 editorial placeholders, 2 blocked |
| Image binaries | 26 of 26 SHA-256 hashes unchanged |
| Topic teaching content | No changes beyond identifier and dependent path updates |
| Reader-page content | No changes beyond identifier and dependent path updates, plus README navigation categorisation |
| Architecture sequence | Unchanged; 132 concepts across nine Parts |

The stale-ID scan intentionally distinguishes `FND-SP-01`, a special pilot-record code, from permanent concept IDs. Historical record filenames that contain older shorthand remain stable where they are record names rather than active topic paths.

## 9. Remaining work

1. Complete the GitHub write/commit step on `main` only after rechecking the current remote head. Do not overwrite any newer commit; stop and reconcile if the head has moved.
2. Verify the resulting commit and the renamed topic tree on GitHub, then update this record and `CONTEXT_HANDOFF.md` with the actual commit SHA and URL.
3. In a later artwork stage, update the visible embedded labels in all 26 PNGs to DNAI identifiers, preserving the artwork and separate Part/series labels.
4. Handle the DNAI-018 / DNAI-112 swapped-content issue through its separate asset correction process; do not disguise it as a label-only migration.
5. Re-run the link, image, stale-ID, status and binary-integrity checks after any future artwork integration.

## 10. Commit record

**No GitHub commit is claimed by this record yet.** The local migration has been prepared and validated against the stated remote baseline. Record the final commit SHA and GitHub URL here only after a successful push and independent remote verification.
