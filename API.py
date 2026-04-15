from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

#Banco fake(lista)
chamados = []

# Model
class Chamado(BaseModel):
    titulo: str
    descricao: str
    status: str = "aberto"
    
#Criar chamado
@app.post("/chamados")
def criar_chamado(chamado: Chamado):
    chamados.append(chamado)
    return {"mensagem": "Chamado criado com sucesso "} 

# Listar chamados
@app.get("/chamados") 
def listar_chamados():
    return chamados

#Atualizar chamado
@app.put("/chamados/{id}")
def atualizar_chamado(id: int, chamado: Chamado):
    chamados[id] = chamado
    return {"mensagem": "Atualizado"}

# Deletar chamado
@app.delete("/chamados/{id}")
def deletar_chamado(id: int):
    chamados.pop(id)
    return {"mensagem": "Deletado"}  


