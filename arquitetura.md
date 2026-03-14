## Arquitetura do Projeto

```text
Plailist/
│── backend/
│   │── app/
│   │   │── api/
│   │   │   │── routes/
│   │   │   │   │── auth.py
│   │   │   │   │── spotify.py
│   │   │   │   │── playlist.py
│   │   │   │   │── filter.py
│   │   │   │
│   │   │   │── deps.py
│   │   │
│   │   │── core/
│   │   │   │── config.py
│   │   │   │── security.py
│   │   │
│   │   │── services/
│   │   │   │── spotify_service.py
│   │   │   │── selenium_service.py
│   │   │   │── gemini_service.py
│   │   │   │── filter_service.py
│   │   │
│   │   │── models/
│   │   │   │── user.py
│   │   │   │── playlist.py
│   │   │
│   │   │── schemas/
│   │   │   │── user_schema.py
│   │   │   │── playlist_schema.py
│   │   │   │── auth_schema.py
│   │   │
│   │   │── db/
│   │   │   │── database.py
│   │   │   │── base.py
│   │   │
│   │   │── repositories/
│   │   │   │── user_repository.py
│   │   │   │── playlist_repository.py
│   │   │
│   │   │── utils/
│   │   │   │── helpers.py
│   │   │
│   │   │── main.py
│   │
│   │── alembic/
│   │── tests/
│   │── requirements.txt
│   │── .env
│
│── frontend/
│   │── src/
│   │   │── app/
│   │   │   │── login/
│   │   │   │   │── page.tsx
│   │   │   │── dashboard/
│   │   │   │   │── page.tsx
│   │   │   │── page.tsx
│   │   │
│   │   │── components/
│   │   │   │── LoginButton.tsx
│   │   │   │── PlaylistCard.tsx
│   │   │   │── PromptFilter.tsx
│   │   │
│   │   │── services/
│   │   │   │── api.ts
│   │   │   │── auth.ts
│   │   │   │── spotify.ts
│   │   │
│   │   │── hooks/
│   │   │   │── useAuth.ts
│   │   │
│   │   │── context/
│   │   │   │── AuthContext.tsx
│   │   │
│   │   │── types/
│   │   │
│   │   │── utils/
│   │
│   │── public/
│   │── package.json
│   │── .env.local
│
│── docs/
│── README.md
│── .gitignore
```
