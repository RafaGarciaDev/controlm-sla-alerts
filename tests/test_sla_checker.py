import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../src"))
from sla_checker import check_sla, load_config

RULES = [
    {"job_id": "J1", "name": "JOB_A", "max_duration_min": 10, "criticality": "HIGH"},
    {"job_id": "J2", "name": "JOB_B", "max_duration_min": 5, "criticality": "CRITICAL"},
    {"job_id": "J3", "name": "JOB_C", "max_duration_min": 30, "criticality": "MEDIUM"},
]

EXECUTIONS = [
    {"job_id": "J1", "status": "Ended OK", "duration_min": 8},
    {"job_id": "J2", "status": "Ended Not OK", "duration_min": 3},
    {"job_id": "J3", "status": "Ended OK", "duration_min": 40},
]

def test_no_violation_for_ok_job():
    violations = check_sla(RULES, EXECUTIONS)
    ids = [v["job_id"] for v in violations]
    assert "J1" not in ids

def test_violation_for_failed_job():
    violations = check_sla(RULES, EXECUTIONS)
    ids = [v["job_id"] for v in violations]
    assert "J2" in ids

def test_violation_for_exceeded_duration():
    violations = check_sla(RULES, EXECUTIONS)
    ids = [v["job_id"] for v in violations]
    assert "J3" in ids

def test_total_violations():
    violations = check_sla(RULES, EXECUTIONS)
    assert len(violations) == 2

def test_load_config_has_rules():
    config = load_config()
    assert "sla_rules" in config
    assert len(config["sla_rules"]) > 0
