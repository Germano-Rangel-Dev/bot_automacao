from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import time

# Lê os dados
dados = pd.read_excel("dados.xlsx")

# Inicia navegador
driver = webdriver.Chrome()

# Site de teste (formulário simples)
driver.get("https://httpbin.org/forms/post")

time.sleep(2)

for _, linha in dados.iterrows():
    try:
        driver.find_element(By.NAME, "custname").send_keys(linha["nome"])
        driver.find_element(By.NAME, "custtel").send_keys("999999999")
        driver.find_element(By.NAME, "custemail").send_keys(linha["email"])

        # Submit
        driver.find_element(By.CSS_SELECTOR, "button").click()

        time.sleep(2)
        driver.back()
        time.sleep(2)

    except Exception as e:
        print("Erro:", e)

driver.quit()
print("Automação finalizada.")