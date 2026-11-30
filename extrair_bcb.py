import requests

from bronze import salvar_bronze

URL_SGS = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados"


def extrair_serie(codigo: int, data_inicial: str) -> list:
    """Baixa uma série do Banco Central a partir de data_inicial (dd/mm/aaaa)."""
    params = {"formato": "json", "dataInicial": data_inicial}
    resposta = requests.get(URL_SGS.format(codigo=codigo), params=params, timeout=60)
    resposta.raise_for_status()
    return resposta.json()


if __name__ == "__main__":
    # IPCA
    dados = extrair_serie(433, "01/01/2020")
    caminho = salvar_bronze("sgs", "ipca_mensal", dados)
    print(f"{len(dados)} registros salvos em {caminho}")

    # Selic
    dados = extrair_serie(4189, "01/01/2020")
    caminho = salvar_bronze("sgs", "selic_anualizada", dados)
    print(f"{len(dados)} registros salvos em {caminho}")