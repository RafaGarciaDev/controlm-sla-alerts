# ⏱️ Control-M SLA Alert System

Monitora SLAs de jobs críticos do Control-M e dispara alertas automáticos via e-mail/Teams.

## 🚀 Visão Geral
Lê jobs do Control-M (simulados via mock), calcula se estão dentro do SLA definido, armazena histórico no PostgreSQL (Supabase) e notifica responsáveis automaticamente via Cron no Linux.

## 🛠️ Stack
- **Python 3.11** — lógica de negócio e alertas
- **Shell Script** — agendamento e automação
- **PostgreSQL** — histórico de SLA
- **Docker + Docker Compose** — infraestrutura
- **Cron (Linux)** — agendamento automático

## 📁 Estrutura
```
controlm-sla-alerts/
├── src/
│   ├── sla_checker.py     # Verifica SLA dos jobs
│   ├── notifier.py        # Envia alertas
│   └── db.py              # Banco de dados
├── mock_data/
│   └── sla_config.json    # Configuração de SLAs por job
├── scripts/
│   └── run_check.sh       # Script Shell para Cron
├── tests/
│   └── test_sla_checker.py
├── docker-compose.yml
├── .env.example
└── requirements.txt
```

## ⚙️ Como Rodar
```bash
git clone https://github.com/RafaGarciaDev/controlm-sla-alerts.git
cd controlm-sla-alerts
cp .env.example .env
docker-compose up -d
python src/sla_checker.py

# Agendar via Cron (a cada 15 min)
# */15 * * * * /bin/bash /path/to/scripts/run_check.sh
```

## 🧪 Testes
```bash
pytest tests/ -v
```
