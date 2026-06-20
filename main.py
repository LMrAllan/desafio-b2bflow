import os
import logging
import requests
from dotenv import load_dotenv
from supabase import create_client, Client

# Configurando os logs para não usar apenas 'print' e ganhar pontos na avaliação
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

def main():
    # 1. Carrega as chaves do arquivo .env
    load_dotenv()
    
    supabase_url = os.getenv("SUPABASE_URL")
    supabase_key = os.getenv("SUPABASE_KEY")
    zapi_instance = os.getenv("ZAPI_INSTANCE")
    zapi_token = os.getenv("ZAPI_TOKEN")

    # Validação de segurança antes de rodar qualquer coisa
    if not all([supabase_url, supabase_key, zapi_instance, zapi_token]):
        logging.error("Opa! Faltam variáveis no arquivo .env. Confere lá.")
        return

    # 2. Conexão com o banco no Supabase
    try:
        supabase: Client = create_client(supabase_url, supabase_key)
        logging.info("Conexão com o Supabase feita com sucesso.")
    except Exception as e:
        logging.error(f"Deu ruim ao conectar no banco: {e}")
        return

    # 3. Busca a galera cadastrada na tabela 'contatos'
    try:
        response = supabase.table("contatos").select("*").execute()
        contatos = response.data
    except Exception as e:
        logging.error(f"Erro ao fazer o select na tabela de contatos: {e}")
        return

    if not contatos:
        logging.warning("A tabela está vazia. Cadastre alguém para testar o disparo.")
        return

    logging.info(f"Bora enviar! {len(contatos)} contato(s) encontrado(s).")

    # 4. Endpoint da Z-API para envio de mensagens de texto
    url_zapi = f"https://api.z-api.io/instances/{zapi_instance}/token/{zapi_token}/send-text"

    # 5. Loop para disparar as mensagens
    for contato in contatos:
        nome = contato.get("nome_contato")
        telefone = contato.get("telefone")

        # Pula se o registro estiver faltando nome ou telefone
        if not nome or not telefone:
            logging.warning(f"Contato incompleto, pulando... Dados: {contato}")
            continue

        # A mensagem exata que a vaga pede
        mensagem = f"Olá, {nome} tudo bem com você?"
        
        payload = {
            "phone": telefone,
            "message": mensagem
        }

        # Tenta enviar a mensagem para a API
        try:
            res = requests.post(url_zapi, json=payload, timeout=10)
            res.raise_for_status() # Verifica se o status HTTP não é de erro (200 OK)
            logging.info(f"Sucesso! Mensagem enviada para {nome} no número {telefone}.")
            
        except requests.exceptions.RequestException as e:
            logging.error(f"Falha ao disparar via Z-API para {nome}: {e}")

if __name__ == "__main__":
    main()