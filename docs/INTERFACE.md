# SLAProof contract interface

The constructor takes no arguments. IDs begin at zero. JSON-suffixed arguments carry JSON strings. Record views return serialized JSON. Epoch timestamps use UTC seconds.

| Method | Purpose |
| --- | --- |
| `offer_service(reference, client, policy_json)` | Provider offers a service agreement. Returns its ID. |
| `accept_service(service_id, policy_hash)` | Designated client accepts the fixed policy before expiration. |
| `schedule_maintenance(service_id, start, end, notice)` | Provider publishes a future interval and returns its index within the period. |
| `file_incident(service_id, reference, start, end, evidence_json)` | Client files a completed interval. Returns the incident ID. |
| `respond(incident_id, evidence_json)` | Provider submits one response during the filing-stage response window. |
| `assess(incident_id)` | Anyone reviews responsibility after a response or its deadline. Returns the provisional verdict. |
| `appeal(incident_id, evidence_json)` | Adversely affected party files one appeal. |
| `reply_appeal(incident_id, evidence_json)` | Other party can reply once before the deadline. |
| `resolve_appeal(incident_id)` | Anyone settles the appeal after the reply or its deadline. Returns credited units. |
| `finalize(incident_id)` | Anyone settles the appropriate expired stage. Returns credited units. |
| `counts()`, `get_service(service_id)`, `get_incident(incident_id)`, `get_period(service_id, period_id)` | Read lifecycle or period accounting records. |
| `credit_balance(service_id, client)` | Read cumulative units as a decimal string. |


See `verification/sla_proof_schema.json` for exact parameter types.
