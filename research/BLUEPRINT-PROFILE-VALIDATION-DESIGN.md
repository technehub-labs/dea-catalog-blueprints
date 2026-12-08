# Blueprint Profile Validation Design

> **Status:** Research proposal; non-normative  
> **Profile:** `dea:blueprint-catalogue-profile` v0.1.0  
> **Depends on:** `research/BLUEPRINT-CATALOGUE-PROFILE-DESIGN.md` and `research/BLUEPRINT-CATALOGUE-PROFILE.yaml`  
> **Activation:** Blocked; this design does not enable canonical Blueprint authoring.

## 1. Purpose

Define the validation contract and fixture strategy for the proposed Blueprint catalogue profile. This work separates what can be checked structurally, what requires repository and cross-record knowledge, and what remains a governance judgement.

The deliverable is a testable specification, not a production validator. The upstream Blueprint schema remains blocked by [dea-metamodel#221](https://github.com/technehub-labs/dea-metamodel/issues/221), and the inspected OpenDEA Metamodel 1.0.0 manifest remains draft. No mutable network resolution, local patching of generated schemas, canonical ID allocation, or lifecycle promotion is authorised.

## 2. Validation architecture

Validation is specified as five ordered stages. A later stage must not conceal a failure in an earlier one.

| Stage | Responsibility | Outcome |
|---|---|---|
| V0 Dependency integrity | Confirm approved authority, immutable commit pins, expected artifact paths and blob identities | Block if authority or dependency closure is not approved or reproducible |
| V1 Structural profile | Validate a candidate against the upstream Blueprint schema plus the catalogue overlay using the pinned Draft 7 dependency closure | Pass/fail; currently blocked for integrated use |
| V2 Repository identity and composition | Validate canonical identity, source ownership, selected AP targets and canonical `composes` relationship instances | Pass/fail |
| V3 Reference and traceability | Resolve typed references at immutable source pins; validate local IDs and evidence links | Pass/fail or explicitly approved deferral |
| V4 Governance completeness | Assess evidence sufficiency, ownership, independent review, applicability and risk acceptance | Human decision; machine checks only completeness |

The repository's existing allocation, authorship and entity-system checks remain independent gates. A profile validator must not replace or weaken them.

## 3. Contract reconciliation decisions

The merged profile, record proposal and overlay were compared field-by-field. This tranche resolves the five discrepancies identified in the initial validation design:

| Finding | Reconciliation decision | Contract consequence |
|---|---|---|
| `included` / `excluded` requiredness | Both are required catalogue content fields. `included` must contain at least one item; `excluded` may be empty. | Added to the profile YAML required list; retained as required in the overlay. |
| External catalogue references | The property name is `external_catalogue_references`. It is optional at the top level and required only when the Blueprint relies on external catalogue entities beyond its selected AP composition. | Explicitly declared in the profile YAML and mapped to the shared typed-reference contract. |
| Outcome measures | `intended_outcomes` is an array of objects. Each object contains `outcome` and one `success_measure`. There is no separate `success_measures` collection. | Record proposal aligned to the overlay's singular per-outcome field. |
| Scenario flow | The canonical property is `flow`. | Record proposal aligned to the profile YAML and overlay. |
| Typed-reference parity | Relationship evidence has required `predicate` and `direction`, with optional source relationship ID/status and provenance verification. A deferred reference must carry a structured deferral record. | YAML and record proposal now enumerate the same relationship and deferral fields; overlay constrains the deferral object. |

### Deferral contract status

The proposed profile-local deferral object contains `approval_reference`, `authorising_role`, `rationale`, `scope`, `review_condition` and `approved_at`. This is a machine-checkable minimum for a claimed deferral, not a declaration of a new enterprise approval authority or approval-state vocabulary. Governance must confirm the authoritative approval evidence and role model before the contract becomes normative. A deferred reference remains unresolved and must never be reported as verified.

### Remaining authority boundary

The crosswalk resolves representation differences; it does not approve the profile. The profile remains research-only. The upstream schema defect, draft metamodel manifest, dependency activation and governance approval remain independent blockers. The schema's external reference property remains optional, and semantic validation must enforce its conditional use and the deferral rule.

## 4. Rule catalogue

The machine-readable companion `BLUEPRINT-PROFILE-VALIDATION-PLAN.yaml` records the proposed rules. The principal invariants are:

### 4.1 Dependency and structural rules

- Resolve every schema reference only from a pre-fetched, approved, immutable dependency closure.
- Verify the commit SHA and Git blob identity for every dependency artifact.
- Reject unresolved, unpinned or mutable-branch schema references.
- Validate Draft 7 schema syntax before using the overlay.
- Do not interpret structural validity as semantic or governance approval.
- Do not locally patch the generated upstream Blueprint schema to bypass issue #221.

### 4.2 Identity and composition rules

- A candidate admitted as a canonical record must use a canonical Blueprint ID, not a `BLU-CAND-*` or `BLU-LEG-*` research identifier.
- The record type must be `Blueprint`; the record ID must be unique in the canonical entity set.
- At least one selected Architecture Pattern is required.
- Every selected pattern must resolve to a canonical `ArchitecturePattern` record in the pinned `dea-catalog-patterns` snapshot.
- Each selected pattern must have exactly the corresponding Blueprint-to-AP `composes` relationship instance with the Blueprint as source and AP as target.
- Reject duplicate selected AP references and duplicate relationship edges.
- A provisional dependency-map association is not, by itself, a selected composition or canonical relationship.
- Do not require every provisional AP association to be selected.

### 4.3 Typed reference and provenance rules

- Every typed reference must state entity type, entity ID, owning repository, immutable source commit and local verification status.
- Resolve the entity ID in the declared source repository at the declared source pin; do not resolve against the source repository's current default branch.
- Verify that the resolved record's actual type and ID match the reference.
- If a source-owned relationship is relied upon, verify its source, target, predicate, status and provenance at the same source pin.
- Preserve source lifecycle, source approval and local reference verification as independent facts.
- A missing target is an error unless a documented deferral is explicitly allowed by the approved policy; a free-text reason alone does not turn an unresolved reference into a verified one.
- A release tag is acceptable only after it is resolved to and recorded as an immutable commit SHA.

### 4.4 Local traceability rules

- All scenario, view, decision, pattern and evidence identifiers must be unique within their respective namespaces.
- Every local cross-reference must resolve; dangling IDs are errors.
- Every scenario must link to at least one evidence item and must identify its applicable views and decisions (or explicitly record that none apply if the approved contract permits that case).
- Every selected AP must be traceable to its applicability rationale and relevant scenarios/views.
- Evidence must identify what it supports and include source, date, scope, confidence and review status.
- An evidence URI without descriptive provenance is insufficient.
- Evidence supporting a decision, scenario or view must resolve to an evidence item; no orphaned or unreferenced evidence should pass silently.

### 4.5 Governance rules

- Required ownership and reviewer fields must be populated.
- Independent reviewers must be distinguishable from accountable authors/owners; machine validation can detect identical identifiers but cannot establish actual independence.
- Approval must not be inferred from lifecycle, source status, a successful CI run or local reference verification.
- Context-dependent concerns such as security, privacy, classification, controls, observability, continuity, support and cost must be assessed, including an explicit not-applicable rationale where relevant.
- Evidence sufficiency, stakeholder representation and risk acceptance remain human review decisions.

## 5. Fixture strategy

Fixtures must use conspicuously synthetic identifiers and repositories. They must never be placed under `entities/`, included in the canonical catalogue index, or presented as admitted Blueprints.

The proposed fixture set includes:

- **PF-001 valid synthetic candidate:** complete profile shape, one synthetic AP, matching synthetic `composes` edge, pinned references and internally consistent traceability. It proves the validator's intended positive path only; it is not a canonical record.
- **PF-002 missing composition:** no selected AP or no outgoing `composes` edge.
- **PF-003 wrong composition direction:** AP is source and Blueprint is target.
- **PF-004 unresolved AP:** selected AP ID absent from the pinned AP catalogue.
- **PF-005 research ID used as canonical:** a `BLU-CAND-*` or `BLU-LEG-*` value appears in canonical identity.
- **PF-006 mutable source pin:** branch name or tag is supplied without immutable commit resolution.
- **PF-007 source identity/type mismatch:** resolved source record does not match the declared ID or entity type.
- **PF-008 lifecycle/approval conflation:** lifecycle value is used as an approval assertion, or local verification is substituted for source approval.
- **PF-009 dangling local traceability:** a scenario, view, decision, pattern or evidence reference points to a missing local identifier.
- **PF-010 unsupported evidence claim:** evidence has no source/date/scope/confidence/review state or does not identify what it supports.
- **PF-011 unapproved deferral:** unresolved source reference is marked deferred without the required approval evidence.
- **PF-012 duplicate composition:** duplicate AP selection or duplicate canonical relationship edge.
- **PF-013 dependency tampering:** pinned artifact content does not match the expected blob identity.
- **PF-014 schema closure escape:** a schema reference attempts network or mutable-branch resolution outside the approved dependency set.

Each negative fixture must fail for its named reason. Where multiple defects exist, isolate them into separate fixtures so that the test proves a single invariant. The suite should also include boundary cases for empty optional arrays, explicitly not-applicable concerns and multiple AP compositions.

## 6. Failure, warning and deferral semantics

| Classification | Meaning | Validator behaviour |
|---|---|---|
| Error | A violated structural or semantic invariant | Non-zero result; candidate is non-conformant |
| Blocker | Authority, dependency or activation precondition is not met | Stop the affected validation stage; do not report an integrated pass |
| Warning | A condition requiring attention but not violating an approved invariant | Report with rule ID and evidence; never silently suppress |
| Governance decision | A judgement requiring accountable human review | Mark pending; never auto-approve |
| Approved deferral | A specific unresolved reference or requirement has a recorded authorised exception | Report as deferred with approver, rationale, scope and review/expiry condition |

A deferral is not a general bypass. It must be bounded to a named rule/reference, carry an accountable approval record, and be re-evaluated when its review condition is reached. The authority and vocabulary for deferrals still require governance approval.

## 7. Execution model and safe implementation order

1. Reconcile the profile YAML, Markdown and overlay contract, including the five items in section 3.
2. Confirm the upstream schema correction and normative metamodel authority; until then, keep integrated V0/V1 blocked.
3. Define synthetic fixture records and synthetic canonical-source snapshots in isolated test data.
4. Implement structural validation against a controlled local Draft 7 schema closure; use a clearly labelled test stub only if needed to test the overlay mechanics before upstream authority is available.
5. Implement semantic checks against fixture source indexes and relationship instances.
6. Add negative fixtures and assert rule-specific diagnostics.
7. Integrate new checks as a separate workflow, preserving all existing repository gates.
8. Review the results and only then propose profile approval, dependency activation or a canonical pilot admission.

## 8. Explicit non-goals

- No canonical Blueprint record or ID creation.
- No promotion from `planned`.
- No active dependency lock or mutable network schema resolver.
- No local workaround for the upstream schema defect.
- No conversion of the ESI candidate's provisional 48 AP associations into mandatory composition.
- No automated judgement of evidence quality, reviewer independence or risk acceptance.
- No changes to the OpenDEAM allocation pointer or source-owned catalogues.

## 9. Review decisions requested

1. Confirm the five profile-artifact reconciliation items before fixtures are treated as contract tests.
2. Confirm that the proposed semantic invariants correctly enforce the BLU-to-AP composition rule without duplicating source-owned relationship authority.
3. Confirm the distinction between errors, blockers, warnings, governance decisions and approved deferrals.
4. Confirm the synthetic-only fixture policy and the prohibition on canonical admission during this tranche.
