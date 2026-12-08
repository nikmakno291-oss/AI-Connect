from .memory import ConversationMemory
from .model import LocalModel
from .settings import GromatSettings

class Gromat:
    def __init__(self,settings=None,memory=None):
        self.settings=settings or GromatSettings.load(); self.memory=memory or ConversationMemory()
        self.model=LocalModel(self.settings.model_path) if self.settings.model_path else None
    def chat(self,message):
        text=message.strip()
        if not text: return "Напиши сообщение — я на связи."
        low=text.casefold()
        if any(x in low for x in ("как тебя зовут","твое имя","твоё имя","кто ты")):
            answer="Меня зовут Gromat. Я локальный ИИ-проект, который развивается прямо здесь."
        elif self.model and self.model.available:
            answer=self.model.reply(text,self.memory.items if self.settings.memory_enabled else [],self.settings)
        elif low in {"привет","здравствуй","здравствуйте","хай","hello","hi"}:
            answer="Привет! Я Gromat. Подключи совместимую локальную GGUF-модель в настройках, чтобы включить полноценную генерацию ответов."
        else:
            answer="Я Gromat. Сейчас работает базовое ядро; полноценная генерация требует отдельно загруженной локальной GGUF-модели. Внешний API не обязателен."
        if self.settings.memory_enabled:
            self.memory.add("user",text); self.memory.add("assistant",answer)
        return answer
