# Blueprint Record Contract and Conformance Assessment

> **Status:** Research proposal for review. This document does not establish a normative record schema, alter the OpenDEAM model, admit canonical Blueprint records, or promote the catalogue lifecycle.
>
> **Repository entity:** Blueprint (`BLU`) — `dea:entity-blueprint`
> **Pinned model:** OpenDEAM v0.4.0, `technehub-labs/dea-architecture-framework/model/opendeam-model.yaml`
> **Current repository status:** `planned`
> **Research candidate:** `BLU-CAND-021` — Enterprise Systems Integration

## 1. Purpose

The preceding research tranches established the candidate inventory, reconciled the Architecture Pattern dependency map, defined the Enterprise Systems Integration pilot scope, and tested that scope against external catalogue authorities and scenario evidence.

This tranche defines the record contract needed to move from research candidates to governed Blueprint records. It addresses four distinct concerns:

1. **Identity and content:** what a Blueprint record must describe.
2. **Composition and references:** how a Blueprint composes canonical Architecture Patterns and references other source-owned entities.
3. **Evidence and provenance:** how claims, decisions and external references can be verified and maintained.
4. **Admission and lifecycle:** what evidence and review are required before a candidate can become a canonical catalogue record.

The proposed contract is deliberately richer than the current high-level metamodel definition. It is a catalogue record profile, not a proposal to add new OpenDEAM entity types.

## 2. Normative boundary and model findings

### 2.1 Pinned OpenDEAM allocation

The repository's `metamodel-pointer.yaml` pins OpenDEAM v0.4.0 and identifies:

| Property | Pinned value |
|---|---|
| Entity | Blueprint |
| Entity ID | `dea:entity-blueprint` |
| Alias | `BLU` |
| Layer | L2 |
| Building block | `L2-reusable-knowledge` |
| Model lifecycle status | `planned` |
| Definition | A composed, reusable target-state design assembled from Architecture Patterns, providing a template for solution design |

The v0.4.0 root model explicitly defines the relationship:

```yaml
- from: BLU
  to: AP
  label: composed of
  rel_type: composition
  cardinality: "1:1..N"
```

This is the structural composition rule. A canonical Blueprint must compose one or more Architecture Patterns. It does **not** mean every candidate AP association is mandatory, nor does it establish that all 48 provisional associations for Enterprise Systems Integration must be selected.

The root model lifecycle is:

```yaml
states_ordered: [proposed, planned, scaffold, existing, deprecated, retired]
```

Forward transitions require a PR and patch version bump. Backward transitions or retirement require an ADR and minor version bump. The catalogue must not invent a competing lifecycle vocabulary.

### 2.2 Distinct model and schema authorities

The repository consumes two related but independently versioned authorities:

1. **OpenDEAM architecture model:** `technehub-labs/dea-architecture-framework/model/opendeam-model.yaml`, pinned by `metamodel-pointer.yaml` to v0.4.0. This governs the Blueprint entity allocation, including `status: planned`, and the structural BLU-to-AP composition relationship.
2. **OpenDEA semantic metamodel:** `technehub-labs/dea-metamodel`, normative metamodel version 1.0.0. Its generated Blueprint JSON Schema and lifecycle vocabulary govern the shape and lifecycle of individual Blueprint records.

These version numbers are not competing versions of one artifact. The OpenDEAM root-model pin does not pin the OpenDEA metamodel schema. The current Blueprint schema identifies `metamodel_version: 1.0.0`; its `lifecycle_status` enum is `proposed`, `planned`, `active`, `deprecated`, `retired`, consistent with the base lifecycle vocabulary 0.9.0. The schema's latest identified file commit is `8da4ebf96f9855a1a1571952f225aaba36951183`; the lifecycle vocabulary's latest identified file commit is `06a33d06c3d36d2864231797097645e71e958d25`.

There are three distinct lifecycle fields to preserve:

| Authority | Field | Current value | Meaning |
|---|---|---|---|
| OpenDEAM v0.4.0 root model | Blueprint entity `status` | `planned` | Allocation maturity in the architecture model |
| OpenDEA Metamodel 1.0.0 registry | Blueprint entity `lifecycle` | `scaffold` | Maturity of the metamodel entity definition |
| OpenDEA Blueprint JSON Schema | Record `lifecycle_status` | No record exists yet | Lifecycle of each individual Blueprint record |

The first two values describe model authorities; neither is the lifecycle of a future Blueprint record. The third is the record-level lifecycle and follows the metamodel vocabulary.

The current generated schema has additional implementation concerns: `lifecycle_status` is declared but not required; `relationships` is optional; the schema does not enforce the root-model BLU-to-AP minimum cardinality; and the `version.pattern` appears over-escaped. These must be handled through upstream schema correction and/or a catalogue-specific profile overlay, not by silently editing the generated metamodel artifact.

### 2.3 Schema pinning and catalogue profile

The existing `metamodel-pointer.yaml` pins OpenDEAM v0.4.0 but does not pin the OpenDEA Metamodel 1.0.0 schema artifact. A second immutable dependency declaration is therefore required, or the existing pointer must be extended under a governed change, to identify the metamodel version, schema commit and lifecycle vocabulary version independently.

The Blueprint catalogue profile may strengthen the upstream record schema (for example, requiring `lifecycle_status` and enforcing at least one typed `composes` relationship to an ArchitecturePattern). It must not redefine upstream semantics or alter generated schemas in this repository. A profile overlay and semantic validator should be versioned and tested independently.

### 2.3 What belongs in the catalogue profile

The Blueprint entity remains the only canonical entity introduced by this proposal. Scenarios, views, decisions, evidence items, external references and pattern selections are **record structures** unless and until the metamodel explicitly defines them as separate entities. They must not be represented as new top-level entity types merely to make the catalogue easier to author.

## 3. Proposed record architecture

The proposed record has a stable identity envelope and a set of content sections.

| Section | Purpose | Admission expectation |
|---|---|---|
| Identity | Canonical ID, name, type, version and domain | Required |
| Definition and scope | Reusable design proposition, purpose, boundaries and exclusions | Required |
| Applicability | Intended adopters, contexts, assumptions, constraints and preconditions | Required |
| Outcomes | Intended outcomes and measurable success criteria | Required |
| Composition | Selected canonical APs and justified composition roles | Required; at least one AP |
| External references | Typed source-owned entities and relationships | Required where relevant; gaps explicit |
| Scenarios | Concrete interaction or operating scenarios | Required |
| Architecture views | Views and traceability to scenarios and decisions | Required; applicability justified |
| Decisions and trade-offs | Options, rationale, consequences and tailoring guidance | Required |
| Quality and operations | NFRs, failure behaviour, security, privacy, operations and support | Required |
| Evidence and provenance | Source, stakeholder, date, scope, confidence and verification | Required |
| Governance | Owner, reviewers, approval evidence and maintenance responsibility | Required |
| Open issues | Unresolved references, assumptions, exceptions and deferrals | Required, may be empty |

The machine-readable companion `BLUEPRINT-RECORD-PROPOSAL.yaml` provides the proposed structure and an illustrative instance profile. It is not a canonical Blueprint record and must not be placed under `entities/`.

## 4. Identity and versioning

### 4.1 Candidate identity is not canonical identity

Research identifiers such as `BLU-CAND-021` and `BLU-LEG-057` are inventory identifiers. They are not canonical DEA identifiers and must never be copied into the canonical `id` field.

A canonical Blueprint identifier must conform to the repository's registered identity pattern and the applicable namespace policy at the time of admission. The existing entity-system registry and future org-wide namespace migration rules remain authoritative. This proposal does not pre-allocate a canonical ID for Enterprise Systems Integration.

### 4.2 Record version

The record's `version` tracks changes to the Blueprint content under the applicable catalogue release policy. It is distinct from:

- the OpenDEAM model version;
- the repository release or Git commit;
- the version of a referenced source record;
- a source repository's snapshot or release identifier; and
- a candidate's research revision.

Every released Blueprint must retain enough provenance to reconstruct the source context used at the time of release.

## 5. Pattern composition

The model's BLU-to-AP composition relationship is mandatory at the entity level: every admitted Blueprint composes at least one AP.

The 48 associations identified for Enterprise Systems Integration remain research evidence only. They are classified as provisional direct-supporting or conditional-supporting associations. Canonical admission requires a deliberate selection and rationale for each AP that is included.

Each selected AP reference should state:

- exact canonical AP ID and entity type;
- source repository and record path;
- source version or immutable commit/release pin;
- composition role in the Blueprint;
- applicability context and linked scenarios/views;
- whether the pattern is direct-supporting or conditional-supporting;
- rationale, constraints, dependencies and known trade-offs;
- source lifecycle and approval states, preserved independently; and
- verification state and date.

No individual AP should be treated as mandatory merely because it appears in the research dependency map. Any future mandatory-pattern rule must be explicit, justified and separately governed.

A pattern reference does not copy the AP definition into the Blueprint. The Blueprint owns the composition rationale and the way selected patterns work together; the AP catalogue owns each pattern definition.

## 6. Typed external references and provenance

External references must be typed, source-owned references, not free-text names or copied entity definitions.

A reference should carry:

| Attribute | Meaning |
|---|---|
| `entity_type` | Canonical source entity type, e.g. IntegrationInterface, API, InformationSystemService, InformationSystemFunction, Event, InformationAsset, InformationClass or Control |
| `entity_id` | Exact source record identifier |
| `repository` | Owning repository in `owner/repo` form |
| `record_path` | Source path where available |
| `source_pin` | Immutable commit SHA or release/tag plus resolved commit |
| `relationship` | Predicate and direction, only where a source relationship is asserted |
| `provenance` | Source evidence and verification details |
| `source_lifecycle_status` | Lifecycle value read from the source record |
| `source_approval_status` | Approval value read from the source record, if present |
| `verification_status` | Local reference verification state |
| `last_verified_at` | Date the source reference was last checked |

Keep three statuses separate:

1. **Source lifecycle:** whether the source record is proposed, planned, scaffold, existing, deprecated or retired according to its own authority.
2. **Source approval:** whether that source record has been approved by its own governance process.
3. **Reference verification:** whether this Blueprint's reference resolves to the intended source record and pinned snapshot.

A source record can be active or existing while its approval is proposed; a reference can resolve correctly while the source record itself remains planned. Neither condition should be hidden or collapsed.

The API Gateway example from PR #12 illustrates why this matters: the API-to-interface `dea:specifies` relationship is source-owned and verified, while the Integration Interface's lifecycle and approval states differ. The Blueprint must reference the relationship rather than recreate it.

### 6.1 Unresolved references

Research records may carry unresolved references with a reason, owner, impact, target resolution date and proposed disposition. Canonical admission should require each material reference to be:

- resolved and pinned;
- explicitly not applicable with rationale; or
- covered by an approved, time-bounded deferral with an owner and risk acceptance.

A missing catalogue population is not permission to invent an identifier. For example, the empty Digital Identity catalogue remains a documented authority gap. Use actual enterprise identity-provider evidence and existing identity-related function/control records where appropriate, without fabricating a Digital Identity record.

## 7. Evidence model

Evidence must support a specific claim, decision, scenario, view, quality target or reference. A generic bibliography is insufficient.

Each evidence item should record:

- stable evidence identifier within the Blueprint record;
- evidence type: stakeholder, operational, architecture, source-catalogue, policy/control, measurement, test, or implementation;
- claim or requirement supported;
- source person/role or authoritative repository;
- evidence URI or controlled location;
- date observed or collected;
- context, scope and applicability;
- confidence and limitations;
- review status and reviewer;
- sensitivity/classification and access restrictions where relevant; and
- whether it is current, superseded or withdrawn.

Stakeholder evidence should identify the stakeholder role and organisational context. Personal details should be minimised. Where confidentiality prevents publication, retain a controlled evidence reference and a non-sensitive summary rather than disclosing protected material in the public catalogue.

Evidence confidence is not approval. A high-confidence observation does not itself grant authority to approve a Blueprint.

## 8. Scenario, view and decision traceability

Scenarios explain the conditions under which a Blueprint is useful. Architecture views expose the structure and decisions needed to realise it. Decisions record why an option was selected or rejected.

For the Enterprise Systems Integration pilot:

- scenarios remain identified as ESI-S01 through ESI-S06;
- architecture views remain ESI-V01 through ESI-V10;
- the minimum initial evidence focus remains S01, S02 and S06;
- each scenario maps to one or more applicable views;
- each significant decision maps to the scenario(s), view(s), evidence and APs it affects; and
- a view should identify its purpose, scope, notation/artifact, owner, status and linked decisions.

The profile should support other blueprint domains without forcing the ESI-specific identifiers or ten-view structure into every Blueprint. The generic structure is reusable; the content and view set are domain-specific.

## 9. Lifecycle and approval are separate axes

The catalogue must preserve the three model/record lifecycle axes established above:

- OpenDEAM allocation `entity.status`: currently `planned`, from the pinned v0.4.0 root model.
- OpenDEA metamodel entity `lifecycle`: currently `scaffold`, from the normative Metamodel 1.0.0 registry.
- Individual Blueprint record `lifecycle_status`: when records exist, use `proposed`, `planned`, `active`, `deprecated`, or `retired`, from the Metamodel 1.0.0 lifecycle vocabulary.

Do not use `scaffold` or `existing` as individual record lifecycle values. Do not interpret the metamodel entity's `scaffold` lifecycle as permission to promote the catalogue allocation from `planned`.

The upstream Blueprint schema currently does not require `lifecycle_status`. The catalogue profile should require it for admitted records, subject to profile approval and validation against the pinned schema. The upstream schema's `relationships` array is also optional; the catalogue profile and semantic validator must enforce at least one canonical `composes` relationship to an ArchitecturePattern for each admitted Blueprint, consistent with the OpenDEAM BLU-to-AP composition cardinality.

Record review/approval is a separate governance concern. The proposed review states in the earlier draft are not adopted: no new approval vocabulary or serialized approval field should be introduced until the authoritative governance standard is identified. Source lifecycle, source approval and local reference verification remain independently represented.

## 10. Admission gates

The proposed gates are sequential, evidence-based and independently reviewable.

| Gate | Required decision |
|---|---|
| A1 — Entity qualification | Demonstrate a reusable composed target-state design, not a single AP, product selection, implementation, framework or domain catalogue |
| A2 — Boundary and scope | Establish purpose, inclusions, exclusions, context and ownership boundaries |
| A3 — Reuse proposition | Show applicability beyond one implementation and identify tailoring points |
| A4 — Composition | Select at least one canonical AP; verify exact IDs, applicability, composition rationale and trade-offs |
| A5 — Authority | Verify typed references, source ownership, source pins, relationships and independent source states |
| A6 — Scenarios and views | Demonstrate concrete scenarios and complete, traceable, applicable views |
| A7 — Stakeholder evidence | Obtain evidence from affected architecture, business, service/operations and governance stakeholders |
| A8 — Quality, risk and controls | Define measurable NFRs, security/privacy/classification/control implications and operational acceptance |
| A9 — Governance | Name accountable owner, independent reviewers, approver roles, maintenance cadence and exception authority |
| A10 — Conformance and release | Pass schema/profile validation, entity-system gates, authorship/allocation checks, link/reference checks and versioned release requirements |

A gate can be marked not applicable only with a recorded rationale and reviewer. A gate cannot be passed by an assertion that evidence will be supplied after admission.

## 11. Enterprise Systems Integration application

The current ESI candidate is not ready for canonical admission. PR #12 established source authority evidence and partial scenario traceability, but the following remain material:

- adopter context and stakeholder evidence;
- measured NFRs and service/operational acceptance;
- record-level service status and approval for the selected ISS;
- event-stream interface, producer/consumer, schema evolution, ordering, retention and replay evidence for S02;
- operational recovery authority, runbooks and incident ownership for S06;
- exact information asset references where applicable;
- authoritative identity/security/privacy references;
- semantic authority maturity and approved source references;
- selected AP composition and per-scenario justification; and
- independent review of the ten-view model against a real or anonymised enterprise context.

The candidate can continue through research and evidence refinement without being assigned a canonical BLU identifier.

## 12. Decisions requested from reviewers

1. Confirm that the record contract is a catalogue profile and does not introduce new metamodel entities.
2. Confirm that the root-model BLU-to-AP cardinality requires at least one AP per canonical Blueprint, while individual AP selections remain contextual and optional.
3. Confirm the separation of source lifecycle, source approval and local reference verification.
4. Confirm immutable source pins and relationship provenance as required reference metadata.
5. Confirm the proposed evidence, scenario/view traceability and admission-gate structure.
6. Confirm the use of the pinned OpenDEAM lifecycle and the need to resolve the exact-version Blueprint schema before normative validation.
7. Confirm that ESI remains a research candidate until adopter and stakeholder evidence is available.

## 13. Explicit non-goals

This tranche does not:

- create a canonical Blueprint record;
- promote the repository lifecycle from `planned`;
- change the metamodel pointer or root model;
- establish a new canonical lifecycle or approval vocabulary;
- assert relationships in external catalogues;
- copy source-owned definitions into Blueprint records;
- make any of the 48 provisional AP associations mandatory; or
- declare Enterprise Systems Integration ready for implementation or procurement.

## 14. Sources

- Repository `metamodel-pointer.yaml` — pinned OpenDEAM v0.4.0 and Blueprint allocation.
- `technehub-labs/dea-architecture-framework/model/opendeam-model.yaml` at tag `v0.4.0` — lifecycle and BLU-to-AP composition.
- `technehub-labs/dea-metamodel/schemas/entities/blueprint.json` on `main` — inspected for schema-version discrepancy only; not treated as the pinned schema.
- PR #7 through PR #12 research artefacts — candidate inventory, AP dependency map, pilot scope and external authority/scenario evidence.
