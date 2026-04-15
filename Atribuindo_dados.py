import requests

url = "http://127.0.0.1:8000/chamados"

dados = {
    "titulo": "Teste" ,
    "descricao": "API funcionando ",
    "status" : "aberto"
}

resposta = requests.post(url, json=dados)

print(resposta.json())