import json
import os
import random
import time

import config
from buscar import buscar_mercado_livre
from filtro import filtrar

if config.CANAL == "whatsapp":
    from whatsapp import enviar_texto
    DESTINOS = config.WA_DESTINOS
else:
    from telegram import enviar_texto
    DESTINOS = config.TG_DESTINOS

TERMOS = ["lego", "brick"]
ARQUIVO_POSTADOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "postados.json")


def gerar_link_afiliado(link):
    # TODO: gerar o link de afiliado real (ML_AFILIADO_ID) quando o programa for aprovado.
    # Por enquanto devolve o link comum.
    return link


def carregar_postados():
    try:
        with open(ARQUIVO_POSTADOS, encoding="utf-8") as f:
            return set(json.load(f))
    except (FileNotFoundError, json.JSONDecodeError):
        return set()


def salvar_postados(ids):
    with open(ARQUIVO_POSTADOS, "w", encoding="utf-8") as f:
        json.dump(sorted(ids), f, ensure_ascii=False, indent=2)


def brl(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def formatar_mensagem(oferta):
    link = gerar_link_afiliado(oferta["link_original"])
    return (
        f"🔥 {oferta['titulo']}\n"
        f"De: {brl(oferta['preco_original'])}\n"
        f"Por: {brl(oferta['preco'])}\n"
        f"Desconto: {oferta['desconto']:.0f}% OFF\n"
        f"🔗 {link}\n"
        f"ℹ️ Este link pode ser de afiliado."
    )


def main():
    postados = carregar_postados()
    novos = set()

    for termo in TERMOS:
        try:
            ofertas = buscar_mercado_livre(termo)
        except Exception as e:
            print(f"[erro] busca '{termo}' falhou: {e}")
            continue

        boas = filtrar(ofertas, config.DESCONTO_MINIMO, postados | novos)
        print(f"[{termo}] {len(ofertas)} resultados, {len(boas)} ofertas novas")

        for oferta in boas:
            texto = formatar_mensagem(oferta)
            if config.DRY_RUN:
                print("-" * 40 + "\n" + texto + "\n")
                continue

            enviado = False
            for destino in DESTINOS:
                try:
                    enviar_texto(destino, texto)
                    enviado = True
                except Exception as e:
                    print(f"[erro] envio para {destino} falhou: {e}")
                time.sleep(random.uniform(20, 60))
            if enviado:
                novos.add(oferta["id"])

    if novos:
        salvar_postados(postados | novos)


if __name__ == "__main__":
    main()
