# API de Chamados (Help Desk)

API REST desenvolvida em Python utilizando FastAPI para gerenciamento de chamados.

---

## Descrição

Este projeto consiste em uma API REST para controle de chamados (help desk), permitindo criar, listar, atualizar e remover registros.

O objetivo é demonstrar conceitos de desenvolvimento backend e comunicação entre sistemas via HTTP.

---

## Tecnologias

* Python
* FastAPI
* Uvicorn
* Requests

---

## Instalação

Clone o repositório:

```bash
git clone https://github.com/SEU-USUARIO/api-chamados.git
cd api-chamados
```

Instale as dependências:

```bash
pip install fastapi uvicorn requests
```

---

## Execução

### Iniciar a API

```bash
uvicorn main:app --reload
```

A API estará disponível em:

```
http://127.0.0.1:8000
```

Documentação interativa:

```
http://127.0.0.1:8000/docs
```

---

### Executar o cliente

Em outro terminal:

```bash
python client.py
```

---

## Endpoints

Criar chamado:

```
POST /chamados
```

Listar chamados:

```
GET /chamados
```

Atualizar chamado:

```
PUT /chamados/{id}
```

Remover chamado:

```
DELETE /chamados/{id}
```

---

## Estrutura do projeto

```
api-chamados/
│
├── main.py
├── client.py
└── README.md
```

---

## Observações

* Os dados são armazenados em memória (não persistem após reiniciar a API)
* A API deve estar em execução antes de executar o cliente

---

## Melhorias futuras

* Integração com banco de dados
* Autenticação com JWT
* Deploy em nuvem
* Interface web

---

## Autor

Luciano Ribeiro Viana
Campos dos Goytacazes - RJ
https://github.com/lucianorviana75
