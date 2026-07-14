import os
from openai import OpenAI
from utils.memory import MemoryManagement
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.environ["HF_TOKEN"],
)

mem = MemoryManagement(system_prompt="You are a helpful assistant.")


def chat(message: str):
    mem.conversation.append({"role": "user", "content": message})

    completion = client.chat.completions.create(
        model="openai/gpt-oss-120b:groq", messages=mem.conversation, temperature=0.2
    )

    assistant_reply = completion.choices[0].message.content
    mem.conversation.append({"role": "assistant", "content": assistant_reply})
    return assistant_reply


if __name__ == "__main__":
    print("Chat started. Type 'quit' to exit.\n")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "quit":
            break
        response = chat(user_input)
        print(f"Assistant: {response}\n")
