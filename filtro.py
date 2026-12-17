"""Calculo de desconto e filtragem de ofertas."""


def calcular_desconto(oferta):
    """Retorna o desconto percentual (0 se nao houver preco original maior)."""
    original = oferta.get("preco_original") or 0
    atual = oferta.get("preco") or 0
    if original <= 0 or atual >= original:
        return 0.0
    return (original - atual) / original * 100


def filtrar(ofertas, desconto_minimo, ja_postados):
    ja_postados = set(ja_postados)
    resultado = []
    for oferta in ofertas:
        if oferta["id"] in ja_postados:
            continue
        desconto = calcular_desconto(oferta)
        if desconto >= desconto_minimo:
            resultado.append({**oferta, "desconto": desconto})
    return resultado
