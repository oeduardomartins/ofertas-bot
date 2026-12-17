"""Envio via WhatsApp Cloud API (Graph API v20.0).

NOTA: o envio para GRUPOS ainda nao foi confirmado na API oficial. Por isso
o destino e configuravel em WA_DESTINOS (numeros individuais por enquanto).
So troque para IDs de grupo depois de confirmar na documentacao oficial.
"""
import requests

import config

GRAPH_URL = "https://graph.facebook.com/v20.0/{phone_number_id}/messages"


def enviar_texto(destino, texto):
    resp = requests.post(
        GRAPH_URL.format(phone_number_id=config.WA_PHONE_NUMBER_ID),
        headers={
            "Authorization": f"Bearer {config.WA_TOKEN}",
            "Content-Type": "application/json",
        },
        json={
            "messaging_product": "whatsapp",
            "to": destino,
            "type": "text",
            "text": {"body": texto, "preview_url": True},
        },
        timeout=20,
    )
    resp.raise_for_status()
    return resp.json()
