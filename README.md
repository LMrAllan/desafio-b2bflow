# Desafio b2bflow

Este projeto é a resolução do desafio de envio de mensagens. O script lê o contato cadastrado em um banco de dados no Supabase e realiza o disparo de mensagens automatizadas via WhatsApp utilizando a Z-API.

## Tecnologias Utilizadas
* Python
* Supabase
* Z-API

## Setup da Tabela no Supabase
Para rodar este projeto, crie uma tabela chamada `contatos` no seu projeto Supabase com a seguinte estrutura (RLS desativado para testes):

- `id`: int8 (Primary Key)
- `created_at`: timestamptz
- `nome_contato`: text
- `telefone`: text (Formato DDI+DDD+Número. Ex: 5562999999999)

## Como rodar o projeto localmente

1. Clone este repositório:
   ```bash
   git clone https://github.com/LMrAllan/desafio-b2bflow.git
   ```

2. Entre na pasta do projeto:
    ```bash
    cd desafio-b2bflow
    ```

3. Crie o ambiente virtual:
    ```bash
    python -m venv venv
    ```

4. Ative o ambiente virtual:     
    No Windows:
    ```bash
    venv\Scripts\activate
    ```

5. Instale as dependências:
    ```bash
    pip install -r requirements.txt
    ```

6. Configure as variáveis de ambiente:

    Renomeie o arquivo .env.example para .env
    
    Preencha as chaves com as suas credenciais do Supabase e Z-API.


7. Execute o script:
    ```bash
    python main.py
    ```
    