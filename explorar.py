import requests

# --- Banco Central: IPCA mensal ---

url_bcb = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.433/dados/ultimos/5?formato=json"

r = requests.get(url_bcb)
print("StatusBCB:", r.status_code)
dados_bcb = r.json()
print("Tipo:", type(dados_bcb), "| Itens:", len(dados_bcb))
print("Primeiro item:", dados_bcb[0])

print("-" * 60)

# --- IBGE: Taxa de desemprego ---

url_ibge = "https://apisidra.ibge.gov.br/values/t/6381/n1/all/v/4099/p/last%203"

r = requests.get(url_ibge)
print("Status IBGE:", r.status_code)
dados_ibge = r.json()
print("Tipo:", type(dados_ibge), "| Itens:", len(dados_ibge))
print("Primeiro item:", dados_ibge[0])
print("Segundo item:", dados_ibge[1])