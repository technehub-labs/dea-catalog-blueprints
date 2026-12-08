# Synthetic Blueprint Profile Fixture Implementation

> **Status:** Research implementation; non-normative  
> **Profile:** `dea:blueprint-catalogue-profile` v0.1.0  
> **Activation:** Blocked. No canonical Blueprint authoring is enabled.

## 1. Purpose and boundary

This tranche converts the PF-001–PF-014 fixture plan into an executable, isolated test suite. It exercises selected V2 identity/composition and V3 reference/traceability rules using synthetic Blueprint-like data and synthetic source snapshots.

The fixture suite is test data, not a catalogue. It is stored under `tests/fixtures/blueprint-profile/`, outside `entities/` and the canonical catalogue index. Its identifiers use the `test:` namespace. No canonical BLU identifier is allocated.

The implementation deliberately does **not**:
- validate the upstream Blueprint JSON Schema;
- resolve the overlay's upstream `$ref`;
- fetch repositories, commits, tags, schemas or source records over the network;
- assert that the upstream metamodel is normative;
- establish approval authority for deferred references;
- replace the repository's existing authorship, allocation or entity-system gates;
- promote the repository lifecycle or admit a canonical Blueprint.

## 2. Delivered components

| Component | Responsibility |
|---|---|
| `tests/fixtures/blueprint-profile/fixture-suite.json` | One positive fixture, eleven semantic negative fixtures and two dependency blockers, with a shared synthetic baseline and isolated overrides |
| `scripts/check_blueprint_profile_fixtures.py` | Standard-library-only fixture materialisation, rule evaluation and rule-specific result reporting |
| `tests/test_blueprint_profile_fixtures.py` | Unit assertions for fixture inventory, expected outcomes, diagnostic IDs, baseline immutability and blocker semantics |
| `.github/workflows/validate-blueprint-profile-fixtures.yml` | Separate PR/push gate for the research fixture runner and tests |
| `research/BLUEPRINT-PROFILE-VALIDATION-PLAN.yaml` | PF-011 expected diagnostic corrected from REF-001 to REF-005 |

## 3. Fixture coverage

| Fixture | Expected | Rule(s) | Test intent |
|---|---|---|---|
| PF-001 | Pass | — | Complete synthetic candidate, resolved AP and correctly directed `composes` edge |
| PF-002 | Fail | CMP-001, CMP-003 | Missing selected AP and composition edge |
| PF-003 | Fail | CMP-003 | Reversed composition direction |
| PF-004 | Fail | CMP-002 | AP absent from the synthetic pinned source snapshot |
| PF-005 | Fail | ID-001 | Research candidate ID used as record identity |
| PF-006 | Fail | REF-001 | Mutable branch used as a source pin |
| PF-007 | Fail | REF-002 | Source record type differs from typed reference |
| PF-008 | Fail | REF-003 | Lifecycle, source approval and local verification are conflated |
| PF-009 | Fail | TRC-001, TRC-002 | Dangling scenario evidence, view and decision references |
| PF-010 | Fail | TRC-003 | Evidence provenance or supported-claim data is incomplete |
| PF-011 | Fail | REF-005 | Deferred reference lacks its structured deferral record |
| PF-012 | Fail | CMP-004 | Duplicate AP selection and duplicate composition edge |
| PF-013 | Block | DEP-001 | Pinned artifact fails expected blob-identity verification |
| PF-014 | Block | DEP-002 | Schema reference escapes the approved local dependency closure |

PF-011 now maps to REF-005, which is the rule explicitly governing structured deferral. This corrects the earlier fixture-plan mismatch that associated the case with REF-001.

## 4. Execution

Run locally with Python 3.12 or later; no third-party package is required:

```bash
python3 scripts/check_blueprint_profile_fixtures.py
python3 -m unittest discover -s tests -p "test_blueprint_profile_fixtures.py" -v
```

The runner reports each fixture's expected and actual status and exact rule IDs. A mismatch returns a non-zero exit code. Dependency-integrity failures are reported as blockers and stop the affected fixture evaluation rather than being misreported as candidate-level semantic errors.

## 5. Interpretation

A PF-001 pass means only that the synthetic semantic harness accepts its positive test data. It does not mean that a real Blueprint record conforms to the upstream schema, that the profile has been approved, or that the ESI candidate is ready for canonical admission.

Likewise, PF-013 and PF-014 exercise blocker classification through local fixture flags. They do not perform real Git blob verification or schema-reference resolution. Those operations remain part of the blocked V0/V1 dependency-integrity implementation and require an approved immutable dependency closure.

The fixture runner is intentionally a narrow executable specification. Its rule coverage should be reviewed against the validation plan before any production validator is designed. Governance judgements such as evidence sufficiency, reviewer independence, approval authority and risk acceptance remain human decisions.

## 6. Next implementation boundary

The next tranche should close the gap between this isolated semantic harness and an integrated validator design:
1. review fixture diagnostics and edge cases against the profile contract and source-owned relationship model;
2. define a versioned synthetic source-snapshot format and explicit relationship-instance shape;
3. specify the local Draft 7 resolver interface and dependency-integrity checks without enabling network resolution;
4. extend semantic coverage for typed relationship provenance, local identifier namespaces, conditional external references and bounded deferrals;
5. only after upstream issue #221 and metamodel authority are resolved, design integrated V0/V1 validation against the approved schema closure.

No step in this sequence authorises canonical Blueprint records or profile activation.
