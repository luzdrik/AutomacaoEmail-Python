import os
import smtplib
import ssl

from dotenv import load_dotenv
from email.message import EmailMessage

#Carrega os dados do arquivo .env
load_dotenv()

#Recupera as credenciais
remetente = os.getenv("EMAIL_REMETENTE")
senha = os.getenv("EMAIL_SENHA")

#Verifica se as credenciais foram encontradas
if not remetente or not senha:
    raise ValueError("Credenciais não foram encontradas no arquivo .env")

#Cria a mensagem
email = EmailMessage()

email["From"] = remetente
email["To"] = remetente  # Envia para você mesmo
email["Subject"] = "Meu primeiro e-mail com Python"

email.set_content("""
Olá!

Este é meu primeiro e-mail enviado
automaticamente utilizando Python.

Atenciosamente,
Automação Python.
""")

# Cria uma conexão segura
contexto = ssl.create_default_context()

try:
    with smtplib.SMTP_SSL(
        "smtp.gmail.com",
        465,
        context=contexto
    ) as servidor:

        # Realiza a autenticação
        servidor.login(remetente, senha)

        # Envia o e-mail
        servidor.send_message(email)

    print("E-mail enviado com sucesso!")

except Exception as erro:
    print(f"Erro ao enviar o e-mail: {erro}")