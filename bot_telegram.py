import os
import logging
from dotenv import load_dotenv
import anthropic
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

load_dotenv()

ANTHROPIC_API_KEY = os.environ["ANTHROPIC_API_KEY"]
TELEGRAM_BOT_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

SYSTEM_PROMPT = (
    "Você é um assistente virtual útil, simpático e prestativo. "
    "Responda sempre em português do Brasil de forma clara e objetiva."
)

conversation_histories: dict[int, list[dict]] = {}


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    await update.message.reply_text(
        f"Olá, {user.first_name}! 👋\n\n"
        "Sou seu assistente pessoal com IA. Pode me fazer qualquer pergunta!\n\n"
        "Use /ajuda para ver os comandos disponíveis."
    )


async def ajuda(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "🤖 *Comandos disponíveis:*\n\n"
        "/start — Inicia o bot e exibe a mensagem de boas-vindas\n"
        "/ajuda — Exibe esta lista de comandos\n"
        "/limpar — Apaga o histórico da conversa\n\n"
        "Você também pode simplesmente enviar uma mensagem e eu responderei!",
        parse_mode="Markdown",
    )


async def limpar(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id
    conversation_histories.pop(user_id, None)
    await update.message.reply_text("✅ Histórico da conversa apagado com sucesso!")


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id
    user_text = update.message.text

    if user_id not in conversation_histories:
        conversation_histories[user_id] = []

    conversation_histories[user_id].append({"role": "user", "content": user_text})

    await update.message.chat.send_action("typing")

    try:
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=2048,
            system=SYSTEM_PROMPT,
            messages=conversation_histories[user_id],
        )
        assistant_text = response.content[0].text
    except Exception as e:
        logger.error("Erro ao chamar a API Anthropic: %s", e)
        await update.message.reply_text(
            "Desculpe, ocorreu um erro ao processar sua mensagem. Tente novamente."
        )
        conversation_histories[user_id].pop()
        return

    conversation_histories[user_id].append({"role": "assistant", "content": assistant_text})

    await update.message.reply_text(assistant_text)


def main() -> None:
    app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("ajuda", ajuda))
    app.add_handler(CommandHandler("limpar", limpar))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    logger.info("Bot iniciado. Aguardando mensagens...")
    app.run_polling()


if __name__ == "__main__":
    main()
