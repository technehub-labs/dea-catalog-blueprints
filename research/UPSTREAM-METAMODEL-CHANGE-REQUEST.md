# Upstream OpenDEA Metamodel Change Request

> **Status:** Submitted upstream issue; awaiting maintainer triage and correction.
> **Downstream catalogue:** `technehub-labs/dea-catalog-blueprints`
> **Upstream authority:** `technehub-labs/dea-metamodel`
> **Issue:** [dea-metamodel#221](https://github.com/technehub-labs/dea-metamodel/issues/221)

## 1. Purpose

Record the upstream schema defect that blocks reliable validation of Blueprint record versions. This catalogue records the defect and its downstream impact; it does not patch generated upstream schema artifacts.

## 2. Evidence

The Blueprint schema was inspected at immutable commit `8da4ebf96f9855a1a1571952f225aaba36951183`:

- Artifact: `schemas/entities/blueprint.json`
- Declared schema dialect: JSON Schema Draft 7
- Declared metamodel version: `1.0.0`
- Git blob SHA: `30952d393a01afc91ef327f4c34433d6c603c31c`

The `version.pattern` value is over-escaped in the generated JSON document. After JSON parsing, its regular-expression semantics do not accept a conventional three-component numeric version such as `1.2.3`.

## 3. Requested upstream work

The upstream issue asks the metamodel maintainers to:

1. Trace the defect to the normative source or schema-generation template.
2. Correct the source rather than hand-editing only the generated JSON.
3. Regenerate the Blueprint schema using the normal build process.
4. Add positive and negative validation fixtures.
5. Publish or identify an immutable corrected snapshot suitable for downstream pinning.

The exact versioning contract remains an upstream decision. The catalogue should not silently impose full SemVer 2.0.0 semantics if the metamodel intends only a three-component numeric version.

## 4. Downstream acceptance conditions

This catalogue will treat the defect as resolved only when all of the following are available:

- corrected normative source and generated schema;
- passing positive and negative fixtures under a Draft 7 validator;
- an immutable source commit and artifact identity;
- an upstream release/version decision or explicit maintainer statement that the snapshot is suitable for normative consumption.

Until then, canonical Blueprint record validation remains blocked. Research fixtures may be used to design validators, but must not be represented as proof of upstream schema conformance.

## 5. Related metamodel status finding

The inspected `metamodel/manifest.yaml` at the same source snapshot declares:

- metamodel version: `1.0.0`;
- status: `draft`;
- normative source: `metamodel/dea-metamodel.yaml`.

The dependency proposal therefore records this snapshot as a **candidate inspected snapshot**, not an approved released normative dependency. A release or explicit authority decision is required before the catalogue promotes the pointer to an active dependency lock.

## 6. Scope boundary

This change request concerns the upstream Blueprint schema and its generation/conformance process. It does not request changes to:

- OpenDEAM allocation v0.4.0;
- the Blueprint catalogue's local profile;
- the Blueprint candidate inventory;
- canonical Blueprint records; or
- the catalogue lifecycle state.

The catalogue remains allocated as `planned`, with zero canonical Blueprint records.
