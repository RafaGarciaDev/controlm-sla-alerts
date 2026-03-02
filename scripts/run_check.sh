#!/bin/bash
# run_check.sh — Agendado via Cron para verificar SLA dos jobs Control-M
# Exemplo de uso no crontab: */15 * * * * /bin/bash /opt/controlm-sla-alerts/scripts/run_check.sh

set -e

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LOG_FILE="/var/log/controlm_sla_check.log"
TIMESTAMP=$(date '+%Y-%m-%d %H:%M:%S')

echo "[$TIMESTAMP] Iniciando verificação de SLA..." | tee -a "$LOG_FILE"

cd "$PROJECT_DIR"

if [ -f ".env" ]; then
  export $(grep -v '^#' .env | xargs)
fi

python3 src/sla_checker.py >> "$LOG_FILE" 2>&1

EXIT_CODE=$?
if [ $EXIT_CODE -ne 0 ]; then
  echo "[$TIMESTAMP] ❌ Erro na verificação de SLA. Código: $EXIT_CODE" | tee -a "$LOG_FILE"
  exit $EXIT_CODE
fi

echo "[$TIMESTAMP] ✅ Verificação de SLA concluída." | tee -a "$LOG_FILE"
