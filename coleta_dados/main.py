import requests
import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta


# -> Coleta os top 10 market caps do Yahoo Finance
url = "https://query1.finance.yahoo.com/v1/finance/screener/predefined/saved"
params = {
    "scrIds": "largest_market_cap",
    "count": 10
}
headers = {"User-Agent": "Mozilla/5.0"}

response = requests.get(url, params=params, headers=headers)
data = response.json()

def format_market_cap(market_cap: int) -> str:
    """Função para formatar os valores de Market Cap"""
    
    if market_cap >= 1e12:
        market_cap_str = f"{market_cap/1e12:.2f}T"
    elif market_cap >= 1e9:
        market_cap_str = f"{market_cap/1e9:.2f}B"
    elif market_cap >=1e6:
        market_cap_str = f"{market_cap/1e6:.2f}M"
    else:
        market_cap_str = f"{market_cap:,}"
    
    return market_cap_str
    

empresas = []
for item in data["finance"]["result"][0]["quotes"]:
    ticker = item.get("symbol")
    market_cap = item.get("marketCap")
    
    empresas.append({"ticker": ticker, "marketCap": market_cap})

    empresas_ordenadas = sorted(empresas, key=lambda x: x["marketCap"], reverse=True)

for empresa in empresas_ordenadas:
    empresa["marketCap"] = format_market_cap(empresa["marketCap"])


print("Top 10 empresas:", empresas_ordenadas)

# -> Coleta os dados dos últimos 365 dias e salva no Excel
data_fim = datetime.today()
data_inicio = data_fim - timedelta(days=365)

# -> Cria um Excel com uma aba para cada empresa
excel_writer = pd.ExcelWriter("/data/top10_empresas.xlsx", engine="openpyxl")

for empresa in empresas_ordenadas:
    ticker = empresa["ticker"]
    print(f"Extraindo dados de {ticker}...")
    
    df = yf.download(ticker, start=data_inicio, end=data_fim)
 
    df["MarketCap"] = empresa["marketCap"]
    
    df.to_excel(excel_writer, sheet_name=ticker)

excel_writer.close()

print("✅ Dados salvos em 'top10_empresas.xlsx'")
