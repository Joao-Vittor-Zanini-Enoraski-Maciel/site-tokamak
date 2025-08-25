# corrige_csv.py

with open("dados_simulacao.csv", "r") as f:
    texto = f.read()

# Substitui o valor numérico exagerado por uma notação científica mais leve
texto_corrigido = texto.replace("100000000000000000000.000000", "1e20")

with open("dados_simulacao.csv", "w") as f:
    f.write(texto_corrigido)

print(" Arquivo corrigido com sucesso!")
