"""Busca de ofertas via API oficial do Mercado Livre (site MLB).

TODO: integracao com a Shopee. Depende das credenciais do programa de
afiliados, que ainda nao foram aprovadas. Nao usar scraping.
"""
import requests

import config

ML_SEARCH_URL = "https://api.mercadolibre.com/sites/MLB/search"


_token_cache = {}


def obter_token():
    """Gera um token do app (client_credentials) a cada execucao; senao usa o fixo."""
    if "t" in _token_cache:
        return _token_cache["t"]
    if config.ML_CLIENT_ID and config.ML_CLIENT_SECRET:
        resp = requests.post(
            "https://api.mercadolibre.com/oauth/token",
            data={
                "grant_type": "client_credentials",
                "client_id": config.ML_CLIENT_ID,
                "client_secret": config.ML_CLIENT_SECRET,
            },
            timeout=20,
        )
        resp.raise_for_status()
        _token_cache["t"] = resp.json()["access_token"]
    else:
        _token_cache["t"] = config.ML_ACCESS_TOKEN
    return _token_cache["t"]


def buscar_mercado_livre(termo, limite=20):
    headers = {}
    token = obter_token()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    resp = requests.get(
        ML_SEARCH_URL,
        params={"q": termo, "limit": limite},
        headers=headers,
        timeout=20,
    )
    resp.raise_for_status()

    ofertas = []
    for item in resp.json().get("results", []):
        preco = item.get("price")
        if preco is None:
            continue
        ofertas.append(
            {
                "id": item["id"],
                "titulo": item.get("title", ""),
                "preco": preco,
                "preco_original": item.get("original_price") or preco,
                "link_original": item.get("permalink", ""),
            }
        )
    return ofertas


def buscar_shopee(termo, limite=20):
    # TODO: implementar quando as credenciais de afiliado da Shopee forem aprovadas.
    return []
