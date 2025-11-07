# Docker Python + PostgreSQL Setup

En Docker-konfiguration med Python och PostgreSQL.

## Snabbstart

1. **Kopiera environment-filen:**
   ```bash
   cp .env.example .env
   ```

2. **Redigera .env-filen** (valfritt) för att ändra databasinställningar.

3. **Starta containrarna:**
   ```bash
   docker-compose up --build
   ```

4. **För att köra i bakgrunden:**
   ```bash
   docker-compose up -d
   ```

## Struktur

- `docker-compose.yml` - Definierar Python och PostgreSQL services
- `Dockerfile` - Python container konfiguration
- `requirements.txt` - Python dependencies
- `app.py` - Exempel Python applikation som testar PostgreSQL-anslutningen
- `.env.example` - Mall för environment variabler

## Användning

### Starta services
```bash
docker-compose up
```

### Stoppa services
```bash
docker-compose down
```

### Stoppa och ta bort volumes (raderar databasdata)
```bash
docker-compose down -v
```

### Visa logs
```bash
docker-compose logs -f
```

### Köra Python-kommandon i containern
```bash
docker-compose exec python_app python -c "print('Hello from container')"
```

### Ansluta till PostgreSQL
```bash
docker-compose exec postgres psql -U postgres -d mydb
```

## Miljövariabler

Skapa en `.env`-fil baserat på `.env.example` för att konfigurera:
- `POSTGRES_USER` - PostgreSQL användarnamn (default: postgres)
- `POSTGRES_PASSWORD` - PostgreSQL lösenord (default: postgres)
- `POSTGRES_DB` - Databasnamn (default: mydb)
- `POSTGRES_PORT` - Port för PostgreSQL (default: 5432)

## Säkerhet

⚠️ **Viktigt:** Ändra standardlösenordet i produktionsmiljöer! Använd starka lösenord och hantera `.env`-filen säkert.

