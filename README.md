# meu-agente-claude

Bot do Telegram integrado com a API da Anthropic (Claude), capaz de manter histórico de conversa por usuário e responder em português.

## Funcionalidades

- Conversa com o modelo `claude-sonnet-4-6`
- Histórico de conversa por usuário (mantido em memória)
- Comandos `/start`, `/ajuda` e `/limpar`
- System prompt em português
- Suporte a variáveis de ambiente via arquivo `.env`

## Pré-requisitos

- Python 3.10+
- Conta na [Anthropic](https://console.anthropic.com/) com uma API key
- Um bot do Telegram criado via [@BotFather](https://t.me/BotFather)

## Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/renatoazziz-bra/meu-agente-claude.git
cd meu-agente-claude
```

### 2. Crie e ative um ambiente virtual

```bash
python -m venv .venv
source .venv/bin/activate   # Linux/macOS
.venv\Scripts\activate      # Windows
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure as variáveis de ambiente

Copie o arquivo de exemplo e preencha com suas credenciais:

```bash
cp .env.example .env
```

Edite o arquivo `.env`:

```env
ANTHROPIC_API_KEY=sua_chave_api_anthropic_aqui
TELEGRAM_BOT_TOKEN=seu_token_do_bot_telegram_aqui
```

**Como obter as credenciais:**

- **ANTHROPIC_API_KEY**: acesse [console.anthropic.com](https://console.anthropic.com/), vá em *API Keys* e gere uma nova chave.
- **TELEGRAM_BOT_TOKEN**: abra o Telegram, procure por [@BotFather](https://t.me/BotFather), envie `/newbot` e siga as instruções para obter o token.

## Executando o bot

```bash
python bot_telegram.py
```

O bot ficará ativo e aguardando mensagens. Pressione `Ctrl+C` para encerrar.

## Comandos disponíveis

| Comando   | Descrição                              |
|-----------|----------------------------------------|
| `/start`  | Exibe a mensagem de boas-vindas        |
| `/ajuda`  | Lista todos os comandos disponíveis    |
| `/limpar` | Apaga o histórico da conversa          |

## Estrutura do projeto

```
meu-agente-claude/
├── bot_telegram.py   # Código principal do bot
├── requirements.txt  # Dependências Python
├── .env.example      # Modelo de variáveis de ambiente
└── README.md         # Esta documentação
```

## Observações

- O histórico de conversa é armazenado em memória. Ao reiniciar o bot, todos os históricos são perdidos.
- Cada usuário possui seu próprio histórico isolado, identificado pelo `user_id` do Telegram.
