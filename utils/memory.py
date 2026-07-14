class MemoryManagement:
    def __init__(self, system_prompt: str = "", context_length: int = 20) -> None:
        self.conversation = []
        if system_prompt:
            self.conversation.append({"role": "system", "content": system_prompt})
        self.context_length = context_length

    def store_message(self, message: dict[str, str]):
        self.conversation.append(message)
