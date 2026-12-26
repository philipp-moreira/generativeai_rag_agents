from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",  # obrigatório apenas pela biblioteca, valor livre
)

response = client.chat.completions.create(
    model="qwen2.5:3b",
    messages=[{"role": "user", "content": "Explique o que é RAG em 3 linhas."}],
)

print(response.choices[0].message.content)
