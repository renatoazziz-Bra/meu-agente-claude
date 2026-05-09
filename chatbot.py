import anthropic

client = anthropic.Anthropic()
MODEL = "claude-sonnet-4-6"  # substituto do claude-3-5-sonnet-20241022 (descontinuado em out/2025)


def run_chatbot():
    print("Agente Claude iniciado. Digite 'sair' para encerrar.\n")
    messages = []

    while True:
        user_input = input("Você: ").strip()
        if not user_input:
            continue
        if user_input.lower() in ("sair", "exit", "quit"):
            print("Encerrando. Até logo!")
            break

        messages.append({"role": "user", "content": user_input})

        response = client.messages.create(
            model=MODEL,
            max_tokens=8096,
            system="Você é um assistente útil e amigável. Responda de forma clara e concisa.",
            messages=messages,
        )

        assistant_text = next(
            (block.text for block in response.content if block.type == "text"), ""
        )
        messages.append({"role": "assistant", "content": assistant_text})

        print(f"\nClaude: {assistant_text}\n")


if __name__ == "__main__":
    run_chatbot()
