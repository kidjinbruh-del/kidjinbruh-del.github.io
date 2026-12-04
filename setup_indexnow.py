from pathlib import Path
import uuid

ROOT = Path(__file__).resolve().parent
key = uuid.uuid4().hex
name = f"indexnow-{key}.txt"
(ROOT / name).write_text(key, encoding="utf-8")
print(name)
