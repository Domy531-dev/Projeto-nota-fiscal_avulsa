# Projeto Nota Fiscal Avulsa (Pessoa Física)

Este projeto é um protótipo completo para **emitir uma Nota Fiscal Avulsa para pessoas físicas**, com:

- **Front-end**: HTML + Bootstrap + JavaScript (fonte Poppins, acessibilidade).  
- **Back-end**: Python + Flask + ReportLab (gera PDF com os dados enviados).  

---

## 📂 Estrutura de pastas

```
projeto_nfa/
├── frontend/
│   └── index.html      # Interface do usuário (formulário)
├── backend/
│   └── app.py          # Servidor Flask que gera o PDF
└── README.md           # Este guia
```

---

## 🚀 Como rodar o projeto

### 1. Instalar dependências do back-end
No terminal, vá até a pasta `backend` e instale os pacotes necessários:

```bash
pip install flask flask-cors reportlab
```

### 2. Rodar o servidor Flask
Ainda dentro de `backend/`, execute:

```bash
python app.py
```

Isso iniciará o servidor em **http://localhost:5000**.

### 3. Rodar o front-end em servidor local
Na pasta `frontend`, rode:

```bash
python -m http.server 5500
```

Depois abra no navegador:

```
http://localhost:5500/index.html
```

### 4. Testar emissão
- Preencha os dados do formulário.  
- Clique em **Baixar PDF**.  
- O PDF será gerado pelo servidor Flask e baixado automaticamente.

---

## ⚙️ Observações

- Este sistema **não emite NF-e oficial**, é apenas um protótipo demonstrativo.  
- Para produção real, seria necessário integrar com a **Secretaria da Fazenda** ou **Prefeitura**.  
- Você pode customizar o PDF alterando `app.py` (biblioteca ReportLab).  


### Rodar front-end com servidor Python
Na pasta `frontend/`, rode:

```bash
python server.py
```

E acesse:
```
http://localhost:5500/index.html
```
