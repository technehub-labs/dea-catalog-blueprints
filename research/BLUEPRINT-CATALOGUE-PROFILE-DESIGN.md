# Blueprint Catalogue Profile Design

> **Status:** Research proposal; non-normative
> **Profile version:** 0.1.0
> **Base allocation authority:** OpenDEAM v0.4.0, retained in `metamodel-pointer.yaml`
> **Inspected schema authority:** OpenDEA Metamodel 1.0.0, immutable source snapshot recorded below
> **Activation:** Blocked pending upstream schema correction, authority/release confirmation, and profile approval

## 1. Purpose

Define the catalogue-specific constraints and content contract for individual Blueprint records without modifying or copying the generated OpenDEA Metamodel schema. The profile is an overlay: the upstream entity schema defines the metamodel-level shape; this catalogue profile adds the minimum requirements needed for a useful, traceable and governable Blueprint asset.

This design does not promote the repository allocation from `planned`, create canonical BLU records, or activate a normative dependency lock.

## 2. Authority and dependency facts

The inspected upstream Blueprint schema is:

- Repository: `technehub-labs/dea-metamodel`
- Artifact: `schemas/entities/blueprint.json`
- Immutable commit: `8da4ebf96f9855a1a1571952f225aaba36951183`
- Git blob SHA: `30952d393a01afc91ef327f4c34433d6c603c31c`
- Transitive base entity schema: `schemas/entities/entity.json`, blob SHA `0bf6fafd7d2fb536f0ef08f953592443d5288193`
- Relationship schema: `schemas/relationships/relationship-instance.json`, blob SHA `fbe116255bf108c47f90c7aa941d68af1175cbfa`
- JSON Schema dialect: Draft 7
- Declared metamodel version: `1.0.0`

The schema provides the base identity fields (`id`, `name`, `type`, `version`, `domain`, `abstraction_level`), optional lifecycle, scope, layers, relationships and metadata. Its version regular-expression is defective after JSON parsing: it does not accept an ordinary value such as `1.2.3`. This is tracked in [dea-metamodel#221](https://github.com/technehub-labs/dea-metamodel/issues/221).

The upstream manifest inspected at the same commit declares Metamodel 1.0.0 as `draft`. The commit is an exact inspected artifact snapshot, not evidence of an approved released dependency. The catalogue must not activate the profile against it until upstream authority and release status are confirmed.

The allocation pointer remains separate. OpenDEAM v0.4.0 governs repository allocation; it is not replaced by the OpenDEA metamodel artifact pin.

## 3. Profile architecture

The profile has three validation layers:

1. **Upstream entity schema:** validates metamodel-owned Blueprint properties and base types.
2. **Catalogue profile overlay:** adds catalogue-required fields and local structures using Draft 7 `allOf` composition.
3. **Semantic and repository conformance:** validates cross-record and cross-file invariants that JSON Schema cannot establish, including target existence, typed target resolution, composition cardinality, source-pin integrity and evidence traceability.

The overlay references the upstream schema by immutable commit URL. The upstream Blueprint schema has transitive references to the relationship-instance schema and the base Entity schema (through `metadata`). A future validator must resolve the complete transitive dependency closure from a pre-fetched, integrity-checked dependency set; it must not fetch mutable `main` or perform arbitrary network resolution during validation. The profile remains non-normative until that resolver and the upstream dependency lock are approved.

## 4. Catalogue-required fields

The profile requires:

- upstream identity: `id`, `name`, `type`, `version`, `domain`, `abstraction_level`;
- `lifecycle_status`, because an admitted record must declare its own lifecycle;
- `purpose` and `scope`;
- `applicability`, including contexts, assumptions, constraints and preconditions;
- `intended_outcomes`;
- `composition.patterns`, containing at least one selected canonical Architecture Pattern;
- `scenarios` and `architecture_views`;
- `decisions`;
- `quality_and_operations`;
- `evidence`;
- `governance`; and
- `open_issues`, which may be an empty array when no known issues remain.

The profile does not make every possible design detail mandatory. Context-dependent architecture views, controls, information classes, operational measures and implementation alternatives are required where applicable and must be explicitly assessed.

## 5. Composition contract

The metamodel allocation defines Blueprint-to-ArchitecturePattern composition with cardinality 1:1..N. The profile therefore requires at least one selected canonical AP.

The canonical relationship instance remains the authoritative edge:

- source: the Blueprint's canonical ID;
- target: the selected AP's canonical ID;
- predicate: `composes`;
- direction: source-to-target, as defined by the upstream relationship-instance schema.

The profile's `composition.patterns` entries are not a second relationship registry. They carry the contextual role, applicability, scenario/view traceability and rationale for each selected pattern. Semantic validation must prove that each entry corresponds to a canonical `composes` relationship and resolves to a canonical AP record.

The current 48 Enterprise Systems Integration associations remain provisional research associations. They are not automatically selected, mandatory or approved composition edges. Individual APs are selected only after contextual review. The proposed role values `direct-supporting` and `conditional-supporting` are profile-local research vocabulary and require approval before normative use.

## 6. Typed external references

External catalogue assets are referenced, not copied. A reference records:

- exact entity type and canonical entity ID;
- owning repository;
- immutable source commit SHA;
- optional record path;
- independent local verification state;
- source lifecycle and source approval when available;
- relationship evidence when a source-owned relationship is relied upon;
- verification timestamp and supporting evidence IDs; and
- unresolved reason or approved deferral details when applicable.

Source lifecycle, source approval and local reference verification are independent facts. A source record being active does not prove its approval; a reference being verified does not approve the source record.

The profile should accept extensible entity types because OpenDEA domain catalogues evolve. The initial reference taxonomy includes ArchitecturePattern, InformationSystemInterface, API, InformationSystemService, InformationSystemFunction, Event, InformationAsset, InformationClass, Control, Capability, Process, Service and ReferenceArchitecture. This list is a discovery aid, not a new metamodel enum.

No source-owned definitions, relationships or record payloads are duplicated into the Blueprint.

## 7. Evidence and traceability

Evidence is a first-class record within the Blueprint and must identify what it supports. Evidence can be stakeholder, operational, architecture, source-catalogue, policy/control, measurement, test or implementation evidence.

Every scenario must identify its actors/systems, trigger, flow, expected outcome and failure conditions, and trace to evidence, decisions and views. Views must identify purpose, scope, concerns, artefact location, owner and traceability. Decisions must record alternatives, selected option, rationale, consequences and trade-offs.

A URI alone is not sufficient evidence. The record must state source, observation/collection date, scope, confidence and review status. Classified or sensitive evidence should be referenced through approved access-controlled locations rather than embedded in the catalogue.

## 8. Lifecycle and approval separation

The profile requires `lifecycle_status` and adopts the upstream lifecycle values exposed in the inspected schema: `proposed`, `planned`, `active`, `deprecated`, `retired`. The catalogue does not invent an `approved` or `published` lifecycle state.

Record review and approval are separate governance decisions. Until an authoritative governance standard is identified, the profile captures accountable owner, reviewers, approver roles and conformance evidence without inventing a review-status enum. Source approval is copied only when supplied by the owning source catalogue and remains separate from local verification.

The repository allocation status, metamodel entity lifecycle and individual Blueprint lifecycle are also separate axes.

## 9. Validation responsibilities

| Rule | Validation layer | Expected behaviour |
|---|---|---|
| Base Blueprint property types and enums | Upstream schema | Draft 7 schema validation |
| Catalogue-required fields | Profile overlay | Draft 7 schema validation |
| At least one selected AP | Profile overlay | `composition.patterns.minItems >= 1` |
| Every selected AP is a canonical AP | Semantic validator | Resolve exact ID in pinned AP catalogue |
| Every selected AP has a `composes` edge from this Blueprint | Semantic validator | Compare source, target and predicate |
| External reference type/ID resolves to the declared source | Semantic validator | Resolve using source repository and immutable pin |
| Source pins are immutable and content identity is verified | Dependency validator | Verify commit and artifact identity |
| Source lifecycle and approval remain distinct | Semantic validator | No status inference or substitution |
| Scenarios, views, decisions and evidence cross-reference | Semantic validator | Reject dangling local IDs |
| Evidence supports a declared scenario/decision/view/requirement | Semantic validator and review | Require traceability and human review |
| Security, privacy, classification and controls assessed | Human governance plus completeness checks | Explicit assessment, including not-applicable rationale |
| Ownership and independent review are credible | Governance review | Human approval; schema cannot establish independence |
| Candidate and research IDs never enter canonical entities | Repository validator | Keep research outside `entities/` |

## 10. Explicit non-goals

- No change to OpenDEAM v0.4.0 allocation or its pointer.
- No local modification of generated OpenDEA schemas.
- No active metamodel dependency lock.
- No new global metamodel entity types or relationship predicates.
- No canonical BLU record creation or canonical ID allocation.
- No automatic admission based solely on a populated schema.
- No conversion of the ESI pilot's view set into a universal blueprint taxonomy.

## 11. Decisions requested from reviewers

1. Confirm that the upstream schema plus local overlay is the correct separation of authority.
2. Confirm the proposed mandatory catalogue fields and the distinction between schema and semantic validation.
3. Confirm that selected AP metadata supplements, rather than duplicates, canonical `composes` relationship instances.
4. Review the extensible typed-reference design and immutable source-pin requirement.
5. Confirm that lifecycle is required while review/approval remains separate pending authoritative governance.
6. Confirm that this profile remains non-normative and inactive until upstream issue #221 and dependency authority gates are resolved.

## 12. Next implementation sequence

After this design is accepted:

1. reconcile reviewer decisions and the upstream schema correction;
2. define fixture records with synthetic identifiers and clearly marked non-canonical status;
3. implement the local Draft 7 overlay resolver and structural validator;
4. implement semantic reference, composition and traceability checks;
5. add negative fixtures for missing AP edges, dangling references, mutable pins, status conflation and untraced evidence;
6. run the existing allocation, authorship and entity-system gates alongside new profile checks; and
7. only then propose repository lifecycle promotion and a canonical pilot admission decision.
