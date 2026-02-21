# MEI Fiscal - Sistema de Controle Financeiro

Sistema completo para controle financeiro e fiscal de Microempreendedores Individuais (MEI).

## 🚀 Tecnologias

- **Backend:** Python 3.11 + FastAPI + SQLAlchemy
- **Frontend:** React 18 + Vite + Tailwind CSS + Recharts
- **Banco:** PostgreSQL 15
- **Containerização:** Docker + Docker Compose

## 📋 Instalação Rápida

```bash
# 1. Clone o repositório
git clone https://github.com/seu-usuario/mei-fiscal.git
cd mei-fiscal

# 2. Configure o ambiente
cp .env.example .env
# Edite o .env com suas configurações

# 3. Inicie o sistema
docker-compose up -d

# 4. Acesse
# Frontend: http://localhost:3000
# API: http://localhost:8000
# Docs: http://localhost:8000/docs
🛠️ Comandos Úteis
bash
Copy
make up      # Sobe a aplicação
make down    # Derruba a aplicação
make logs    # Ver logs
make backup  # Backup do banco
🌐 Deploy em Produção
bash
Copy
# VPS Ubuntu/Debian
./deploy.sh production
📦 Funcionalidades
✅ Controle de receitas e despesas
✅ Cálculo automático de deduções fiscais
✅ Dashboard com gráficos
✅ Relatórios PDF e Excel
✅ Exportação para IRPF
✅ Multiusuário (preparado para SaaS)