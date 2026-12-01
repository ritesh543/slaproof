# SLAProof worked example

`scenario.json` supplies the example inputs. Serialize the relevant object or array as a string for each `_json` argument. Use separate Studio test wallets for the participant roles in the workflow.

1. The provider calls `offer_service("storage-demo", client_address, policy_json)`. The client reads the policy hash via `get_service(id)` and calls `accept_service(id, policy_hash)`.
2. For a demo, use a 10-second interval starting at activation. After it ends, the client calls `file_incident(id, "outage", start, end, incident_evidence_json)`.
3. The provider calls `respond(incident_id, provider_response_json)`. Review with `assess(incident_id)`.
4. When the challenge window closes, call `finalize(incident_id)`. A provider-fault determination requests 20 units under the sample policy and credits 13 after the period cap.
