import json, logging
from datetime import datetime, timezone
from time import perf_counter
from flask import request, g

class JsonFormatter(logging.Formatter):
    def format(self, record):
        data = {"timestamp": datetime.now(timezone.utc).isoformat(), "level": record.levelname, "message": record.getMessage()}
        data.update(getattr(record, "details", {}))
        if record.exc_info: data["traceback"] = self.formatException(record.exc_info)
        return json.dumps(data, ensure_ascii=False)

def setup_json_logging(app):
    logger = logging.getLogger("repair_service_json")
    logger.setLevel(logging.INFO)
    logger.propagate = False
    if not logger.handlers:
        handler = logging.FileHandler("app_events.jsonl", encoding="utf-8")
        handler.setFormatter(JsonFormatter())
        logger.addHandler(handler)
    @app.before_request
    def log_start():
        g.request_started = perf_counter()
    @app.after_request
    def log_response(response):
        duration = round((perf_counter() - g.request_started) * 1000, 2) if hasattr(g, "request_started") else None
        logger.info("http_request", extra={"details": {"method": request.method, "path": request.path, "client_ip": request.remote_addr, "status": response.status_code, "duration_ms": duration}})
        return response
    @app.teardown_request
    def log_error(error):
        if error is not None:
            logger.error("request_exception", exc_info=(type(error), error, error.__traceback__), extra={"details": {"method": request.method, "path": request.path, "client_ip": request.remote_addr}})
