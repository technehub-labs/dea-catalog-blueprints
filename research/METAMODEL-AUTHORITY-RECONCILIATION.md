# Blueprint Metamodel Authority Reconciliation

> **Status:** Research finding and implementation design. This document does not modify either upstream model, introduce canonical Blueprint records, or promote the repository lifecycle.
>
> **Repository:** `technehub-labs/dea-catalog-blueprints`
> **OpenDEAM allocation pin:** v0.4.0
> **OpenDEA Metamodel:** 1.0.0

## 1. Executive finding

The earlier PR #13 draft conflated the lifecycle of the Blueprint entity allocation in OpenDEAM with the lifecycle of an individual Blueprint catalogue record. These are distinct authorities. A further distinction exists inside the OpenDEA Metamodel: the lifecycle of the Blueprint entity definition itself is separate from the lifecycle of each Blueprint instance.

The correct model has three lifecycle axes:

| Axis | Authority | Field | Current state |
|---|---|---|---|
| OpenDEAM allocation | `dea-architecture-framework/model/opendeam-model.yaml` at v0.4.0 | Entity `status` | `planned` |
| OpenDEA metamodel entity | `dea-metamodel/metamodel/dea-metamodel.yaml` and `metamodel/registry/entities.yaml`, Metamodel 1.0.0 | Entity `lifecycle` | `scaffold` |
| Individual Blueprint record | Generated Blueprint JSON Schema and lifecycle vocabulary in Metamodel 1.0.0 | Record `lifecycle_status` | No records yet |

The values are not contradictory. They describe different things. The repository's allocation remains `planned`; the metamodel's Blueprint entity definition is `scaffold`; no individual Blueprint record has been admitted.

## 2. Authority inventory and immutable evidence

### 2.1 OpenDEAM allocation model

| Item | Value |
|---|---|
| Repository | `technehub-labs/dea-architecture-framework` |
| File | `model/opendeam-model.yaml` |
| Pin used by this catalogue | `v0.4.0` |
| Entity ID | `dea:entity-blueprint` |
| Alias | `BLU` |
| Allocation status | `planned` |
| Layer / building block | `L2 / L2-reusable-knowledge` |
| Composition | BLU to AP, label `composed of`, `rel_type: composition`, cardinality `1:1..N` |

The root-model `rel_type` is the architecture model's relationship classification. It is not the same field or vocabulary as the individual relationship predicate in the OpenDEA metamodel.

### 2.2 OpenDEA normative metamodel

| Item | Value |
|---|---|
| Repository | `technehub-labs/dea-metamodel` |
| Normative source | `metamodel/dea-metamodel.yaml` |
| Manifest | `metamodel/manifest.yaml` |
| Metamodel version | `1.0.0` |
| Manifest lifecycle vocabulary | `metamodel/vocabularies/lifecycle.yaml`, version `0.9.0` |
| Blueprint entity ID | `dea:Blueprint` |
| Legacy entity ID | `dea:entity-blueprint` |
| Metamodel entity lifecycle | `scaffold` |
| Class alias | `BLU` |

The normative registry identifies the Blueprint entity as a normative entity with lifecycle `scaffold`. This is the maturity of the semantic entity definition, not the status of this catalogue allocation or any individual Blueprint record.

### 2.3 Generated Blueprint record schema

| Item | Value |
|---|---|
| Schema | `schemas/entities/blueprint.json` |
| Declared metamodel version | `1.0.0` |
| Latest identified schema-file commit | `8da4ebf96f9855a1a1571952f225aaba36951183` |
| Lifecycle field | `lifecycle_status` |
| Lifecycle values | `proposed`, `planned`, `active`, `deprecated`, `retired` |
| Required fields in upstream schema | `id`, `name`, `type`, `version`, `domain`, `abstraction_level` |

The schema lifecycle enum is consistent with the Metamodel 1.0.0 base lifecycle vocabulary. The OpenDEAM root model's `scaffold` and `existing` values must not be added to the record lifecycle enum.

### 2.4 Lifecycle vocabulary

The current lifecycle vocabulary file is version `0.9.0`, latest identified file commit `06a33d06c3d36d2864231797097645e71e958d25`. Its base values are:

- `proposed`
- `planned`
- `active`
- `deprecated`
- `retired`

The vocabulary explicitly permits declared specializations for selected entity types. The Blueprint schema uses the base vocabulary, not the Metric Governance specialization.

## 3. Schema and profile findings

The generated upstream Blueprint schema is an important foundation, but it does not by itself enforce all catalogue-specific admission rules.

### 3.1 Schema fields and structural gaps

| Finding | Upstream schema behaviour | Required catalogue treatment |
|---|---|---|
| Lifecycle | `lifecycle_status` is declared but not in `required` | Require it in the Blueprint catalogue profile |
| Composition | `relationships` is optional | Require at least one valid `composes` relationship to an ArchitecturePattern |
| Typed references | `external_references` only requires `system` and `identifier` | Add a catalogue-profile reference contract with source entity type, exact ID, repository and immutable source pin |
| Evidence and decisions | No dedicated Blueprint-specific structured fields in current schema | Add only as a governed profile extension, not as upstream metamodel entity types by assumption |
| Approval | No Blueprint-specific approval field | Do not invent a serialized approval vocabulary; reconcile governance authority first |
| Version format | Pattern appears over-escaped | Raise upstream schema defect and test corrected generation |

### 3.2 Version-pattern defect

The current generated schema's `version.pattern` is:

```json
"pattern": "^\\\\d+\\\\.\\\\d+\\\\.\\\\d+$"
```

When the JSON Schema is parsed, the resulting regular expression does not accept the ordinary semantic-version value `1.2.3`. A direct regex check against the parsed pattern returned `false` for `1.2.3`.

This is an upstream generated-schema defect, not something this catalogue should patch locally. Raise a change request with `dea-metamodel`, require a correction in the normative generation source, and add positive/negative fixtures to the upstream conformance suite. Until corrected and pinned, do not claim full schema validation for Blueprint records.

### 3.3 Composition predicate mapping

The OpenDEAM v0.4.0 root model declares the BLU-to-AP relationship with `rel_type: composition` and label `composed of`.

The OpenDEA relationship-instance schema uses a canonical `relationship_type` predicate and includes `composes` in its vocabulary. A record-level composition edge should therefore be expressed using the OpenDEA relationship instance shape:

- `source_id`: the Blueprint canonical ID;
- `target_id`: the ArchitecturePattern canonical ID;
- `relationship_type`: `composes`;
- `direction`: `source-to-target`;
- relationship lifecycle and provenance fields as governed by the relationship schema.

The root-model cardinality `1:1..N` must be enforced by a semantic catalogue validator. The generated Blueprint JSON Schema only references relationship instances and does not enforce the minimum number of AP targets or their entity type.

## 4. Pinning requirements

The current `metamodel-pointer.yaml` pins the OpenDEAM root model but does not independently pin the OpenDEA semantic metamodel. These are separate dependencies and must remain separately versioned.

The next implementation should introduce an explicit immutable metamodel dependency declaration containing:

- metamodel repository;
- normative metamodel version;
- immutable commit SHA;
- Blueprint JSON Schema path and content digest;
- relationship-instance schema path and content digest;
- lifecycle vocabulary path, version and content digest; and
- schema dialect and local reference-resolution rules.

A mutable `main` reference is not sufficient for reproducible validation. A release tag may be recorded for human readability, but the resolved commit and artifact digests must be authoritative.

The exact schema and vocabulary commit references above are evidence of the inspected source state. They should be rechecked and pinned through the repository's approved dependency-pointer mechanism before validators are implemented.

## 5. Corrected conformance architecture

Validation should be layered. No single JSON Schema can establish every semantic and governance invariant.

1. **Dependency integrity:** verify immutable OpenDEAM and OpenDEA metamodel pins and their expected files/digests.
2. **Upstream structural schema:** validate record shape against the generated Blueprint schema after its version-pattern defect is corrected.
3. **Catalogue profile:** enforce additional Blueprint-specific required fields and content sections without editing upstream generated schemas.
4. **Relationship semantics:** enforce `composes` direction, source/target entity types, minimum composition cardinality, exact IDs and source authority.
5. **Reference provenance:** verify typed source references and immutable source pins; preserve source lifecycle and source approval separately.
6. **Evidence completeness:** check scenario, view, decision, quality, evidence and governance traceability required by the admitted profile.
7. **Repository governance:** retain the existing allocation, authorship and entity-system gates; add profile checks only after the profile is approved.

## 6. Existing repository gates

The repository already has three CI workflows:

- `validate-allocation.yml` delegates to the OpenDEAM v0.4.0 model validator.
- `validate-authorship.yml` runs the cardinal authorship checks.
- `validate-entity-system.yml` runs the general entity-system gate.

The current entity-system registry declares no Blueprint record profile and no relationship or lifecycle rules because the catalogue has no canonical records. This is intentional at the current `planned` allocation state. A future implementation must register a Blueprint-specific profile and semantic rules as part of a separately reviewed implementation tranche.

## 7. Corrections to PR #13

The following PR #13 proposals are superseded by this reconciliation:

- The OpenDEAM lifecycle is the allocation lifecycle, not the record lifecycle.
- The OpenDEA metamodel entity lifecycle is a third, distinct state.
- The individual Blueprint record lifecycle comes from the Metamodel 1.0.0 lifecycle vocabulary.
- The proposed review states `not-submitted`, `in-review`, `changes-requested`, `accepted`, and `rejected` are not adopted pending governance-standard reconciliation.
- The OpenDEAM relationship classification `composition` maps to the OpenDEA relationship predicate `composes`; the fields must not be conflated.
- The current schema's version-pattern defect and missing semantic composition constraint block a reliable catalogue record validator.

## 8. Decisions requested

1. Confirm the three lifecycle axes and their separate authorities.
2. Confirm that `lifecycle_status` for individual records uses the OpenDEA Metamodel base lifecycle vocabulary.
3. Confirm that the catalogue profile should require `lifecycle_status` even though the upstream schema currently does not.
4. Confirm the `composition` (root-model rel_type) to `composes` (record-level relationship predicate) mapping.
5. Approve an upstream schema-defect request for the version pattern before local schema validation is treated as authoritative.
6. Approve separate immutable pins for the OpenDEAM root model and OpenDEA semantic metamodel.
7. Confirm that no record approval vocabulary is introduced until its governing standard is identified.

## 9. Non-goals

- No canonical Blueprint records or canonical IDs.
- No lifecycle promotion from `planned`.
- No modification of `metamodel-pointer.yaml`.
- No local patch to generated OpenDEA metamodel schemas.
- No new upstream metamodel entities or relationships.
- No changes to source catalogues.
