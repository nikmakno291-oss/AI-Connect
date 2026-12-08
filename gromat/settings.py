from dataclasses import asdict, dataclass
import json
from pathlib import Path

@dataclass
class GromatSettings:
    mode: str = "universal"
    tone: str = "friendly"
    humor: int = 35
    response_length: str = "balanced"
    memory_enabled: bool = True
    model_path: str = ""

    @classmethod
    def load(cls, path="gromat_settings.json"):
        try:
            data=json.loads(Path(path).read_text(encoding="utf-8"))
            return cls(**{k:v for k,v in data.items() if k in cls.__dataclass_fields__})
        except (OSError, ValueError, TypeError):
            return cls()

    def save(self, path="gromat_settings.json"):
        Path(path).write_text(json.dumps(asdict(self),ensure_ascii=False,indent=2),encoding="utf-8")
