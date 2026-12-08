import json
from pathlib import Path

class ConversationMemory:
    def __init__(self,path="gromat_memory.json",limit=40):
        self.path=Path(path); self.limit=limit; self.items=self._load()
    def _load(self):
        try:
            value=json.loads(self.path.read_text(encoding="utf-8"))
            return value if isinstance(value,list) else []
        except (OSError,ValueError): return []
    def add(self,role,content):
        if role not in {"user","assistant"} or not content.strip(): return
        self.items.append({"role":role,"content":content.strip()}); self.items=self.items[-self.limit:]
        self.path.write_text(json.dumps(self.items,ensure_ascii=False,indent=2),encoding="utf-8")
    def clear(self):
        self.items=[]; self.path.write_text("[]",encoding="utf-8")
