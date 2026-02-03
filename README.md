хочу сделать пет проект который будет помогать решать и объяснять литкод задачи. Название задачи дает юзер или вводит текст задачи. на выходе получает супер детальное объяснение по заранее заданному промпту.

Frontend (Web)
   ↓
Backend API (Flask / FastAPI)
   ↓
Prompt Engine (шаблон + валидация)
   ↓
LLM (OpenAI / local later)
   ↓
Post-processing (форматирование, секции)
   ↓
Response

leetcode_explainer/
│
├── app/
│   ├── main.py              # FastAPI entrypoint
│   ├── config.py            # env, settings
│   │
│   ├── api/
│   │   └── explain.py       # /explain endpoint
│   │
│   ├── services/
│   │   ├── prompt_builder.py    # формирование промпта
│   │   ├── llm_client.py        # OpenAI wrapper
│   │   └── formatter.py         # markdown / sections
│   │
│   ├── models/
│   │   └── solution.py      # SQLAlchemy models
│   │
│   ├── schemas/
│   │   └── explain.py       # Pydantic schemas
│   │
│   ├── templates/
│   │   └── index.html       # UI
│   │
│   └── static/
│       └── styles.css
│
├── tests/
│   └── test_explain.py
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md

### **infra**

- **Docker**
- **docker-compose**
- **.env**
- **GitHub**

### **Backend**

- **Python 3.11**
- **FastAPI** — API + Swagger
- **Pydantic** — валидация входных данных
- **Uvicorn** — ASGI сервер
- **OpenAI API** (или другой LLM)
- **PostgreSQL** — хранение задач и ответов
- **SQLAlchemy** — ORM
- **Alembic** — миграции