import requests

from bronze import salvar_bronze

URL_SIDRA = "https://apisidra.ibge.gov.br/values"


def montar_url(tabela: int, variavel: int, periodo: str = "all", nivel: str = "n1/all") -> str:
    """Ex.: https://apisidra.ibge.gov.br/values/t/6381/n1/all/v/4099/p/all"""
    return f"{URL_SIDRA}/t/{tabela}/{nivel}/v/{variavel}/p/{periodo}"


def extrair_tabela(tabela: int, variavel: int) -> list:
    """Baixa a série inteira de uma variável do SIDRA (a 1ª linha da resposta é o cabeçalho)."""
    resposta = requests.get(montar_url(tabela, variavel), timeout=60)
    resposta.raise_for_status()
    return resposta.json()


if __name__ == "__main__":
    # Taxa de desocupação - PNAD Contínua
    dados = extrair_tabela(6381, 4099)
    caminho = salvar_bronze("sidra", "taxa_desocupacao", dados)
    print(f"{len(dados)} registros salvos em {caminho}")

    # Rendimento médio real - PNAD Contínua
    dados = extrair_tabela(6390, 5933)
    caminho = salvar_bronze("sidra", "rendimento_medio_real", dados)
    print(f"{len(dados)} registros salvos em {caminho}")