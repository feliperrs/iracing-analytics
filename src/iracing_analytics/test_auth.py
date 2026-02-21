import os
from dotenv import load_dotenv
from iracing_analytics import IRacingOAuthClient, Config

load_dotenv()  # Carrega variáveis do .env

# O Config do irplc já lê do .env, mas vamos passar explicitamente
config = Config()
client = IRacingOAuthClient(
    client_id=config.client_id,
    client_secret=config.client_secret,
    username=config.username,
    password=config.password,
    request_timeout=config.request_timeout,
    token_refresh_buffer_seconds=config.token_refresh_buffer_seconds,
    log_level=config.log_level,
    log_format=config.log_format,
    ir_env=config.ir_env
)

if client.authenticate():
    print("✅ Autenticação bem-sucedida!")
    print(f"Token expira em: {client.token_expires_at}")
else:
    print("❌ Falha na autenticação")