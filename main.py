import ollama

response = ollama.chat(
    model='mistral:7b',
    messages=[
        {
            'role': 'user',
            'content': 'Hello!',
        },
    ],
)

print(response['message']['content'])