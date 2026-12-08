# Candidate Inventory and Repository Boundary Assessment

> **Status:** Initial research baseline, 2026-12-08. Candidate dispositions are provisional triage, not canonical admissions or approved architecture decisions.

## 1. Purpose and method

This assessment converts the initial family list in [Issue #1](https://github.com/technehub-labs/dea-catalog-blueprints/issues/1) into a traceable inventory. It tests whether each proposal is a reusable target-state composition, whether its scope is distinct, and whether another repository already owns the primary asset.

The machine-readable register is [CANDIDATE-INVENTORY.yaml](./CANDIDATE-INVENTORY.yaml). Its candidate IDs are inventory identifiers only. They are not DEA entity identifiers, canonical Blueprint IDs, or approval tokens.

The current assessment is intentionally a **repository-level triage**. It does not yet claim that every candidate has been researched against every individual source record, pattern, or implementation. Empty `pattern_dependencies` arrays mean that exact Architecture Pattern IDs have not yet been selected and verified.

## 2. Qualification rule

A candidate should proceed as a Blueprint only when it describes a bounded and reusable target-state design, explains the context and trade-offs, and composes one or more independently owned Architecture Patterns where relevant. It must be more than a taxonomy, discipline name, technology category, transformation programme, operating procedure, or diagram.

The repository's model pointer currently pins OpenDEAM v0.4.0 and defines BLU as `dea:entity-blueprint`, class alias `BLU`, allocated to L2 / `L2-reusable-knowledge`. The canonical relationship is BLU → AP, composed-of, one or more patterns. This assessment does not change that allocation or assume sibling model pins are aligned.

## 3. Repository ownership findings

| Repository | Verified responsibility from its current README/index | Consequence for this catalogue |
|---|---|---|
| [dea-catalog-blueprints](https://github.com/technehub-labs/dea-catalog-blueprints) | Owns Blueprint records; currently planned, with no canonical BLU records declared in its pointer. | Owns only admitted, bounded, reusable blueprint compositions. |
| [dea-catalog-patterns](https://github.com/technehub-labs/dea-catalog-patterns) | Owns Architecture Pattern records. Its generated index reports 2,282 canonical records. | Resolve exact AP IDs and reference them; never copy pattern definitions into BLU records. |
| [dea-catalog-reference-architecture](https://github.com/technehub-labs/dea-catalog-reference-architecture) | DERA is described as the synthesising L1 reference architecture and enterprise adoption/delivery model; it also lists blueprints as one of its constituent catalogues. | DERA owns framework synthesis and adoption sequencing, not the general inventory of BLU records. Candidate names containing “enterprise reference architecture” require boundary review. |
| [dea-semantic-architecture](https://github.com/technehub-labs/dea-semantic-architecture) | ESA is the discipline for organising enterprise meaning; its stated scope includes semantic architecture patterns and sector assets. Its charter is still a placeholder and the repository describes itself as proposed. | Enterprise Semantic Architecture is a reference/rehome candidate. A BLU may apply ESA assets, but must not recreate ESA discipline or sector assets. |
| [dea-ontology](https://github.com/technehub-labs/dea-ontology) | Owns formal ontological assertions, distinct from ESA's architecture of meaning. | Reference ontologies; do not duplicate classes, properties or axioms in blueprint records. |
| Domain catalogues | Own canonical business capabilities, processes, information assets and system functions, among other domain entities. | Blueprints identify and reference domain records; they do not redefine capabilities, processes, information assets or functions. |

### Boundary interpretation

- **Architecture Pattern (AP):** a reusable design approach resolving a recurring design problem.
- **Blueprint (BLU):** a coherent composition of design approaches into a contextualised target-state design.
- **Reference Architecture:** an organising and synthesising reference structure or adoption model at a broader scope.
- **Semantic Architecture:** the discipline and architecture of enterprise meaning.
- **Ontology:** formal semantic assertions.
- **Domain catalogue:** canonical instances of a particular business or technical entity type.

These are ownership boundaries, not isolation boundaries. A Blueprint can depend on and reference each of these asset classes without becoming their owner.

## 4. Initial candidate disposition summary

The register contains **55 original candidates** across nine families and **3 legacy candidates** retained for reconciliation.

| Provisional disposition | Meaning |
|---|---|
| `retain` | Continue qualification as a possible BLU; not an admission decision. |
| `merge-review` | Check for overlap and consolidate or express as a variant/view where appropriate. |
| `reference` | The primary discipline or entity belongs to another repository. |
| `reclassify-review` | Determine whether the asset is an AP, domain reference architecture, or another type. |
| `boundary-review` | Resolve ownership and scope before deciding whether a BLU is appropriate. |
| `defer` | Keep in the research backlog until the target state is sufficiently bounded and evidenced. |

The register contains candidate-level rationale. Dispositions should change only through recorded evidence and review, not by silently deleting a candidate.

## 5. Specific boundary decisions requiring care

### Enterprise and operating model

Enterprise Operating Model, Business Operating Model and Digital Enterprise Model are related but not automatically interchangeable. Their business scope, value-creation logic, decision rights, operating capabilities and digital enablement need to be compared before separate BLUs are admitted. Federated and Shared Services models may qualify as distinct topologies if their decision rights and service boundaries are explicit.

### Business architecture

Capability and process architecture must not become duplicate capability or process catalogues. A candidate must explain a reusable architecture of relationships and target-state design, while referring to canonical capability and process records. Value Stream Architecture is potentially distinct because it focuses on end-to-end value flow rather than a capability inventory or process hierarchy.

### Information, data and semantics

Enterprise Semantic Architecture is not a BLU candidate: ESA is the owning discipline. Knowledge Architecture requires a narrower definition to avoid duplicating ESA and the Knowledge Asset catalogue. Enterprise Information Architecture, Enterprise Data Architecture and Master Data Architecture may qualify as distinct target-state designs, but must reference canonical information assets, information models, data entities and other relevant records.

### Application, integration and technology

Enterprise Systems Integration is a strong candidate for detailed qualification. The legacy Integration Hub Reference Model is provisionally consolidated into it as a possible integration-platform topology/deployment view, not a separate reference-model Blueprint. Application Modernisation and Legacy Transformation Architecture are also provisionally consolidated because their pattern dependencies and transition concerns materially overlap. Cloud and Hybrid Cloud require a consolidation test. Platform Architecture, Enterprise Application Architecture and Enterprise Technology Architecture are too broad until their target state and intended reuse context are bounded.

### Security, trust and agentic systems

Zero Trust, Identity and Access, Cyber Resilience and Information Protection may qualify when each has a coherent target-state composition and clear scope. Enterprise Trust Architecture needs a more precise definition. Agentic Operating Model must not duplicate Agentic Operating Procedure (AOP): the former, if admitted, would address enterprise-level accountability, decision rights, workforce and operating responsibilities; AOP owns executable procedures and their orchestration. Agentic Governance Architecture should address governance structures and controls, not restate procedures or policy documents.

### Industry and ecosystem

Sector labels alone do not establish reusable blueprints. Telecom, banking, healthcare and commerce candidates require a defined cross-organisation problem and sector evidence. Telecom also requires coordination with ESA's stated telecom sector work. Digital Ecosystem Architecture may be cross-sector, but still needs a bounded ecosystem topology and explicit trust, identity, integration and governance decisions.

## 6. Legacy reference-model reconciliation

| Legacy candidate | Initial direction | Required decision |
|---|---|---|
| Digital Platform Reference Architecture | Boundary review | Compare against DERA's synthesis role. Retain only if it can be reframed as a bounded Digital Platform Blueprint with explicit target state and pattern composition. |
| Integration Hub Reference Model (`BLU-LEG-057`) | Merge-review into Enterprise Systems Integration (`BLU-CAND-021`) | Retain as a possible integration-platform topology/deployment view; reopen separately only if a distinct platform product architecture, ownership, lifecycle and operational boundary are evidenced. |
| Data Mesh Reference Model | Rename review | Assess as Data Mesh Architecture Blueprint; verify its target state and pattern composition against Enterprise Data Architecture. |

## 7. Focused candidate reconciliation outcomes

The AP record-level review provides additional evidence for two candidate consolidations:

| Candidate being reconciled | Retained candidate | Provisional disposition | Rationale |
|---|---|---|---|
| Legacy Transformation Architecture (`BLU-CAND-046`) | Application Modernisation (`BLU-CAND-022`) | `merge-review` into `BLU-CAND-022` | Same principal APs (Strangler Fig and Anti-Corruption Layer) and overlapping migration, coexistence, cutover, rollback and retirement concerns. No distinct reusable target state established. |
| Integration Hub Reference Model (`BLU-LEG-057`) | Enterprise Systems Integration (`BLU-CAND-021`) | `merge-review` into `BLU-CAND-021` | API Gateway, Saga and Transaction Outbox are integration mechanisms, not evidence of a separate integration-hub reference architecture. Treat the hub as a possible platform topology/deployment view unless a distinct platform product architecture is evidenced. |

Candidate identifiers remain in the inventory for traceability; the candidate count remains 58. These are not canonical admission decisions. Reopen either candidate only when evidence establishes a materially distinct reusable target state and ownership boundary.

## 8. Evidence and dependency controls

The next qualification pass must add, for each retained candidate:

1. A precise problem statement, intended adopters, applicability and exclusions.
2. A target-state boundary and at least one meaningful architecture view.
3. Exact canonical AP IDs from `dea-catalog-patterns`, with a stated role in the composition. A pattern name without a resolved ID is not a verified dependency.
4. Canonical domain-entity references where applicable; do not copy entity definitions or invent IDs.
5. Source evidence, provenance, date and the reason the design is reusable.
6. A duplicate/overlap check against other candidate BLUs and authoritative repositories.
7. Explicit owner and reviewer responsibilities, including unresolved ownership.

No candidate should be promoted to a canonical BLU solely because the corresponding APs exist. Pattern availability is necessary input, not proof that a coherent blueprint exists.

## 9. Recommended next sequence

1. Define the bounded Enterprise Systems Integration pilot scope and intended adopter contexts.
2. Inspect relevant domain catalogues and semantic authorities for exact contract, information, identity and governance references.
3. Resolve duplicate/overlapping AP records through the Architecture Patterns catalogue's own governance process.
4. Define the BLU record schema/template and lifecycle gates before authoring canonical records.
5. Admit a pilot only after its target state, exact AP composition, contextual views, decisions, evidence and ownership are reviewed.

## 10. Source snapshots and limitations

- Blueprint identity and allocation: [metamodel-pointer.yaml](../../metamodel-pointer.yaml), pinned to OpenDEAM v0.4.0.
- Candidate source: [Issue #1](https://github.com/technehub-labs/dea-catalog-blueprints/issues/1).
- Pattern ownership and index: [dea-catalog-patterns README](https://github.com/technehub-labs/dea-catalog-patterns) and its generated `CATALOG.yaml` (2,282 canonical entries at assessment time).
- DERA boundary: [dea-catalog-reference-architecture README](https://github.com/technehub-labs/dea-catalog-reference-architecture) and `DERA/v1-alpha/model.md`.
- ESA boundary: [dea-semantic-architecture README](https://github.com/technehub-labs/dea-semantic-architecture) and its placeholder `CHARTER.md`.
- Domain ownership examples: [business capability catalogue](https://github.com/technehub-labs/dea-catalog-business-capabilities), [business process catalogue](https://github.com/technehub-labs/dea-catalog-business-processes), [information asset catalogue](https://github.com/technehub-labs/dea-catalog-information-assets), and [system function catalogue](https://github.com/technehub-labs/dea-catalog-system-functions).

This report is a first-pass boundary assessment, not a complete record-level dependency audit. It deliberately leaves pattern dependency arrays empty until exact IDs have been resolved and reviewed.
