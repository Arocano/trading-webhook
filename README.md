# Trading Webhook

API con FastAPI para recibir webhooks de trading. Acepta payloads de cualquier tipo (objeto, array o primitivo JSON) sin schema fijo.

## Instalación

```bash
uv sync
```

## Ejecución

```bash
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

- API: http://localhost:8000
- Docs (Swagger): http://localhost:8000/docs
- Health: http://localhost:8000/health

## Endpoints

| Método | Ruta        | Descripción                          |
|--------|-------------|--------------------------------------|
| GET    | /health     | Comprueba que el servicio está activo |
| POST   | /webhook    | Recibe el webhook (cualquier JSON)   |

El endpoint `POST /webhook` acepta cualquier cuerpo JSON válido (objeto, array, string, número, booleano, null). No se valida schema; cuando definas el formato de tus payloads puedes añadir validación o modelos Pydantic.

## Ejemplo

```bash
curl -X POST http://localhost:8000/webhook \
  -H "Content-Type: application/json" \
  -d '{"event": "order.filled", "data": {"id": 123}}'
```

Respuesta: `{"received": true, "payload": {...}}`
