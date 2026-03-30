import pandas as pd
import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

CAMINHO_EXCEL = "dados.xlsx"
CAMINHO_CSV = "dados.csv"

def carregar_dados():
    # Verifica se existe Excel
    if os.path.exists(CAMINHO_EXCEL):
        try:
            print("Lendo arquivo Excel...")
            return pd.read_excel(CAMINHO_EXCEL, engine="openpyxl")
        except Exception as e:
            print(f"Erro ao ler Excel: {e}")

    # Fallback para CSV
    if os.path.exists(CAMINHO_CSV):
        print("Usando arquivo CSV como alternativa...")
        return pd.read_csv(CAMINHO_CSV, sep=';')

    print("Nenhum arquivo encontrado!")
    return None


def iniciar_automacao(dados):
    driver = webdriver.Chrome()
    driver.get("https://httpbin.org/forms/post")

    time.sleep(2)

    for _, linha in dados.iterrows():
        try:
            print(f"Enviando: {linha['nome']}")

            driver.find_element(By.NAME, "custname").clear()
            driver.find_element(By.NAME, "custname").send_keys(str(linha["nome"]))

            driver.find_element(By.NAME, "custtel").clear()
            driver.find_element(By.NAME, "custtel").send_keys("999999999")

            driver.find_element(By.NAME, "custemail").clear()
            driver.find_element(By.NAME, "custemail").send_keys(str(linha["email"]))

            driver.find_element(By.CSS_SELECTOR, "button").click()

            time.sleep(5)
            driver.back()
            time.sleep(5)

        except Exception as e:
            print(f"Erro na automação: {e}")

    driver.quit()
    print("Automação finalizada!")


if __name__ == "__main__":
    dados = carregar_dados()

    if dados is not None:
        print(dados.head())
        iniciar_automacao(dados)