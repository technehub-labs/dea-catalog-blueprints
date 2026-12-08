# Blueprint Profile Contract Crosswalk

> **Status:** Research proposal; non-normative  
> **Profile:** `dea:blueprint-catalogue-profile` v0.1.0  
> **Purpose:** Record the reconciled mapping between the profile YAML, JSON Schema overlay and supporting record/validation proposals.

## 1. Contract authority within this repository

The profile YAML is the machine-readable statement of the proposed catalogue contract. The JSON Schema overlay expresses structural constraints that can be checked by a Draft 7 validator. The record proposal supplies explanatory detail and the validation design specifies cross-record and governance rules. None is normative until the upstream authority, profile approval and activation gates are satisfied.

## 2. Reconciled field decisions

| Concern | Canonical representation | Structural enforcement | Semantic/governance enforcement |
|---|---|---|---|
| Scope boundary | `scope` string, `included` array, `excluded` array | All three required; `included` has at least one item; `excluded` may be empty | Assess whether exclusions and inclusions define a coherent boundary |
| External catalogue references | Optional top-level `external_catalogue_references` array of typed references | Each supplied item follows `definitions.typedReference` | Require when the Blueprint relies on external catalogue entities; resolve at the declared source pin |
| Intended outcomes | `intended_outcomes[]` items contain `outcome` and singular `success_measure` | Both fields required and non-empty | Assess whether the measure is observable and suitable for the stated outcome |
| Scenario flow | `scenarios[].flow` | Required array with at least one step | Assess scenario completeness, feasibility and coverage |
| Typed relationship evidence | `relationship.predicate`, `relationship.direction`; optional source relationship ID/status and provenance verification | Predicate and direction required when relationship object is present | Resolve source-owned relationship and verify direction, status and provenance |
| Deferred reference | `verification_status: deferred` plus structured `deferral` object | Deferral requires approval reference, authorising role, rationale, scope, review condition and timestamp | Verify approval authority, evidence and bounded exception; never treat as verified |

## 3. Typed-reference contract

Required fields:

- `entity_type`
- `entity_id`
- `repository`
- `source_pin` (40-character immutable Git commit SHA)
- `verification_status`

Optional fields:

- `record_path`
- `source_lifecycle_status`
- `source_approval_status`
- `last_verified_at`
- `evidence_ids`
- `unresolved_reason`
- `deferral`
- `relationship`

The source lifecycle, source approval and local verification status are independent. The profile does not invent a universal source approval enum. Entity types remain extensible; the reference does not duplicate the source-owned entity definition.

## 4. Composition metadata and relationship authority

`composition.patterns[]` records why each selected Architecture Pattern applies, its role and its traceability to scenarios/views. The canonical relationship remains a separately governed relationship instance with the Blueprint as source, the Architecture Pattern as target and `relationship_type: composes`. The metadata array is not a second relationship registry.

The profile requires at least one selected AP and a matching canonical relationship for each selected AP. It does not require every provisional dependency-map association to be selected, nor does it make any individual AP mandatory by default.

## 5. Conditional and human-reviewed constraints

Some constraints cannot be expressed fully in JSON Schema:

- `external_catalogue_references` is conditionally required based on actual dependency claims.
- A deferred reference requires a valid approval artifact from an authority that has not yet been confirmed.
- A selected AP and every typed reference must resolve in its owning repository at the declared immutable source pin.
- Evidence sufficiency, reviewer independence, stakeholder representation and risk acceptance require accountable human review.

The schema therefore validates shape, not authority, truth or approval.

## 6. Non-normative status and activation controls

This crosswalk does not enable canonical authoring, assign canonical IDs, activate a dependency lock or promote the repository from `planned`. Integrated structural validation remains blocked pending correction of [dea-metamodel#221](https://github.com/technehub-labs/dea-metamodel/issues/221) and confirmation of the OpenDEA Metamodel's normative release authority. The deferral fields are profile-local proposals pending governance approval.
