from pathlib import Path

class LocalModel:
    def __init__(self,model_path="",context_size=2048):
        self.model=None; self.error=None
        if not model_path: return
        path=Path(model_path).expanduser()
        if not path.is_file(): self.error=f"Model file not found: {path}"; return
        try:
            from llama_cpp import Llama
            self.model=Llama(model_path=str(path),n_ctx=context_size,verbose=False)
        except ImportError: self.error="Install optional dependency llama-cpp-python to run GGUF models."
        except Exception as exc: self.error=f"Could not load local model: {exc}"
    @property
    def available(self): return self.model is not None
    def reply(self,prompt,history=None,settings=None):
        if not self.model: raise RuntimeError(self.error or "No local model configured.")
        settings=settings or type("Settings",(),{"mode":"universal","tone":"friendly","humor":35,"response_length":"balanced"})()
        system=("You are Gromat, a helpful AI assistant. Reply in the user's language. "
                f"Conversation mode: {settings.mode}. Tone: {settings.tone}. "
                f"Humor level: {settings.humor}/100. Response detail: {settings.response_length}. "
                "Be accurate, explain uncertainty, and do not claim to have abilities you lack.")
        messages=[{"role":"system","content":system}]
        messages.extend((history or [])[-12:]); messages.append({"role":"user","content":prompt})
        tokens={"short":256,"balanced":512,"detailed":900}.get(settings.response_length,512)
        result=self.model.create_chat_completion(messages=messages,max_tokens=tokens,temperature=0.7)
        return result["choices"][0]["message"]["content"].strip()
