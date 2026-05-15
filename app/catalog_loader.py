import json
from pathlib import Path


def load_catalog(path: str | Path | None = None):
    root = Path(__file__).resolve().parent.parent
    if path is None:
        path = root / "data" / "shl_product_catalog.json"
    else:
        path = Path(path)
        if not path.is_absolute():
            path = root / path

    try:
        with path.open("r", encoding="utf-8") as f:
            catalog = json.load(f)
    except FileNotFoundError as exc:
        raise FileNotFoundError(f"Catalog file not found: {path}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(
            f"Unable to parse JSON catalog at {path}: {exc.msg} (line {exc.lineno}, column {exc.colno})"
        ) from exc

    return catalog