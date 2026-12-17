# SubTrack

SubTrack er en webapplikation, der hjælper brugeren med at holde styr på sine abonnementer, få overblik over sine udgifter og undersøge, hvor mange penge der potentielt kan spares.

Projektet er udviklet som eksamensprojekt på Python-valgfaget på datamatikeruddannelsen.

## Funktionalitet

- Opret, rediger og slet abonnementer.
- Håndter månedlige og årlige betalinger.
- Se samlede månedlige og årlige udgifter.
- Se udgifter fordelt på kategorier.
- Få overblik over kommende betalinger.
- Beregn potentielle besparelser over 1, 3 og 5 år.

Abonnementerne gemmes permanent i en lokal SQLite-database.

## Teknologier

- **Python 3.12** – programmeringssprog.
- **Flask** – REST API til håndtering af abonnementer.
- **Streamlit** – interaktiv brugerflade i Python.
- **SQLite** – simpel datalagring uden en separat databaseserver.
- **httpx** – kommunikation mellem frontend og backend.
- **HTML og CSS** – tilpasning af brugerfladen.
- **uv** – håndtering af dependencies og Python-miljø.
- **Docker og Docker Compose** – nem opstart og distribution.
- **Waitress** – produktionsserver til Flask.
- **Ruff og Pyright** – kodekvalitet og typekontrol.
- **pytest** – automatiserede tests af beregningsfunktioner.

## Installation og opstart

### Med Docker (anbefalet)

Kræver Git, adgang til repositoriet og Docker Compose.

```bash
git clone https://github.com/Jihadassi/SubTrack.git
cd SubTrack
docker compose up --build -d
```

Åbn http://localhost:8501 i browseren.

Stop applikationen med:

```bash
docker compose down
```

Databasen bevares, når containerne stoppes eller fjernes.

### Uden Docker

Kræver uv. Kør kommandoerne fra projektets hovedmappe.

```bash
uv sync --locked
```

Start backend i én terminal:

```bash
uv run python -m backend.main
```

Start frontend i en anden terminal:

```bash
uv run python -m streamlit run frontend/app.py
```

Åbn http://localhost:8501 i browseren.

## Tests

Projektets beregningsfunktioner testes med pytest.

Kør alle tests fra projektets hovedmappe:

```bash
uv run python -m pytest -v
```

Testene kan køres uden at starte applikationen.

## Projektstruktur

```text
SubTrack/
├── backend/
│   ├── calculations.py
│   ├── database.py
│   ├── main.py
│   └── swagger.json
├── frontend/
│   ├── api_client.py
│   ├── app.py
│   ├── components.py
│   ├── forms.py
│   ├── savings.py
│   └── style.css
├── tests/
│   └── test_calculations.py
├── .streamlit/
│   └── config.toml
├── data/
├── .dockerignore
├── .gitignore
├── .python-version
├── Dockerfile
├── docker-compose.yml
├── README.md
├── pyproject.toml
└── uv.lock
```

Projektet følger Separation of Concerns, hvor frontend, API, database og beregninger er opdelt efter deres ansvarsområder. Det gør koden lettere at forstå, vedligeholde og videreudvikle.

SubTrack er beregnet til lokal, personlig brug uden login eller forbindelse til banker. Besparelsesberegneren er en simulation og opsiger ikke abonnementer.

## API-dokumentation

API'et er dokumenteret med Swagger (OpenAPI 3.0.3).

Dokumentationen findes i [backend/swagger.json](backend/swagger.json) og kan åbnes i [Swagger Editor](https://editor.swagger.io/).
