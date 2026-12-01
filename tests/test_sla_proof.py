import json

import pytest

from conftest import START, address_hex


EVIDENCE = '["Incident report confirms a provider storage outage caused the interruption."]'
RESPONSE = '["The provider acknowledges the incident report."]'


def config(**updates):
    return json.dumps({
        "title": "Managed storage", "unit": "service-credit", "accept_seconds": 120,
        "period_seconds": 600, "filing_seconds": 180, "notice_seconds": 60,
        "response_seconds": 60, "review_seconds": 60, "challenge_seconds": 60,
        "grace_seconds": 10, "credit_per_minute": 120, "period_cap": 200,
        "maintenance_cap_seconds": 120,
        **updates,
    })


@pytest.fixture
def service(deploy, direct_vm, direct_bob):
    contract = deploy("sla_proof")
    assert contract.offer_service("managed", address_hex(direct_bob), config()) == 0
    policy_hash = json.loads(contract.get_service(0))["policy_hash"]
    with direct_vm.prank(direct_bob):
        contract.accept_service(0, policy_hash)
    return contract


def file(contract, vm, client, reference, start, end):
    with vm.prank(client):
        return contract.file_incident(0, reference, START + start, START + end, EVIDENCE)


def incident(contract, incident_id):
    return json.loads(contract.get_incident(incident_id))


def test_scheduled_window_and_grace_reduce_billable_duration(service, direct_vm, direct_bob, warp):
    service.schedule_maintenance(0, START + 120, START + 150, "Published fiber upgrade")
    warp(START + 220)
    iid = file(service, direct_vm, direct_bob, "first", 100, 220)
    data = incident(service, iid)
    assert data["maintenance_seconds"] == 30
    assert data["billable_seconds"] == 80
    with pytest.raises(Exception, match="response window"):
        service.assess(iid)


def test_maintenance_notice_cap_and_billing_period_boundaries(service, direct_vm, direct_bob):
    with pytest.raises(Exception, match="notice is too late"):
        service.schedule_maintenance(0, START + 59, START + 80, "Too soon")
    service.schedule_maintenance(0, START + 60, START + 160, "Scheduled")
    with pytest.raises(Exception, match="overlaps"):
        service.schedule_maintenance(0, START + 150, START + 170, "Overlap")
    with pytest.raises(Exception, match="maintenance cap"):
        service.schedule_maintenance(0, START + 160, START + 181, "Beyond the cap")
    with pytest.raises(Exception, match="billing boundary"):
        file(service, direct_vm, direct_bob, "crossing", 590, 610)


def test_multiple_awards_respect_period_cap_and_reject_overlap(service, direct_vm, direct_bob, warp, model):
    warp(START + 260)
    first = file(service, direct_vm, direct_bob, "first", 100, 190)
    with pytest.raises(Exception, match="overlaps"):
        file(service, direct_vm, direct_bob, "duplicate-window", 180, 225)
    second = file(service, direct_vm, direct_bob, "second", 190, 260)
    model("SLAPROOF", ("PROVIDER", 0))
    for iid in (first, second):
        service.respond(iid, RESPONSE)
        assert service.assess(iid) == "PROVIDER"
    warp(START + 320)
    assert service.finalize(first) == 160
    assert service.finalize(second) == 40
    assert json.loads(service.get_period(0, 0))["credited"] == 200
    assert service.credit_balance(0, address_hex(direct_bob)) == "200"
    with pytest.raises(Exception, match="already settled"):
        service.finalize(first)


def test_appeal_cites_new_evidence_and_reverses_credit(
    service, direct_vm, direct_bob, direct_charlie, warp, model
):
    warp(START + 200)
    iid = file(service, direct_vm, direct_bob, "first", 100, 200)
    service.respond(iid, RESPONSE)
    model("SLAPROOF", ("PROVIDER", 0))
    service.assess(iid)
    service.appeal(iid, '["Router logs prove customer equipment caused the outage."]')
    with direct_vm.prank(direct_charlie), pytest.raises(Exception, match="responding party"):
        service.reply_appeal(iid, RESPONSE)
    with pytest.raises(Exception, match="reply window"):
        service.resolve_appeal(iid)
    with direct_vm.prank(direct_bob):
        service.reply_appeal(iid, '["We received the logs."]')
    model("SLAPROOF", ("EXCLUDED", 2))
    assert service.resolve_appeal(iid) == 0
    assert direct_vm.run_validator()
    assert not direct_vm.run_validator(leader_result='[{"line":0,"verdict":"PROVIDER"}]')
    assert incident(service, iid)["phase"] == "REJECTED"


def test_no_billable_downtime_skips_model(service, direct_vm, direct_bob, warp):
    service.schedule_maintenance(0, START + 100, START + 200, "Upgrade")
    warp(START + 210)
    iid = file(service, direct_vm, direct_bob, "maintained", 100, 210)
    assert incident(service, iid)["settlement"]["reason"] == "no_billable_downtime"
    assert service.credit_balance(0, address_hex(direct_bob)) == "0"


def test_appeal_timeout_preserves_provisional_result(service, direct_vm, direct_bob, warp, model):
    warp(START + 200)
    iid = file(service, direct_vm, direct_bob, "first", 100, 200)
    service.respond(iid, RESPONSE)
    model("SLAPROOF", ("PROVIDER", 0))
    service.assess(iid)
    service.appeal(iid, '["New telemetry is not conclusive."]')
    boundary = incident(service, iid)["appeal"]["resolve_by"]
    warp(boundary - 1)
    with pytest.raises(Exception, match="resolution window"):
        service.finalize(iid)
    warp(boundary)
    assert service.finalize(iid) == 180
    assert incident(service, iid)["settlement"]["reason"] == "appeal_expired"


def test_unreviewed_case_expires_at_boundary(service, direct_vm, direct_bob, warp):
    warp(START + 200)
    iid = file(service, direct_vm, direct_bob, "first", 100, 200)
    warp(START + 320)
    assert service.finalize(iid) == 0
    assert incident(service, iid)["settlement"]["reason"] == "review_expired"
