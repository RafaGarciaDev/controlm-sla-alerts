import json
import os

CONFIG_PATH = os.path.join(os.path.dirname(__file__), "../mock_data/sla_config.json")

def load_config() -> dict:
    with open(CONFIG_PATH, "r") as f:
        return json.load(f)

def check_sla(rules: list, executions: list) -> list:
    """Cruza execuções com regras de SLA e retorna violações."""
    violations = []
    exec_map = {e["job_id"]: e for e in executions}

    for rule in rules:
        jid = rule["job_id"]
        exec_data = exec_map.get(jid)
        if not exec_data:
            continue

        violated = False
        reason = []

        if exec_data["status"] == "Ended Not OK":
            violated = True
            reason.append("Job terminou com falha")

        if exec_data.get("duration_min") and exec_data["duration_min"] > rule["max_duration_min"]:
            violated = True
            reason.append(f"Duração {exec_data['duration_min']}min excedeu SLA de {rule['max_duration_min']}min")

        if violated:
            violations.append({
                "job_id": jid,
                "name": rule["name"],
                "criticality": rule["criticality"],
                "reasons": reason
            })

    return violations

def run():
    config = load_config()
    violations = check_sla(config["sla_rules"], config["executions"])

    if not violations:
        print("✅ Todos os jobs dentro do SLA.")
        return []

    print(f"🚨 {len(violations)} violação(ões) de SLA detectada(s):")
    for v in violations:
        print(f"  [{v['criticality']}] {v['name']} — {', '.join(v['reasons'])}")

    return violations

if __name__ == "__main__":
    run()
