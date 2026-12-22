# Daily Stock Analysis — Backend

English-only backend for multi-market stock analysis: FastAPI `/api/v1`, analysis pipeline, notifications, and schedulers. Django core (`django-core/`) fronts the legacy API during migration; Kotlin edge services live under `kotlin-edge/`.

## Quick start

```bash
pip install -r requirements.txt
cp .env.example .env
python main.py --serve-only
```

Django gateway:

```bash
pip install -r django-core/requirements.txt
cd django-core && python manage.py runserver 8001
```

Set `LEGACY_FASTAPI_URL=http://127.0.0.1:8000` so Django proxies `/api/v1` to FastAPI.

## API contract

OpenAPI: `contracts/openapi/dsa-v1.yaml` (tag `api-contract-1.0.0`). Client repos pin `contract-version.txt`.

## License

MIT — see [LICENSE](LICENSE). Derived from [ZhuLinsen/daily_stock_analysis](https://github.com/ZhuLinsen/daily_stock_analysis) (MIT).