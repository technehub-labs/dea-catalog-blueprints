# Enterprise Systems Integration — Pilot Scope and Architecture View Model

> **Status:** Research proposal for review; not a canonical Blueprint, approved reference architecture, implementation specification, or technology selection.
>
> **Candidate:** `BLU-CAND-021` — Enterprise Systems Integration  
> **Legacy candidate reconciled into this scope:** `BLU-LEG-057` — Integration Hub Reference Model  
> **Research baseline:** 2026-12-08  
> **Canonical catalogue status:** `planned`; zero canonical Blueprint records.

## 1. Purpose

This document defines a bounded pilot for qualifying Enterprise Systems Integration as a reusable Blueprint. It translates the candidate inventory and the completed review of all 85 canonical Architecture Pattern (AP) records into a practical target-state scope, adoption contexts, architecture views, and evidence requirements.

The pilot is intended to test whether a coherent enterprise integration design can be expressed as a reusable, context-sensitive composition of independently owned APs, with explicit references to authoritative domain assets. It is not an attempt to prescribe one integration platform or to turn every integration concern into a mandatory component.

The machine-readable companion is [ENTERPRISE-SYSTEMS-INTEGRATION-PILOT-SCOPE.yaml](./ENTERPRISE-SYSTEMS-INTEGRATION-PILOT-SCOPE.yaml). The provisional AP associations remain in [PATTERN-DEPENDENCY-MAP.yaml](./PATTERN-DEPENDENCY-MAP.yaml); that map is discovery evidence, not an approved composition.

## 2. Pilot proposition

**Working proposition:** An Enterprise Systems Integration Blueprint describes how independently governed enterprise systems exchange commands, queries, events, files and other information across defined trust and operational boundaries, using context-selected interaction styles and shared integration controls.

The Blueprint should help an adopting enterprise answer:

- Which systems and business services need to interact, and for what outcome?
- Which interaction style is appropriate for each flow, and why?
- Where should mediation, transformation, routing, orchestration or choreography occur?
- How are contracts, schemas, identity, trust, privacy and data handling governed end to end?
- How are delivery, failure, replay, reconciliation, observability and service ownership handled?
- Which integration capabilities should be shared platform services, and which should remain within domain or product boundaries?
- How can the target state be introduced incrementally without creating an inflexible enterprise-wide hub?

The proposition is deliberately broader than an integration hub or middleware deployment, but narrower than a complete enterprise application, data, security or technology architecture.

## 3. Qualification boundary

### 3.1 Included

The pilot covers reusable architecture for:

1. **System-to-system interaction:** internal, partner, supplier, customer, SaaS and legacy system boundaries.
2. **Synchronous interaction:** API-based request/response, query, command and mediated service invocation.
3. **Asynchronous interaction:** messaging, event publication/subscription, queue-based processing and asynchronous request/reply.
4. **Data movement as an integration concern:** controlled file/bulk exchange and large-object transfer where these are part of system interaction; not the design of an enterprise data platform.
5. **Mediation and flow composition:** routing, protocol or format mediation, transformation, enrichment, filtering, aggregation, splitting and controlled orchestration/choreography.
6. **Cross-cutting integration controls:** contract lifecycle, schema compatibility, identity propagation, authorisation, trust boundaries, privacy, delivery semantics, resilience, observability, audit and operational management.
7. **Integration platform topology:** logical and deployment views for centralised, federated, domain-aligned or hybrid integration capabilities, including the option to avoid a shared hub where it is not justified.
8. **Transition and governance:** migration from point-to-point or legacy integration, platform/product ownership, standards, exception handling and lifecycle governance.

### 3.2 Excluded

The pilot does not own or define:

- the enterprise application portfolio or complete application architecture;
- business capability, process, information asset, system function, service or organisational entity definitions;
- an enterprise data architecture, lakehouse, warehouse, analytics or master-data solution;
- the enterprise identity and access management architecture, security architecture or cryptographic standards;
- a formal enterprise ontology, semantic architecture discipline or canonical enterprise-wide data model;
- a vendor product, integration-platform product selection, product-specific configuration or procurement specification;
- detailed implementation code, API specifications, message schemas or interface contracts for a particular programme;
- a complete enterprise operating model or DERA-level adoption and delivery method.

These are external authorities, referenced assets or separate architecture decisions. The Blueprint may specify the integration-facing requirements and relationships without taking ownership of those domains.

### 3.3 Boundary test

A design element belongs in this Blueprint when it materially changes the architecture of interaction between independently governed systems. If it defines a canonical domain entity, enterprise-wide policy, platform product, data architecture or security discipline in its own right, it must remain with its owning authority and be referenced.

## 4. Intended adopters and applicability

Primary adopters include enterprise, domain, solution and integration architects; integration/platform product owners; application and service owners; security and information governance stakeholders; operations and service management teams; and delivery/procurement teams assessing integration options.

The pilot is most applicable where an organisation has several independently managed systems, mixed technologies or suppliers, evolving interfaces, multiple integration styles, material reliability/security obligations, or a need to modernise fragmented point-to-point connections.

It may be tailored for:

- **Brownfield consolidation:** rationalising point-to-point interfaces while preserving required legacy coexistence.
- **API-led integration:** exposing governed capabilities through managed synchronous interfaces.
- **Event-driven integration:** distributing business or technical events to decoupled consumers.
- **Partner and ecosystem integration:** crossing organisational trust, identity, contractual and network boundaries.
- **Hybrid/cloud integration:** connecting on-premises, cloud, SaaS and edge systems across deployment zones.
- **Domain-aligned integration:** enabling domain autonomy while retaining enterprise-wide interoperability and control.
- **Modernisation transition:** incrementally replacing integration infrastructure without assuming a single cutover.

Applicability is not established merely by the presence of middleware or an API gateway. A bounded problem, interacting system context, material design choices and accountable owners must be identified.

## 5. Reference interaction scenarios

These are scenario classes for validating the Blueprint, not claims about a specific enterprise implementation.

| Scenario | Interaction and design question | Evidence to collect |
|---|---|---|
| S1 — Synchronous service interaction | A consuming application invokes a capability owned by another system. Determine API contract, mediation, authentication, timeout, rate control and failure behaviour. | Context diagram, interface/contract inventory, latency and availability objectives, identity flow, error policy. |
| S2 — Asynchronous business event | A source publishes a business event for multiple independently deployed consumers. Determine event ownership, subscription, schema evolution, delivery, ordering, replay and consumer isolation. | Event catalogue sample, producer/consumer responsibilities, schema/version policy, delivery and replay objectives. |
| S3 — Long-running cross-system process | A business transaction spans multiple systems and cannot be one atomic transaction. Determine orchestration or choreography, state visibility, timeout and compensation. | Process context, state/ownership model, failure paths, compensation rules, reconciliation responsibility. |
| S4 — Legacy or partner mediation | Systems with incompatible protocols or information models exchange data across a controlled boundary. Determine adapters, translation, anti-corruption, trust zone and partner-specific controls. | Boundary and trust-zone view, mapping ownership, protocol constraints, partner obligations, audit requirements. |
| S5 — Bulk or large-object transfer | A system exchanges scheduled files, batches or large objects. Determine transfer mechanism, integrity, encryption, resumability, retention, reconciliation and metadata exchange. | Volume/window profile, file/object contract, integrity and retention controls, exception/reconciliation process. |
| S6 — Resilience and operational recovery | A dependency becomes unavailable, messages are duplicated or delayed, or a downstream system is overloaded. Determine retry, idempotency, dead-letter, back-pressure, replay and operational ownership. | Failure-mode analysis, recovery objectives, runbooks, alerting, replay authority and incident ownership. |

A pilot author should select a small set of scenarios that expose different interaction styles and risk conditions. It should not attempt to model every integration flow in an enterprise.

## 6. Architecture view model

The following views are proposed as the minimum coherent view set. A view may be omitted only with a recorded applicability rationale; a view may be expanded when the adopter context requires it.

| View ID | View | Main concern and required content |
|---|---|---|
| ESI-V01 | Context and system landscape | Participating systems, business/service boundaries, internal/external actors, trust boundaries, integration scope and system ownership. |
| ESI-V02 | Interaction and flow topology | Synchronous, asynchronous, event, file/bulk and service-to-service flows; producers, consumers, channels, gateways, brokers and directionality. |
| ESI-V03 | Contract and information exchange | API/message/file contracts, schema ownership, versioning, compatibility, semantic mapping, data classification and information authority references. |
| ESI-V04 | Mediation and processing | Routing, transformation, validation, enrichment, filtering, splitting/aggregation, protocol adaptation and orchestration/choreography decisions. |
| ESI-V05 | Trust, identity and protection | Trust zones, caller/service identity, identity propagation, authentication, authorisation, secrets, encryption, privacy and audit responsibilities. |
| ESI-V06 | Reliability and quality attributes | Delivery semantics, ordering, idempotency, retry/replay, dead-letter handling, back-pressure, timeout, circuit isolation, throughput, latency and availability. |
| ESI-V07 | Deployment and platform topology | Logical platform capabilities, runtime placement, network zones, connectivity, tenancy, control/data planes, shared versus domain-owned services and resilience zones. |
| ESI-V08 | Operations and service management | Service ownership, SLOs/SLAs, telemetry, tracing, logs, alerting, incident/problem/change, capacity, cost, support and operational readiness. |
| ESI-V09 | Governance and lifecycle | Architecture decision rights, standards, exception process, contract onboarding, version/deprecation, platform product lifecycle, supplier/partner governance and assurance. |
| ESI-V10 | Transition and evolution | Current-to-target migration, coexistence, sequencing, cutover, rollback, decommissioning, capability adoption and technical debt retirement. |

### View relationships

- ESI-V01 establishes the boundaries and actors used by all other views.
- ESI-V02 identifies each integration flow and its interaction style.
- ESI-V03 defines the information and contract obligations of those flows.
- ESI-V04 describes how each flow is mediated and processed.
- ESI-V05 and ESI-V06 apply cross-cutting controls to every relevant flow.
- ESI-V07 places logical capabilities into deployment and trust zones.
- ESI-V08 establishes run-time accountability and service management.
- ESI-V09 governs change across contracts, platforms and participating teams.
- ESI-V10 explains how the target state can be reached and safely evolved.

A single diagram must not be used as a substitute for these distinct concerns. A context diagram, flow model, deployment view and trust-boundary view answer different questions and should remain separately reviewable, even when presented together.

## 7. Integration capability responsibilities

The Blueprint should describe capabilities and responsibilities, not prescribe a mandatory product stack.

| Capability area | Responsibility | Key design decisions |
|---|---|---|
| Interface and contract management | Define, publish, discover, version and retire interaction contracts. | API/message/file contract ownership; compatibility policy; consumer notification; catalogue and registry authority. |
| Connectivity and mediation | Establish secure connectivity and adapt protocols or endpoints. | Gateway, broker, adapter, direct connection, private connectivity, partner edge and placement. |
| Routing and flow processing | Direct, transform, validate, enrich and compose interactions. | Content-based routing, translation, mapping ownership, orchestration versus choreography, synchronous versus asynchronous flow. |
| Event and messaging services | Provide decoupled delivery and distribution. | Topic/queue topology, subscription model, retention, ordering, replay, delivery guarantees and consumer isolation. |
| Identity and policy enforcement | Establish and propagate trusted identities and enforce access decisions. | Workload identity, delegated identity, token exchange, policy decision/enforcement points, secrets and trust-zone transitions. |
| Reliability and recovery | Handle faults, overload, duplicates, delay and partial completion. | Timeout, retry, idempotency, circuit isolation, dead-letter, replay, compensation and reconciliation. |
| Observability and audit | Make integration behaviour and accountability measurable. | Correlation/trace context, metrics, logs, audit events, sensitive-data redaction, retention and alert ownership. |
| Platform and runtime management | Operate shared or domain-owned integration runtimes. | Control-plane boundaries, deployment topology, tenancy, capacity, lifecycle, patching, cost and support model. |
| Governance and assurance | Control standards, onboarding, exceptions and lifecycle. | Architecture authority, contract approval, data stewardship, risk acceptance, exception expiry and conformance evidence. |

## 8. Interaction-style selection principles

The Blueprint must explain the conditions under which an interaction style is appropriate. It must not present one style as universally superior.

- **Synchronous request/response** is appropriate when the consumer requires an immediate result and the dependency's latency and availability can be accepted. It creates temporal coupling and requires explicit timeout, retry and overload policies.
- **Asynchronous messaging** is appropriate when temporal decoupling, buffering or independent processing is valuable. It introduces delivery, ordering, duplicate, replay and eventual-consistency concerns.
- **Event publication/subscription** is appropriate when a source needs to communicate state changes or facts to multiple interested consumers without owning their processing. Event semantics and ownership must be explicit.
- **Orchestration** is appropriate when a process needs a visible coordinating authority, central state or explicit control over steps and compensation.
- **Choreography** is appropriate when autonomous participants can react to events under clear ownership and bounded coupling. It requires strong traceability and distributed process observability.
- **File/bulk transfer** remains appropriate for batch, partner, legacy or large-volume exchange where its latency and control characteristics meet requirements. It requires integrity, encryption, retention, duplicate handling and reconciliation.
- **Direct system-to-system connectivity** may be appropriate for simple, bounded cases. The Blueprint should not insert shared middleware where it adds no material control or reuse value.

## 9. Quality attributes and assurance concerns

Each adoption must define measurable targets rather than inherit generic values from this research proposal.

- **Performance:** throughput, peak/burst profile, end-to-end latency, payload size and processing window.
- **Availability and resilience:** availability objective, dependency tolerance, recovery time/objective, failure isolation and degraded-mode behaviour.
- **Delivery correctness:** loss/duplication tolerance, ordering scope, idempotency, replay and reconciliation.
- **Security and privacy:** identity assurance, least privilege, encryption, data minimisation, classification, residency, retention and auditability.
- **Interoperability:** protocol support, contract compatibility, semantic mapping, version evolution and partner interoperability.
- **Scalability:** producer/consumer growth, partitioning, concurrency, back-pressure and tenant isolation.
- **Operability:** traceability, service ownership, runbooks, support hours, alert quality, incident response and change control.
- **Maintainability and evolvability:** contract lifecycle, platform portability, replaceability, migration and deprecation.
- **Cost and sustainability:** platform and network cost, operational effort, data transfer, licensing and avoidable duplication.

The assurance model should require evidence for the selected flows and controls, not a blanket claim that the architecture is secure, resilient or highly available.

## 10. Pattern composition policy

The AP review identified 48 provisional associations for `BLU-CAND-021`. The map classifies each as `direct-supporting` or `conditional-supporting`; neither classification means that a pattern is mandatory.

The strongest direct-supporting mechanisms include API Gateway; Message, Message Channel, Message Endpoint, Message Router and Message Translator; Guaranteed Delivery; Idempotent Consumer; Dead Letter Channel; Retry; Distributed Tracing; and Message Sequence. Other patterns are conditional on selected topology, interaction style, workload or failure requirements.

The full identifiers, rationales and false-positive controls remain in [PATTERN-DEPENDENCY-MAP.yaml](./PATTERN-DEPENDENCY-MAP.yaml). This pilot scope does not copy or redefine those AP records. During detailed composition design, every selected AP must be checked against its current canonical source record and assigned a role in a particular view or scenario.

**No AP is a universal or mandatory dependency.** A design that has no use for a pattern should omit it and explain the relevant alternative. Pattern presence alone does not prove that the Blueprint is complete.

## 11. External authorities and unresolved references

The pilot must use canonical records from their owning repositories once the exact record and identifier have been verified. This tranche deliberately does not invent identifiers or treat catalogue names as confirmed references.

| Concern | Authority to inspect | Blueprint treatment |
|---|---|---|
| Business outcomes, capabilities and processes | Relevant business capability and process catalogues | Reference the actual business context and outcomes; do not reproduce domain definitions. |
| Information assets and information ownership | `dea-catalog-information-assets` | Resolve exact information assets, data classifications, stewardship and lifecycle references as relevant to each flow. |
| System functions and application responsibilities | Owning system-function catalogue | Reference verified system-function records and responsibility boundaries; repository path and catalogue availability still require confirmation. |
| Enterprise meaning and semantic mappings | `dea-semantic-architecture` and `dea-ontology` | Reference approved semantic authorities when available; do not define a competing canonical ontology in the BLU. |
| Identity, security and trust | Relevant security, identity and policy authorities | Reference authoritative controls and standards; define only integration-specific propagation and enforcement points here. |
| Architecture patterns | `dea-catalog-patterns` | Reference exact AP IDs from the reviewed map and verify source records before composition approval. |
| Framework adoption and enterprise architecture governance | DERA and applicable enterprise governance | Align the pilot with framework-level governance without transferring BLU catalogue ownership. |

**Open evidence items:** exact system-function references; relevant information asset IDs for interface contracts, events, messages, integration logs and audit records; applicable identity/security authorities; and approved semantic/contract governance references.

## 12. Pilot deliverables and admission evidence

A pilot assessment should produce:

1. A bounded context and system landscape with named owners and trust boundaries.
2. A selected set of representative scenarios, including at least one synchronous and one asynchronous/event interaction where applicable.
3. A flow inventory identifying interaction style, data classification, contract owner, producer, consumer, criticality and operational owner.
4. The ESI-V01 to ESI-V10 view set, with applicability decisions and cross-view consistency.
5. A scenario-to-pattern traceability matrix using exact AP IDs and justified optionality.
6. A contract and information governance approach, including versioning, compatibility, stewardship and semantic mapping.
7. A security and identity flow, including trust-zone transitions and responsibility boundaries.
8. Measurable quality attribute targets and evidence for failure, recovery, observability and operations.
9. A platform topology decision with alternatives and rationale; centralised hub is one option, not the default.
10. A transition approach and explicit risks, assumptions, constraints, dependencies and unresolved questions.
11. Business, architecture, security, information governance and operations review evidence.
12. A record of tailoring decisions and lessons that can be reused without exposing organisation-sensitive implementation details.

### Pilot acceptance gates

| Gate | Acceptance condition |
|---|---|
| G1 — Boundary | Scope is a reusable integration target-state composition, not a product selection or general enterprise reference architecture. |
| G2 — Context | Participating system boundaries, owners, trust zones and intended outcomes are explicit. |
| G3 — Scenarios | Representative interaction scenarios expose the design decisions and failure conditions the Blueprint claims to address. |
| G4 — Views | Applicable architecture views are complete, consistent and traceable to the scenarios. |
| G5 — Composition | Every selected AP is canonical, exact-ID referenced, contextually justified and non-mandatory unless a separately approved rule establishes otherwise. |
| G6 — Authority | Domain, information, identity, security and semantic references are verified against their owning repositories or explicitly recorded as unresolved. |
| G7 — Quality and operations | Quality targets, failure handling, observability, ownership and operational acceptance evidence are defined. |
| G8 — Reuse | Applicability, exclusions, tailoring points and reusable value are demonstrated beyond one implementation. |
| G9 — Governance | Owner, reviewer, provenance, lifecycle and maintenance responsibilities are agreed. |

Passing these gates qualifies a candidate for consideration as a canonical Blueprint; it does not automatically create or approve a canonical record.

## 13. Risks and design cautions

- **Hub bias:** treating a central integration hub as the only valid topology can create bottlenecks and excessive coupling. Evaluate federated and domain-aligned alternatives.
- **Pattern over-composition:** including every related AP makes the Blueprint unhelpful. Select patterns by scenario and record alternatives.
- **Contract ambiguity:** technical schema compatibility does not guarantee shared business meaning. Identify semantic ownership and mapping responsibility.
- **Distributed failure opacity:** asynchronous and choreographed flows can hide process state. Require correlation, traceability, reconciliation and explicit ownership.
- **Security boundary gaps:** authentication at an ingress point does not establish end-to-end trust or authorisation. Trace identity and policy across each hop.
- **Unowned exceptions:** dead-letter queues, failed files, replay and compensation need accountable business and operational owners.
- **Domain duplication:** avoid copying information, system function, identity, policy or ontology records into the Blueprint.
- **Vendor lock-in:** describe logical capabilities and decision criteria before selecting products or product-specific services.

## 14. Decisions requested from reviewers

Reviewers are asked to assess:

1. Whether the scope boundary is sufficiently precise for a reusable Enterprise Systems Integration Blueprint.
2. Whether the ten-view model is complete without becoming an excessive enterprise integration framework.
3. Whether the scenario set tests the relevant interaction and operating concerns.
4. Whether the external-authority gaps are correctly identified and assigned to their owners.
5. Whether the proposed admission gates are adequate before schema design and canonical record authoring.

## 15. Source baseline and limitations

- Candidate and boundary baseline: [CANDIDATE-INVENTORY.yaml](./CANDIDATE-INVENTORY.yaml) and [BOUNDARY-ASSESSMENT.md](./BOUNDARY-ASSESSMENT.md).
- AP dependency baseline: [PATTERN-DEPENDENCY-MAP.yaml](./PATTERN-DEPENDENCY-MAP.yaml), whose recorded snapshot is 2026-12-08 and whose record-level review covers 85 of 85 canonical AP entries.
- AP rationale and limitations: [PATTERN-DEPENDENCY-ASSESSMENT.md](./PATTERN-DEPENDENCY-ASSESSMENT.md).
- Blueprint entity allocation: [metamodel-pointer.yaml](../metamodel-pointer.yaml), pinned to OpenDEAM v0.4.0.

The pilot is a research proposal. It does not assert that the source catalogues already contain every required authority, that any particular integration implementation exists, or that the proposed views and gates have been approved.
