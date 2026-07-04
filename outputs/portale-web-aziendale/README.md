# allora-i-need-to-create-a-2

Portale web aziendale completo con frontend Vue 3 e backend Django REST.

## Cosa include

- Dashboard analytics con eventi, lead e riepiloghi.
- Registrazione utenti con profilo aziendale.
- Pannello admin Django per utenti, contenuti, newsletter, FAQ, case studies e workflow.
- Newsletter con salvataggio iscritti.
- Q&A/FAQ gestibili da admin.
- SEO fields per pagine editoriali.
- Supporto contenuti IT/EN.
- Portfolio progetti e case studies.
- Workflow automation base con task board.
- Seed demo per popolare il progetto rapidamente.

## Struttura

```text
allora-i-need-to-create-a-2/
  backend/    Django + Django REST Framework
  frontend/   Vue 3 + Vite
  docs/       note tecniche e roadmap
```

## Avvio backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_demo
python manage.py runserver
```

Backend: http://127.0.0.1:8000  
Admin: http://127.0.0.1:8000/admin/  
API: http://127.0.0.1:8000/api/

## Avvio frontend

Apri un secondo terminale:

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

Frontend: http://localhost:5173

## GitHub

```bash
git init
git add .
git commit -m "Initial azienda portal"
git branch -M main
git remote add origin https://github.com/TUO-USERNAME/allora-i-need-to-create-a-2.git
git push -u origin main
```

## Note produzione

Prima di pubblicare:

- Cambia `SECRET_KEY`.
- Imposta `DEBUG=False`.
- Configura `ALLOWED_HOSTS` e `CORS_ALLOWED_ORIGINS`.
- Usa PostgreSQL o un database gestito.
- Aggiungi autenticazione token/JWT se vuoi un'area privata reale.
