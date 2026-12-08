# Architecture Pattern Dependency Assessment

> **Status:** Provisional discovery baseline, 2026-12-08. This is not an approved composition specification for any Blueprint.

## 1. Scope and method

This assessment examines the canonical Architecture Pattern records in `technehub-labs/dea-catalog-patterns` and maps a limited set of candidate BLUs to relevant records. It uses exact pattern IDs and record paths, not name-only matches.

The generated `CATALOG.yaml` contains 2,282 canonical entities overall, but only **85 entries are typed `ArchitecturePattern`**. The mapping is restricted to records where `type: ArchitecturePattern` and `state: canonical`. The catalogue snapshot used here has blob SHA `1f8c3c7b4befe5b003107cbb6e9f1d4b0b2486f5`.

Sixty-four of the 85 canonical Architecture Pattern records have now been inspected at entity-file level for their problem, solution, applicability and provenance. The full set of 85 was inventoried by type and canonical state; the remaining 21 records are outside the current detailed review. The Enterprise Systems Integration mapping below is based on the inspected records and is a focused discovery assessment, not a complete record-by-record analysis of all 85 patterns against all 58 Blueprint candidates.

Machine-readable mapping: [PATTERN-DEPENDENCY-MAP.yaml](./PATTERN-DEPENDENCY-MAP.yaml).

## 2. Interpretation rules

- **Direct-supporting** means the inspected pattern addresses a material design concern within the candidate's potential scope. It does not mean the pattern must appear in every instance.
- **Conditional-supporting** means the pattern is relevant only where the blueprint's stated context requires that concern.
- A pattern is not a mandatory dependency merely because it is related to the candidate's topic.
- Pattern coverage does not prove that a coherent Blueprint exists. A BLU must still provide a bounded target state, context, design rationale, views, decisions, trade-offs and traceability.
- An empty mapping means no direct association has been established in this pass; it does not prove that no useful pattern exists.

## 3. Initial candidate findings

| Candidate | Relevant canonical APs identified | Coverage assessment |
|---|---|---|
| Business Capability Architecture | Decompose by Business Capability; Decompose by Domain-Driven Bounded Context | Partial. These address service/domain decomposition, not a complete business architecture. |
| Enterprise Systems Integration | API Gateway; Message; Message Channel; Message Endpoint; Message Router; Message Translator; Normalizer; Pipes and Filters; Splitter; Aggregator; Publish-Subscribe Channel; Publisher/Subscriber; Event-Driven Consumer; Polling Consumer; Guaranteed Delivery; Idempotent Consumer; Dead Letter Channel; Retry; Queue-Based Load Leveling; Async Request-Reply; Correlation Identifier; Gateway Routing/Aggregation; Content Enricher; Claim Check; Saga; Compensating Transaction; Transaction Outbox; Transaction Log Tailing; Distributed Tracing; Log Aggregation; Wire Tap; Control Bus; Throttling; Gatekeeper; Ambassador; Circuit Breaker; Bulkhead; Server-Side Service Discovery; CQRS; Event Sourcing; Anti-Corruption Layer | Substantial reusable pattern coverage across API mediation, messaging, transformation, delivery, event publication, coordination and operations. Still not a complete enterprise integration architecture. |
| Application Modernisation | Strangler Fig; Anti-Corruption Layer; API Gateway (conditional) | Promising but partial. Migration and transition concerns extend beyond these patterns. |
| Cloud Architecture | Infrastructure as Code; Immutable Infrastructure; Sidecar Proxy Mesh (conditional) | Partial. No broad cloud landing-zone or workload architecture coverage established. |
| Identity and Access Architecture | Federated Identity | Insufficient. Federation alone does not cover IAM. |
| Multi-Agent Systems Architecture | Scheduler Agent Supervisor | Insufficient. Orchestration alone does not cover the multi-agent system. |
| Legacy Transformation Architecture | Strangler Fig; Anti-Corruption Layer | Promising but partial. Needs migration, coexistence and retirement design. |
| Integration Hub Reference Model | API Gateway; Saga; Transaction Outbox (all conditional) | Promising but partial. These do not establish an integration-hub reference model. |
| Data Mesh Reference Model | No direct AP identified | No direct coverage in the current 85-record AP set. |

Exact identifiers and record paths are in the YAML map. The mapped APs remain independently owned by `dea-catalog-patterns`.

## 4. Enterprise Systems Integration: expanded record-level findings

The focused review examined the problem, solution and applicability statements of the integration-relevant AP records rather than relying on titles alone. The 43 associations in the machine-readable map are **supporting options**, not a prescribed stack or a claim that every pattern belongs in every implementation.

### Concern groups

| Concern | Relevant AP mechanisms | Architectural interpretation |
|---|---|---|
| API and edge mediation | API Gateway; Gateway Routing; Gateway Aggregation; Gatekeeper; Ambassador; Backend for Frontend; Backends for Frontends; API Composition | Select according to consumer topology, trust boundary, routing needs and client-specific composition. These are not interchangeable. |
| Message-based connectivity | Message; Message Channel; Message Endpoint; Publisher/Subscriber; Publish-Subscribe Channel; Event-Driven Consumer; Polling Consumer | Establishes asynchronous decoupling. Channel semantics, delivery model and consumer pacing must be explicit. |
| Routing and transformation | Message Router; Message Translator; Normalizer; Content Enricher; Splitter; Aggregator; Pipes and Filters | Covers routing, format conversion, canonicalisation, enrichment, decomposition, recombination and staged processing. |
| Reliability and flow control | Guaranteed Delivery; Idempotent Consumer; Dead Letter Channel; Retry; Queue-Based Load Leveling; Priority Queue; Competing Consumers; Throttling; Claim Check; Correlation Identifier; Async Request-Reply | Addresses persistence, duplicates, poison messages, transient failure, back-pressure, prioritisation, scale, payload size and request/reply correlation. Policies and operational thresholds remain Blueprint decisions. |
| Event and transaction coordination | Transaction Outbox; Transaction Log Tailing; Saga; Compensating Transaction; Choreography; CQRS; Event Sourcing | These solve different problems. Outbox and log tailing are alternative publication mechanisms in suitable contexts; Saga and Choreography concern workflow coordination; Event Sourcing and CQRS are domain/data design choices, not default integration prerequisites. |
| Runtime resilience and operations | Circuit Breaker; Bulkhead; Service Discovery / Server-Side Discovery; Distributed Tracing; Log Aggregation; Health Check API; Health Endpoint Monitoring; Wire Tap; Control Bus | Provides resilience, endpoint discovery, observability, health, audit and runtime management. Operational ownership and service objectives still need to be defined. |
| Legacy and heterogeneous integration | Anti-Corruption Layer; Strangler Fig; Message Translator; Normalizer; Gatekeeper | Useful at system and model boundaries. Strangler Fig is principally a transformation pattern and should not be treated as a mandatory integration component. |

### Composition cautions

- **Outbox versus transaction-log tailing:** choose based on database/platform capabilities, operational ownership and consistency guarantees. They are not two mandatory layers in one design.
- **Saga versus choreography:** Saga describes distributed transaction coordination; choreography is one coordination style. A Saga can be orchestrated or choreographed. The choice depends on process complexity, visibility and control requirements.
- **Event Sourcing versus event publication:** event sourcing is a state-persistence model. Publishing integration events does not require adopting event sourcing.
- **CQRS versus integration:** CQRS is a read/write separation choice. It should not be introduced merely because systems exchange messages.
- **API Gateway versus message broker:** synchronous request mediation and asynchronous message distribution are different interaction styles. One does not replace the other.
- **Duplicate or overlapping AP records:** the catalogue contains conceptually overlapping entries (for example, Publisher/Subscriber and Publish-Subscribe Channel; two Competing Consumers entries; two Circuit Breaker entries; two Pipes and Filters entries). The Blueprint should cite the exact record that fits the selected semantics. The AP catalogue owner may separately decide whether these records need reconciliation; this review does not consolidate or alter AP records.

### Material architecture gaps

The AP corpus does not, by itself, define enterprise integration governance or a complete target architecture. The Blueprint must supply or reference authoritative assets for:

1. API and message contract ownership, lifecycle, compatibility and version governance.
2. Schema registry and canonical information model stewardship.
3. Protocol-specific connectivity and adapter strategy where no matching AP is present.
4. Integration-platform topology, trust zones, deployment model and tenancy boundaries.
5. Identity propagation, authentication, authorisation, secrets and data protection across integration paths.
6. End-to-end service levels, delivery objectives, operational ownership, incident handling, reconciliation and exception management.
7. Enterprise integration standards, portfolio governance, platform product ownership and lifecycle controls.

These are Blueprint-level views, decisions, controls or references to authoritative domain assets. They should not automatically become new AP candidates.

## 5. Important false-positive controls

The discovery process surfaced lexical matches that must not become dependencies:

- **Federated Identity** is not a pattern for a Federated Enterprise Model. Identity federation and enterprise governance federation are different concerns.
- **Shared Database per Service** is not a Shared Services Model. It is a data persistence pattern.
- **Zero Downtime Deployment** is not Zero Trust Architecture. The shared word “zero” is not semantic evidence.
- **Sidecar Proxy Mesh** is a service-mesh pattern, not a Data Mesh pattern.

These exclusions are captured explicitly in the machine-readable map.

## 6. Implications for the candidate backlog

1. Enterprise Systems Integration is the strongest candidate for a pilot Blueprint assessment. Before pilot admission, complete the remaining 21 AP record reviews and define the bounded scope, contexts, integration flows, non-functional requirements and governance views.
2. Application Modernisation and Legacy Transformation overlap materially. Their common Strangler Fig and Anti-Corruption Layer associations strengthen the case for comparing them as one blueprint with a transition view, or two candidates only if their target-state scopes differ.
3. Integration Hub Reference Model should not be treated as a separate blueprint until it is reconciled with Enterprise Systems Integration.
4. Business Capability Architecture has one directly relevant pattern, but that pattern is about service decomposition, not the whole capability architecture. Do not overstate its coverage.
5. Identity and Access, Multi-Agent Systems and Cloud Architecture are not ready for pilot selection on pattern coverage alone.
6. The 85-record catalogue index contains no Data Mesh-specific AP entry identified in the initial inventory; the remaining 21 entity files still require review. This is not grounds to substitute an unrelated mesh pattern.

## 7. Catalogue coverage observation

The current canonical AP corpus is materially weighted toward microservices, distributed systems, integration and cloud-native concerns. The Blueprint candidate inventory is much broader: operating models, business architecture, data, security, AI/agentic, transformation and industry architecture.

This mismatch has two consequences:

- Do not force every candidate to compose existing AP records where the semantic fit is weak.
- Identify whether a gap belongs in the AP catalogue (a genuinely reusable design pattern), another authoritative repository (e.g. semantic or domain architecture), or the BLU itself as contextual architecture composition and decision material.

A Blueprint may reference non-AP authorities and domain assets. Its defining BLU → AP composition should nevertheless remain truthful and must not be padded with unrelated patterns to satisfy a numeric threshold.

## 8. Next sequence

1. Complete the entity-file review of the remaining 25 canonical AP records and confirm whether any alter the Enterprise Systems Integration coverage assessment.
2. Compare Application Modernisation with Legacy Transformation and decide whether one is a variant/transition view of the other.
3. Reconcile Integration Hub Reference Model with Enterprise Systems Integration.
4. Identify genuine pattern-catalogue gaps separately from Blueprint-specific architecture content.
5. Only then select a pilot and define the BLU composition and record template.

## 9. Sources

- [Architecture Pattern catalogue index](https://github.com/technehub-labs/dea-catalog-patterns/blob/main/CATALOG.yaml) — snapshot SHA recorded in the YAML.
- [API Gateway](https://github.com/technehub-labs/dea-catalog-patterns/blob/main/entities/v1-alpha/a/api-gateway-v4yvt8/dea-architecture-pattern-api-gateway-v4yvt8.yaml).
- [Anti-Corruption Layer](https://github.com/technehub-labs/dea-catalog-patterns/blob/main/entities/v1-alpha/a/anti-corruption-layer-gkkk3m/dea-architecture-pattern-anti-corruption-layer-gkkk3m.yaml).
- [Decompose by Business Capability](https://github.com/technehub-labs/dea-catalog-patterns/blob/main/entities/v1-alpha/d/decompose-by-business-capability-appf82/dea-architecture-pattern-decompose-by-business-capability-appf82.yaml).
- [Decompose by Domain-Driven Bounded Context](https://github.com/technehub-labs/dea-catalog-patterns/blob/main/entities/v1-alpha/d/decompose-by-domain-driven-bounded-context-mxnn8z/dea-architecture-pattern-decompose-by-domain-driven-bounded-context-mxnn8z.yaml).
- [Event Sourcing](https://github.com/technehub-labs/dea-catalog-patterns/blob/main/entities/v1-alpha/e/event-sourcing-89e55y/dea-architecture-pattern-event-sourcing-89e55y.yaml).
- [CQRS](https://github.com/technehub-labs/dea-catalog-patterns/blob/main/entities/v1-alpha/c/cqrs-4tvy5f/dea-architecture-pattern-cqrs-4tvy5f.yaml).
- [Federated Identity](https://github.com/technehub-labs/dea-catalog-patterns/blob/main/entities/v1-alpha/f/federated-identity-6x9xeh/dea-architecture-pattern-federated-identity-6x9xeh.yaml).
- [Scheduler Agent Supervisor](https://github.com/technehub-labs/dea-catalog-patterns/blob/main/entities/v1-alpha/s/scheduler-agent-supervisor-344ugb/dea-architecture-pattern-scheduler-agent-supervisor-344ugb.yaml).
- [Strangler Fig](https://github.com/technehub-labs/dea-catalog-patterns/blob/main/entities/v1-alpha/s/strangler-fig-cyjdxd/dea-architecture-pattern-strangler-fig-cyjdxd.yaml).
- [Transaction Outbox](https://github.com/technehub-labs/dea-catalog-patterns/blob/main/entities/v1-alpha/t/transaction-outbox-bhex3f/dea-architecture-pattern-transaction-outbox-bhex3f.yaml).
- [Saga](https://github.com/technehub-labs/dea-catalog-patterns/blob/main/entities/v1-alpha/s/saga-fv4aj9/dea-architecture-pattern-saga-fv4aj9.yaml).
- [Sidecar Proxy Mesh](https://github.com/technehub-labs/dea-catalog-patterns/blob/main/entities/v1-alpha/s/sidecar-proxy-mesh-t38995/dea-architecture-pattern-sidecar-proxy-mesh-t38995.yaml).
- [Infrastructure as Code](https://github.com/technehub-labs/dea-catalog-patterns/blob/main/entities/v1-alpha/i/infrastructure-as-code-ysjd4s/dea-architecture-pattern-infrastructure-as-code-ysjd4s.yaml).
- [Immutable Infrastructure](https://github.com/technehub-labs/dea-catalog-patterns/blob/main/entities/v1-alpha/i/immutable-infrastructure-6sf3fc/dea-architecture-pattern-immutable-infrastructure-6sf3fc.yaml).
- [Distributed Tracing](https://github.com/technehub-labs/dea-catalog-patterns/blob/main/entities/v1-alpha/d/distributed-tracing-g85kyn/dea-architecture-pattern-distributed-tracing-g85kyn.yaml).
