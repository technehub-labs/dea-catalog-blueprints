# Enterprise Systems Integration — External Authority and Scenario Evidence Assessment

> **Status:** Research assessment for review. It does not amend external catalogues, assert new relationships in them, or admit a canonical Blueprint.
>
> **Candidate:** `BLU-CAND-021` — Enterprise Systems Integration  
> **Research baseline:** 2026-12-08  
> **Scope baseline:** `research/ENTERPRISE-SYSTEMS-INTEGRATION-PILOT-SCOPE.md` and its YAML companion.

## 1. Purpose and result

This tranche resolves the external-authority questions raised by the pilot scope and tests the six scenario classes against the current OpenDEA catalogue evidence.

The review confirms that several important authorities already exist and contain useful canonical records. It also identifies catalogue documentation drift and important distinctions that the Blueprint must preserve.

**Main findings**

1. The Integration Interface catalogue is the correct authority for interaction boundaries. Its population is reported as 627 admitted records; its method distinguishes interfaces from service contracts, API contracts and runtime products.
2. The API catalogue contains 627 canonical records in its generated index. The API Gateway Public API Contract is an active canonical record and asserts a verified, active `specifies` relationship to the API Gateway Public Interface.
3. The Information System Service catalogue reports 623 admitted service contracts. The API Gateway interface binds to `dea:information-system-service-api-gateway-service`.
4. The Information System Function catalogue has 644 function records across 15 domains. The Integration and Interoperability domain has 47 records. Relevant identity, event, API and message-handling functions are present, but the inspected domain-index entries carry `planned` lifecycle status.
5. The Event catalogue index contains 1,026 canonical Event records. An Event is a business or system occurrence, not an event stream, broker, topic or integration runtime.
6. Controls and Information Classes provide useful control and classification references. The Digital Identity catalogue currently reports zero canonical records.
7. The Information Asset catalogue contains 4,198 canonical records, but the targeted index scan did not identify dedicated canonical assets for integration contracts, interface definitions, messages, integration logs or audit records. Do not repurpose API performance metrics as interface or contract assets.
8. Enterprise Semantic Architecture and Enterprise Ontology remain proposed pillars. They are not yet a mature source of approved semantic patterns or formal assertions for this pilot.

## 2. Authority model and evidence status

### 2.1 Integration Interface (IF) — interaction boundary authority

**Repository:** `technehub-labs/dea-catalog-integration-interfaces`  
**Entity:** `dea:IntegrationInterface` (`IFI`)  
**Population:** README reports 627 admitted records, 37 system classes; CR-IS-CAT-04A/04B.

The catalogue's cardinal boundary test is whether the same interaction boundary can be operationalised by materially different vendor implementations. An IF record describes the means and shape of exchange; it is neither the service contract nor the API contract artefact and does not canonise a broker, gateway or bus product.

The inspected canonical record:

- `dea:integration-interface-api-gateway-public`
- `lifecycle_status: active`
- `interface_kind: rest-api`
- `consumer_class: mixed`
- `interaction_pattern: request-response`
- `service_binding.service_id: dea:information-system-service-api-gateway-service`
- Three vendor corroborations are recorded as evidence only.

The record's `governance.approval_status` is `proposed`, despite its active lifecycle status and its presence in the populated catalogue. The Blueprint must not infer approval from lifecycle status or catalogue population alone. A pilot reference to this record is valid as a source example, but its approval state must remain visible.

The IF catalogue requires exactly one service or component binding, uses pinned snapshots for reference resolution, and expresses typed relationships in a separate relationship registry. Its record standard prohibits endpoints, operations, schemas, protocol versions and vendor product names in record prose. These are material design constraints for the Blueprint's own cross-catalogue references.

### 2.2 API — API contract authority

**Repository:** `technehub-labs/dea-catalog-api-contracts`  
**Entity:** `dea:API` (`API`)  
**Generated index:** 627 canonical records.

The exact API Gateway record is:

- `dea:api-api-gateway-public`
- `lifecycle_status: active`
- Version `1.0.0`
- Its relationship instance `dea:relationship-api-gateway-public-specifies` asserts `dea:specifies` from the API record to `dea:integration-interface-api-gateway-public`.
- Relationship status is `active`; provenance verification status is `verified`.

This is a direct, concrete example of the distinction the Blueprint must preserve:

`API contract --dea:specifies--> Integration Interface`

The API contract describes request/response shape; the IF record describes the interaction boundary. Neither is an implementation or a runtime product.

**Documentation drift:** the API README and Foundations document still describe the catalogue as a foundation with population gated/pending, while the generated `CATALOG.yaml` reports 627 canonical records and the inspected API record is active with a canonical provenance ladder. The IF README likewise refers to the API catalogue as pending, while the API record already contains the active verified `specifies` relationship. Treat the machine index and inspected record as evidence of current content, but record this as a source-catalogue documentation reconciliation item. Do not silently rewrite the source catalogue from this Blueprint repository.

### 2.3 Information System Service (ISS) — service contract authority

**Repository:** `technehub-labs/dea-catalog-information-system-services`  
**Entity:** `dea:InformationSystemService` (`ISS`)  
**Population:** README reports 623 admitted records.

The ISS catalogue owns the service contract: what a service offers and to whom. It is distinct from the interface that operationalises the service, the component that implements it, and the function performed by a system.

The IF API Gateway record binds to:

- `dea:information-system-service-api-gateway-service`

The ISS README describes a populated 623-record catalogue, with exposures declared to the IF catalogue and resolved in the CR-IS-CAT-04B population. This is a suitable reference authority for service boundaries and service ownership, subject to resolving the exact record and its record-level lifecycle/approval fields during a real pilot.

### 2.4 Information System Function (ISF) — system behaviour authority

**Actual repository:** `technehub-labs/dea-catalog-system-functions`  
**Canonical intended repository name:** `dea-catalog-information-system-functions`  
**Rename:** still pending according to the repository README and identifier map.  
**Population:** 644 functions across 15 domains, per the v1-alpha index and CR-IS-CAT-01C-P4.

The catalogue's root index identifies:

- `isf:domain:integration-and-interoperability` — 47 functions.
- `isf:domain:identity-and-access` — 30 functions.
- `isf:domain:workflow-and-orchestration` — 175 functions.
- `isf:domain:security-privacy-and-trust` — 3 functions.
- `isf:domain:monitoring-and-observability` — 15 functions.

Exact function identifiers found in the relevant domain indexes include:

| Function | Canonical ID | Index lifecycle |
|---|---|---|
| Integration and Interoperability (parent) | `dea:information-system-function-integration-and-interoperability` | planned |
| API Request Handling | `dea:information-system-function-api-request-handling` | planned |
| Event Publication | `dea:information-system-function-event-publication` | planned |
| Interface Validation | `dea:information-system-function-interface-validation` | planned |
| Identity and Access Management (parent) | `dea:information-system-function-identity-and-access-management` | planned |
| Authentication | `dea:information-system-function-authentication` | planned |
| Access Policy Evaluation | `dea:information-system-function-access-policy-evaluation` | planned |
| Security Monitoring | `dea:information-system-function-security-monitoring` | planned |
| Threat Detection | `dea:information-system-function-threat-detection` | planned |

The integration domain also includes function identifiers for message store-and-forward, duplicate-message detection, message acknowledgement, standards-level validation, event-stream consumer offsets, topic retention, schema compatibility and consumer-lag monitoring. These are useful candidate references for detailed flow and operational views. Their individual record status must be checked before they are presented as approved or active system functions.

**Important:** the catalogue's populated count does not mean every function is active or approved. The domain indexes inspected in this tranche label the listed functions `planned`. Use them as canonical catalogue references with their lifecycle state preserved; do not claim operational availability.

### 2.5 Event (EVT) — event meaning authority

**Repository:** `technehub-labs/dea-catalog-event-streams`  
**Entity:** `dea:Event` (`EVT`)  
**Generated index:** 1,026 canonical records.

Examples in the generated index include:

- `dea:event-paypal-payment-authorization-created-qy7mc4`
- `dea:event-paypal-payment-capture-completed-ds7t7t`
- `dea:event-salesforce-platform-events-order-change-bucc9z`
- `dea:event-paypal-invoice-paid-bzfb76`

These records describe significant state changes or business occurrences. They do not by themselves identify a message topic, stream runtime, queue, broker, delivery guarantee or consumer subscription. The Blueprint must distinguish:

- the **Event** (meaning of the occurrence);
- the **Integration Interface** (the interaction boundary);
- the **API or service contract** (the contract where applicable);
- the **message/event transport and runtime** (implementation and deployment choices);
- the **system function** that publishes, consumes or processes the event.

**Documentation drift:** the Event README and Foundations still describe population as gated, while the generated index reports 1,026 canonical Event records. Record-level evidence and catalogue-owner reconciliation are needed before relying on broad population claims.

### 2.6 Controls and Information Classes — control and classification authority

**Controls repository:** `technehub-labs/dea-catalog-controls`  
**Entity:** `dea:Control` (`CTL`); 20 canonical records.

Exact active control examples in the generated index and inspected record include:

- `dea:control-encryption-at-rest-and-transit`
- `dea:control-data-minimization`
- `dea:control-disclosure-logging`
- `dea:control-need-to-know-access`
- `dea:control-role-based-access-with-unique-ids`
- `dea:control-workforce-access-management`

The encryption record is active and approved, and its evidence ties it to information-class handling requirements. These are candidate references for the Blueprint's control mapping, not a complete integration security control set.

**Information Classes repository:** `technehub-labs/dea-catalog-information-classes`  
**Entity:** `dea:InformationClass` (`IC`); 8 canonical records.

Examples include public, internal, confidential, PII, PHI, PCI, trade secret and material non-public information. Information class records carry handling requirements and may mandate controls. The Blueprint should reference the applicable class and control records per flow; it must not invent a blanket classification or assume that encryption alone satisfies the class's handling requirements.

### 2.7 Digital Identity authority — population gap

**Repository:** `technehub-labs/dea-catalog-digital-identities`  
**Entity:** Digital Identity (`DI`)  
**Generated index:** zero canonical records.

The catalogue currently has an open change request and no admitted canonical identity records. Consequently, the Blueprint must not reference a fabricated Digital Identity ID or imply that this catalogue provides a populated identity model.

For the pilot, identity responsibilities can be evidenced through the existing ISF identity/authentication/access-policy function references, relevant controls and the enterprise's actual identity provider evidence. This is not a substitute for a canonical Digital Identity entity where one is required.

### 2.8 Information Assets — information purpose and consumption authority

**Repository:** `technehub-labs/dea-catalog-information-assets`  
**Entity:** `dea:InformationAsset` (`IA`); 4,198 canonical records.

The Information Asset catalogue defines information by its context and consuming purpose, not by storage medium. The targeted generated-index scan found API-related metrics and capability/assurance artefacts, but no dedicated canonical record clearly representing an integration API contract, integration interface, event/message payload, integration log or audit record.

Examples such as API contract compliance and API contract test coverage are measures, not API contracts. The Blueprint must not misclassify metrics as interface or contract entities. If a pilot requires a governed information asset for logs, audit evidence, message payloads or integration reports, first establish whether an existing canonical asset genuinely matches; otherwise record the gap and route it to the Information Asset catalogue's own admission process.

### 2.9 Semantic Architecture and Ontology — proposed authority status

- `technehub-labs/dea-semantic-architecture` describes the Enterprise Semantic Architecture discipline and explicitly marks it as a proposed pillar.
- `technehub-labs/dea-ontology` describes the Enterprise Ontology discipline and explicitly marks it as a proposed pillar.

These repositories establish a useful future authority boundary: ESA owns the architecture of meaning; EO owns formal ontological assertions. Their current proposal status means this Blueprint must not claim that approved semantic architecture patterns or formal enterprise ontology assertions have been sourced from them. Use established catalogue definitions and documented local mapping decisions, and record semantic authority gaps for later resolution.

## 3. Cross-catalogue relationship model

The following relationship model is evidenced by the inspected catalogues and API Gateway records:

```mermaid
flowchart LR
  ISS["Information System Service\nISS catalogue"]
  IF["Integration Interface\nIF catalogue"]
  API["API contract\nAPI catalogue"]
  ISF["Information System Function\nISF catalogue"]
  EVT["Event\nEvent catalogue"]
  CTL["Control / Information Class\nCTL / IC catalogues"]
  ISS -->|"dea:exposes"| IF
  API -->|"dea:specifies"| IF
  ISF -. "performs behaviour at system boundary" .-> IF
  ISF -. "publishes or processes" .-> EVT
  CTL -. "constrains handling" .-> API
  CTL -. "constrains handling" .-> EVT
```

The dotted conceptual associations are not asserted as new relationship instances by this research. They describe the pilot's architecture concerns and must be resolved through the metamodel relationship vocabulary and the owning catalogue's relationship registry before any formal relationship is claimed.

The verified API-to-interface relationship is an explicit typed relationship instance. The IF-to-service binding and IF relationship registry are separately governed by the IF catalogue. The Blueprint should reference these source-owned assertions rather than duplicating them.

## 4. Scenario evidence traceability

| Pilot scenario | Evidence found | What it supports | Remaining evidence |
|---|---|---|---|
| ESI-S01 — Synchronous service interaction | API Gateway Public API Contract `dea:api-api-gateway-public`; IF `dea:integration-interface-api-gateway-public`; service binding `dea:information-system-service-api-gateway-service`; API Request Handling ISF function | A canonical, vendor-neutral REST request/response contract and a distinct active interaction boundary with mixed consumers | Confirm service record lifecycle/approval; inspect API/IF record documentation; capture a real or anonymised consumer/provider context and measured NFRs |
| ESI-S02 — Asynchronous business event | Event Publication ISF function; Event records such as `dea:event-salesforce-platform-events-order-change-bucc9z` and `dea:event-paypal-payment-capture-completed-ds7t7t) | Event semantics and system behaviour have catalogue homes | Identify an actual event-stream/message-topic IF record and producer/consumer contract; verify schema ownership, ordering, replay and retention |
| ESI-S03 — Long-running cross-system process | ISF Workflow and Orchestration domain (175 indexed functions); integration AP review includes Saga, orchestration/choreography-related patterns | A function-domain home and pattern evidence exist for distributed process coordination | Select exact canonical function and AP records for one scenario; obtain process ownership, state, compensation and reconciliation evidence |
| ESI-S04 — Legacy or partner mediation | IF taxonomy includes external-partner consumers; API Gateway Public IF is mixed; ISF integration domain includes interface validation and message translation/processing functions | Boundary, partner consumer class and mediation behaviour are represented | Select a concrete partner/legacy boundary, trust-zone evidence, mapping owner, partner obligation and data classification |
| ESI-S05 — Bulk or large-object transfer | API index includes `dea:api-card-payment-network-authorization-clearing-settlement-clearing-file-exchange`; IF taxonomy includes `file-transfer` and `batch` cells | File exchange is represented as a contract/boundary concern | Resolve the matching IF and service records, and obtain volume, integrity, encryption, retention, duplicate and reconciliation requirements |
| ESI-S06 — Resilience and operational recovery | ISF integration domain includes store-and-forward, duplicate detection, acknowledgement and event-stream consumer-lag function identifiers; AP map includes retry, idempotent consumer, dead-letter and tracing patterns | Relevant functions and pattern mechanisms are catalogued | Verify exact function record lifecycle and AP applicability; obtain retry/replay ownership, recovery objectives, runbooks and incident evidence |

### Scenario selection recommendation

Use S01, S02 and S06 as the minimum first evidence pilot because together they exercise synchronous contracts, asynchronous event semantics and operational failure handling. Add S04 or S05 when partner or batch/file integration is a material part of the adopting enterprise's context. S03 should be included when cross-system business state and compensation are material; do not force orchestration into a pilot that does not need it.

## 5. Source-catalogue reconciliation issues

The Blueprint repository should not attempt to repair these source repositories. Track them as external source-owner issues:

| Issue | Evidence | Consequence |
|---|---|---|
| API catalogue documentation lag | README/Foundations describe population as gated; generated index and API Gateway record show 627 canonical and active API record with verified `specifies` relationship | Ask API catalogue owner to reconcile README/Foundations with actual population and cross-catalogue state |
| Event catalogue documentation lag | README/Foundations describe population as gated; generated index shows 1,026 canonical events | Ask Event catalogue owner to reconcile docs with generated index and record status |
| IF record approval status | API Gateway IF is active but its approval status is proposed | Preserve both fields; confirm whether record-level approval is pending and what use is permitted |
| ISF repository rename and lifecycle | Canonical target name differs from actual repo; 644 populated functions, many inspected index entries lifecycle planned | Resolve rename and confirm intended meaning of planned lifecycle before using functions as approved operational capabilities |
| Digital Identity population | Catalogue has zero canonical records | Do not invent Digital Identity IDs; route any required canonical identity asset through its owner |
| Information Asset integration records | Targeted index scan did not identify direct contract/interface/message/log/audit assets | Do not force-fit unrelated metric records; request exact IA references or source-catalogue admission |
| ESA/EO maturity | Both repositories explicitly proposed | Do not cite proposed scaffolds as approved semantic/ontological authorities |

## 6. Implications for Blueprint record design

The authority review supports the following schema design requirements, but does not yet author the schema:

1. **Typed references:** distinguish `service_contract_ref`, `integration_interface_ref`, `api_contract_ref`, `system_function_refs`, `event_refs`, `information_class_refs`, `control_refs` and selected AP references. Do not place all external references into one untyped list.
2. **Relationship provenance:** record the source catalogue, source record ID, source version or commit pin, relationship predicate, direction and verification status. A reference and an asserted relationship are not interchangeable.
3. **Lifecycle and approval separation:** capture source record lifecycle status and approval status independently. Do not infer approval from `active`, catalogue population or the presence of an ID.
4. **Evidence state:** distinguish verified canonical reference, canonical-but-planned, proposed, unresolved, and not applicable. These states must be machine-readable.
5. **Authority ownership:** identify the owning repository and the local role of each reference; never copy source-owned entity definitions into the Blueprint.
6. **Context-specific composition:** link APs, functions, contracts, interfaces, events, controls and information classes to the relevant scenario and architecture view, not simply to the Blueprint as an undifferentiated bundle.
7. **Snapshot discipline:** use source commit pins or release refs for reproducible validation where the source catalogue provides them. Avoid CI-time live fetches.
8. **Unresolved-reference handling:** allow explicit, reviewable gaps during research; require resolution or approved deferral before canonical admission.

## 7. Review decisions requested

1. Confirm the authority boundary and the typed cross-catalogue reference model.
2. Confirm that the API Gateway example is suitable as the first concrete synchronous scenario, while preserving the IF record's proposed approval status.
3. Confirm S01, S02 and S06 as the minimum evidence pilot set.
4. Confirm that the API and Event catalogue documentation drift should be referred to their respective owners rather than repaired in this repository.
5. Confirm the handling of the unpopulated Digital Identity catalogue and the proposed ESA/EO authorities.
6. Confirm that the Blueprint schema design should now proceed as a separate research tranche, with explicit reference-state and provenance fields.

## 8. Evidence limitations

This is a repository-level evidence review, not a review of a named enterprise's production architecture. Canonical catalogue presence demonstrates that a concept or record is catalogued; it does not demonstrate that an adopter has deployed it, that a specific runtime exists, or that an architecture control is effective in operation.

Record-level approval, lifecycle, relationship status and source pins must be checked before a concrete adoption uses any reference. Scenario evidence must come from an actual or anonymised adopter context before the candidate can pass the pilot admission gates.
