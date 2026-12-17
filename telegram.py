"""Envio via Telegram Bot API (oficial).

Bots nao conseguem criar grupos: crie o grupo no Telegram, adicione o bot
como administrador e coloque o ID do chat em TG_DESTINOS (ex.: -1001234567890
ou @nome_do_canal).
"""
import requests

import config

TG_URL = "https://api.telegram.org/bot{token}/sendMessage"


def enviar_texto(destino, texto):
    resp = requests.post(
        TG_URL.format(token=config.TG_BOT_TOKEN),
        json={"chat_id": destino, "text": texto, "disable_web_page_preview": False},
        timeout=20,
    )
    resp.raise_for_status()
    return resp.json()
