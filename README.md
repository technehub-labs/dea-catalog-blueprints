# dea-catalog-blueprints

> **The canonical catalogue of reusable enterprise architecture blueprints in the OpenDEAM ecosystem.**
>
> A blueprint is a composed, reusable target-state architectural design assembled from one or more Architecture Patterns. It gives business and technology teams a coherent starting point for shaping a solution or enterprise change in a defined context.

[![Entity: Blueprint](https://img.shields.io/badge/Entity-BLU-2563eb?style=flat-square)](https://github.com/technehub-labs/dea-metamodel)
[![Layer: L2](https://img.shields.io/badge/Layer-L2%20Reusable%20Knowledge-64748b?style=flat-square)](https://github.com/technehub-labs/dea-architecture-framework)
[![Status: Planned](https://img.shields.io/badge/Status-Planned-yellow?style=flat-square)](./metamodel-pointer.yaml)
[![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-blue?style=flat-square)](LICENSE)

---

## 1. What this repository is for

Enterprises repeatedly face related architectural decisions: how to organise an integration landscape, establish an enterprise data platform, modernise an application estate, introduce AI-enabled operations, or evolve a digital operating model.

A **blueprint** captures a coherent target-state design that can be reused as a starting point across engagements. It brings together relevant architecture patterns, explains how they fit together, states the context and constraints in which the composition is useful, and gives adopters a basis for tailoring and implementation.

This repository is the canonical home for those **reusable blueprint records**. It is not a general document library, a collection of unconnected diagrams, or a duplicate home for every architecture discipline and reference asset in OpenDEAM.

**In one sentence:** Architecture Patterns describe reusable design approaches; Blueprints compose those approaches into a coherent target-state design that can be evaluated, tailored, and realised.

## 2. Who should use this catalogue?

| Reader | What a blueprint helps them do | What to look for |
|---|---|---|
| **Business executive / sponsor** | Understand business intent, outcomes, scope, trade-offs, investment implications, and organisational change. | Business problem, intended outcomes, value rationale, scope, dependencies, risks, and success measures. |
| **Operations leader / service owner** | Understand implications for service delivery, operating responsibilities, workflows, controls, resilience, and support. | Operating model, service boundaries, roles, process impacts, operational controls, service levels, observability, continuity, and transition. |
| **Enterprise / solution / technical architect** | Assess architectural structure, design decisions, component relationships, constraints, integration choices, and implementation options. | Pattern composition, logical views, interfaces, information flows, technology constraints, security, quality attributes, and realisation guidance. |
| **Delivery team / practitioner** | Use a governed starting point without treating it as a prescriptive implementation recipe. | Applicability criteria, tailoring points, dependencies, decisions to make, acceptance evidence, and implementation assets. |

A blueprint should connect these viewpoints. Its business intent must be traceable through operational consequences to architectural structure and implementation choices.

## 3. What qualifies as a blueprint?

A candidate belongs here when it:

- describes a **coherent target state** or reusable architectural arrangement;
- addresses a recognisable business, operating, information, application, technology, security, or transformation concern;
- combines one or more reusable Architecture Patterns, where pattern composition is relevant;
- explains context, scope, assumptions, constraints, and quality attributes;
- makes significant choices, dependencies, trade-offs, and tailoring points visible;
- can be reused across organisations, programmes, domains, or solutions with contextual adaptation; and
- has enough evidence and design substance to be reviewed and maintained as a catalogue asset.

A blueprint may include views, models, decision records, operating considerations, and implementation guidance. A diagram alone is not a blueprint: design intent, boundaries, relationships, rationale, and conditions of use must also be documented.

## 4. Distinguishing this repository from related repositories

| Asset / repository | Primary question answered | Ownership boundary |
|---|---|---|
| **Architecture Patterns** — [dea-catalog-patterns](https://github.com/technehub-labs/dea-catalog-patterns) | What recurring design problem is addressed, and what reusable solution structure or approach resolves it? | Owns individual reusable pattern records such as API Gateway, Event Sourcing, and CQRS. Patterns are composition inputs to blueprints. |
| **Architecture Blueprints** — this repository | How can design approaches be composed into a coherent reusable target-state design for a defined purpose and context? | Owns reusable blueprint records and their composition of patterns. |
| **Reference Architecture** — [dea-catalog-reference-architecture](https://github.com/technehub-labs/dea-catalog-reference-architecture) | What broader reference structure, viewpoints, principles, and guidance organise an architectural domain, sector, platform, or framework? | The current DERA repository positions itself as the framework-level synthesising reference architecture and adoption/delivery model. It explains how framework assets fit together and how they are applied; it is not the general inventory of BLU records. |
| **Semantic Architecture** — [dea-semantic-architecture](https://github.com/technehub-labs/dea-semantic-architecture) | How should an enterprise organise, govern, and use meaning across vocabularies, taxonomies, semantic layers, concept graphs, and knowledge structures? | Owns the Enterprise Semantic Architecture discipline and its semantic architecture assets. It is not a general-purpose blueprint catalogue. |
| **Ontology** — [dea-ontology](https://github.com/technehub-labs/dea-ontology) | What concepts, classes, properties, and formal semantic assertions are represented? | Owns formal ontological assertions. Semantic Architecture patterns may reference and guide ontology assets. |
| **Domain catalogues** — e.g. [business capabilities](https://github.com/technehub-labs/dea-catalog-business-capabilities), [information assets](https://github.com/technehub-labs/dea-catalog-information-assets), [system functions](https://github.com/technehub-labs/dea-catalog-system-functions) | What canonical business or technical entities are recognised in a particular domain? | Own their respective entity records. A blueprint references these assets; it should not redefine them. |
| **Metamodel and framework model** — [dea-metamodel](https://github.com/technehub-labs/dea-metamodel) and [dea-architecture-framework](https://github.com/technehub-labs/dea-architecture-framework) | What entity types, attributes, relationships, and allocation rules govern the architecture repository ecosystem? | Govern the structural model and repository allocations. |

These distinctions concern **ownership and purpose**, not whether assets are related. A blueprint can reference a reference architecture, semantic architecture, domain catalogue entries, ontologies, and patterns. References do not transfer ownership of those assets to this repository.

## 5. Position in the OpenDEAM repository ecosystem

The following is a conceptual responsibility map, not a complete dependency graph or a claim that every repository has the same lifecycle status or model version.

~~~mermaid
flowchart TB
    ROOT["OpenDEAM framework and metamodel<br/>Entity types · relationships · allocation rules"]
    subgraph KNOW["Reusable architectural knowledge"]
      AP["Architecture Patterns<br/>Individual reusable design approaches"]
      BLU["Architecture Blueprints<br/>Composed target-state designs"]
    end
    subgraph DISC["Architecture disciplines and formal foundations"]
      RA["Reference Architecture<br/>Framework-wide synthesis and adoption guidance"]
      ESA["Semantic Architecture<br/>Architecture of enterprise meaning"]
      EO["Ontology<br/>Formal semantic assertions"]
    end
    subgraph DOM["Enterprise domain catalogues"]
      BC["Business Capabilities"]
      IA["Information Assets"]
      SF["System Functions"]
      BP["Business Processes and other domain assets"]
    end
    ROOT --> KNOW
    ROOT --> DISC
    ROOT --> DOM
    AP -->|"composed into"| BLU
    BLU -. "references and applies" .-> DOM
    BLU -. "may align with" .-> RA
    BLU -. "may use semantic designs from" .-> ESA
    ESA -->|"guides / references"| EO
    RA -. "organises adoption of" .-> KNOW
    RA -. "organises adoption of" .-> DOM
~~~

### The key boundary

- **Patterns are design building blocks.**
- **Blueprints are reusable compositions of design building blocks.**
- **Reference Architecture provides a wider framework-level view** of how architectural assets fit together and how the framework can be adopted.
- **Semantic Architecture defines the architecture of meaning** as a specialist discipline; Ontology formalises selected meaning structures.
- **Domain catalogues provide canonical business and technical entities** that blueprints can reference.

A blueprint may be used within a DERA-led adoption or delivery engagement, but it is not a replacement for DERA. A blueprint may incorporate a semantic architecture pattern or reference an ontology, but it does not replace ESA or EO.

## 6. Metamodel identity and composition

This repository is allocated to the **Blueprint** entity:

| Property | Allocation |
|---|---|
| Entity | Blueprint |
| Class alias | BLU |
| Entity identifier | dea:entity-blueprint |
| Layer | L2 |
| Building block | L2-reusable-knowledge |
| Canonical relationship | BLU → AP — composed of |
| Cardinality | One or more Architecture Patterns (1:1..N) |

A blueprint is composed of one or more Architecture Patterns. A pattern remains an independently owned catalogue record and can be reused by multiple blueprints.

~~~mermaid
flowchart TD
    B["Blueprint: Enterprise Integration Architecture"]
    B -->|"composed of"| P1["AP: API Gateway"]
    B -->|"composed of"| P2["AP: Event-Driven Architecture"]
    B -->|"composed of"| P3["AP: Service Mesh"]
    B -->|"composed of"| P4["AP: CQRS"]
    B -. "may reference" .-> D["Domain assets<br/>Capabilities · Processes · Information · Functions"]
    B -. "may align with" .-> R["Reference Architecture / standards / guardrails"]
~~~

This example is illustrative only. It does not assert that these records currently exist in either catalogue. The current model allocation and lifecycle state are recorded in [metamodel-pointer.yaml](./metamodel-pointer.yaml) and validated against the pinned root model by CI.

## 7. Initial candidate blueprint families

The following families form the **initial candidate inventory** for catalogue development. They are a starting taxonomy for investigation, not a claim that these blueprints have already been authored, approved, or populated.

| Candidate family | Typical blueprint candidates |
|---|---|
| **Enterprise and Operating Model** | Enterprise Operating Model; Digital Enterprise Model; Business Operating Model; Federated Enterprise Model; Shared Services Model; Multi-Entity Enterprise Model |
| **Business Architecture** | Business Capability Architecture; Business Process Architecture; Value Stream Architecture; Business Function Architecture; Organisational Architecture; Customer Experience Architecture |
| **Information and Data** | Enterprise Information Architecture; Enterprise Data Architecture; Data Governance Architecture; Master Data Architecture; Knowledge Architecture; Enterprise Semantic Architecture |
| **Application and Systems** | Enterprise Application Architecture; Business Systems Architecture; Enterprise Systems Integration; Application Modernisation; Composable Application Architecture; Platform Architecture |
| **Technology and Infrastructure** | Enterprise Technology Architecture; Cloud Architecture; Hybrid Cloud Architecture; Infrastructure Architecture; Network Architecture; Edge Computing Architecture |
| **Security, Risk and Trust** | Enterprise Security Architecture; Zero Trust Architecture; Identity and Access Architecture; Cyber Resilience Architecture; Information Protection Architecture; Enterprise Trust Architecture |
| **AI and Agentic** | AI-Native Enterprise Architecture; Enterprise AI Architecture; Agentic Operating Model; Multi-Agent Systems Architecture; Human-Agent Collaboration Architecture; Agentic Governance Architecture; AI-Augmented Operations Architecture |
| **Transformation and Modernisation** | Digital Transformation Architecture; Enterprise Modernisation Architecture; Legacy Transformation Architecture; Enterprise Integration Transformation; Cloud Transformation Architecture; Technology Evolution Architecture |
| **Industry and Ecosystem** | Telecommunications Enterprise Architecture; Digital Banking Architecture; Healthcare Enterprise Architecture; Digital Commerce Architecture; Smart Infrastructure Architecture; Digital Ecosystem Architecture |

### How to interpret the families

- A family is a classification and discovery aid, not a new metamodel entity or separate repository.
- Candidate names must be tested for reuse value, distinct scope, evidence, and overlap before becoming catalogue records.
- Industry-specific candidates should be grounded in sector needs and should reuse general patterns and blueprints where appropriate.
- A candidate that is a single recurring design solution belongs in the Architecture Patterns catalogue.
- A candidate that defines a discipline, framework-wide adoption method, or canonical domain inventory may belong in another repository.
- Similar names do not imply duplicate assets: assess ownership and intended use before allocation.

The inventory and its progression into validated records are tracked in [the blueprint family inventory and catalogue population work item](https://github.com/technehub-labs/dea-catalog-blueprints/issues/1).

## 8. How a blueprint is used

A blueprint is a reusable starting point, not a mandatory solution prescription.

~~~mermaid
flowchart TD
    A["Identify business or operational need"] --> B["Select a relevant blueprint family"]
    B --> C["Assess context, scope and applicability"]
    C --> D["Review composed patterns and referenced domain assets"]
    D --> E["Tailor target state and record architecture decisions"]
    E --> F["Validate business, operational and technical concerns"]
    F --> G["Plan transition, implementation and governance"]
    G --> H["Capture outcomes, evidence and reusable learning"]
~~~

1. **Start with the outcome.** State the business or service problem and intended result.
2. **Select a candidate blueprint.** Use the family taxonomy to find a relevant architectural composition.
3. **Test applicability.** Compare context, assumptions, constraints, scale, risk, and quality attributes with the adopting organisation.
4. **Inspect the composition.** Follow links to underlying Architecture Patterns and relevant domain catalogue records.
5. **Tailor transparently.** Record what is retained, changed, omitted, or added, and why.
6. **Assess the whole design.** Consider business outcomes, operating model, service management, information, integration, security, resilience, and technical realisation.
7. **Plan and govern delivery.** Use the tailored blueprint to inform architecture decisions, transition planning, procurement, implementation, and assurance.
8. **Feed learning back.** Use delivery evidence and operational outcomes to improve the reusable blueprint.

## 9. Recommended blueprint record content

Each approved blueprint should be understandable to business, operational, and technical readers.

| Dimension | Expected content |
|---|---|
| **Identity and ownership** | Stable identifier, title, version, lifecycle status, owner, contributors, and provenance. |
| **Intent and value** | Problem addressed, business drivers, intended outcomes, value rationale, and success measures. |
| **Scope and context** | Applicable enterprise/domain, organisational scale, operating context, assumptions, exclusions, and applicability conditions. |
| **Target-state design** | Design narrative, logical structure, major components, boundaries, responsibilities, and architectural views. |
| **Pattern composition** | Links to canonical AP records, each pattern's role in the composition, and required or optional relationships. |
| **Business and operating model** | Impact on capabilities, value streams, processes, roles, services, controls, and operational responsibilities. |
| **Information and semantics** | Information entities, data responsibilities, information flows, semantic dependencies, and relevant ontology or semantic architecture references. |
| **Technology and integration** | Technology concerns, interfaces, integration styles, deployment considerations, and platform dependencies. |
| **Quality attributes and risk** | Security, privacy, resilience, performance, scalability, interoperability, maintainability, safety, and risk considerations as applicable. |
| **Decisions and trade-offs** | Significant decisions, alternatives considered, rationale, constraints, and known compromises. |
| **Realisation and transition** | Implementation options, migration or transition stages, dependencies, procurement considerations, and operational readiness. |
| **Governance and evidence** | Guardrails, assurance criteria, evidence references, review date, known implementations, lessons, and change history. |

Not every field applies equally to every blueprint. The record standard should distinguish mandatory identity and governance metadata from context-dependent design detail.

## 10. Catalogue lifecycle and quality

The repository is currently allocated as **planned**. The README and metamodel pointer establish intended ownership and allocation; they do not imply that the catalogue is already populated.

Before a candidate becomes an approved record, it should pass through:

1. **Candidate identification** — establish need, family, intended reuse, and likely owner.
2. **Boundary and overlap review** — confirm the asset is a blueprint rather than a pattern, reference architecture, discipline definition, or domain catalogue entry.
3. **Evidence and design development** — document rationale, composition, views, constraints, and applicability.
4. **Cross-repository reference validation** — use canonical identifiers and links to patterns and other owned assets.
5. **Business, operational, and technical review** — ensure usefulness across stakeholder viewpoints.
6. **Schema, documentation, and governance validation** — meet repository quality gates and lifecycle requirements.
7. **Publication and maintenance** — version the record, track dependencies, and review it as patterns and enterprise context evolve.

The current allocation contract pins this repository's metamodel pointer to OpenDEAM v0.4.0. Changes to the root model or allocation must follow the appropriate governed change process; do not silently update the pointer to follow another repository's version.

## 11. Repository boundaries and contribution rules

This repository owns **Blueprint records and their catalogue-level organisation**. It does not own:

- individual Architecture Pattern definitions, which belong in [dea-catalog-patterns](https://github.com/technehub-labs/dea-catalog-patterns);
- the framework-wide synthesising reference architecture and adoption/delivery model, which belong in [dea-catalog-reference-architecture](https://github.com/technehub-labs/dea-catalog-reference-architecture);
- Enterprise Semantic Architecture discipline assets, which belong in [dea-semantic-architecture](https://github.com/technehub-labs/dea-semantic-architecture);
- formal ontological assertions, which belong in [dea-ontology](https://github.com/technehub-labs/dea-ontology);
- canonical business, information, process, or system-function entity records, which belong in their respective domain catalogues; or
- metamodel and root framework definitions, which belong in their governing repositories.

A blueprint may reference any of these assets when the relationship is meaningful. Prefer stable identifiers and canonical repository links over copying content. If a proposed contribution changes an ownership boundary or metamodel relationship, raise a change request before adding records.

## 12. Repository contract

- **Entity:** Blueprint (BLU)
- **Entity ID:** dea:entity-blueprint
- **Allocation:** L2 · L2-reusable-knowledge
- **Canonical composition:** BLU → AP — composed of, cardinality 1:1..N
- **Current lifecycle status:** planned
- **Allocation pointer:** [metamodel-pointer.yaml](./metamodel-pointer.yaml)
- **Root model validation:** CI validates the pointer against its pinned OpenDEAM root model.

## 13. Candidate inventory and boundary assessment

The initial candidate taxonomy is maintained as a research register, not as a list of approved Blueprint records.

- [Machine-readable candidate inventory](./research/CANDIDATE-INVENTORY.yaml) — stable research IDs, family, provisional disposition, rationale, and evidence status for the 55 initial candidates plus three legacy candidates.
- [Candidate boundary assessment](./research/BOUNDARY-ASSESSMENT.md) — repository ownership findings, overlap decisions, legacy reconciliation, and the next qualification sequence.

Candidate dispositions are provisional. A `retain` decision means only that a candidate should proceed to evidence and dependency qualification; it does not create a canonical BLU record. Exact Architecture Pattern dependencies must be resolved to canonical AP identifiers before any candidate is admitted.

## 14. Architecture Pattern dependency assessment

The initial pattern dependency review is maintained separately from the candidate register:

- [Pattern dependency map](./research/PATTERN-DEPENDENCY-MAP.yaml) — exact canonical AP identifiers, candidate associations, coverage status and false-positive exclusions.
- [Pattern dependency assessment](./research/PATTERN-DEPENDENCY-ASSESSMENT.md) — catalogue coverage findings, candidate implications and next qualification steps.

These are provisional research associations, not approved BLU compositions. The map distinguishes direct-supporting from conditional-supporting patterns and records cases where the current AP catalogue does not provide sufficient coverage. A pattern's existence does not by itself qualify a Blueprint.

## License

Apache 2.0 — see [LICENSE](./LICENSE) and [NOTICE](./NOTICE).
