# IQ-BOT (PoC) - Demo mode
Projeto pronto para deploy no Render (modo DEMO).

**Aviso:** use apenas em conta DEMO. Automação em conta real pode violar termos do serviço.

## Estrutura
- backend/: FastAPI app (conector demo + estratégia + simulador)
- frontend/: React dashboard (simples)
- docker-compose.yml
- README.md

## Como usar no Render
1. Faça push deste repositório para o GitHub.
2. No Render, crie um novo Web Service apontando para o repositório `iq-bot`.
3. Configure as variáveis de ambiente (opcionais):
   - DATABASE_URL (opcional, o serviço usará SQLite por padrão no PoC)
4. Deploy.

## Rodando localmente (opcional)
- Backend:
  ```
  cd backend
  pip install -r requirements.txt
  uvicorn app.main:app --host 0.0.0.0 --port 8000
  ```
- Frontend:
  ```
  cd frontend
  npm install
  npm start
  ```
