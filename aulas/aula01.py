from email.message import EmailMessage

#Cria uma mensagem
email = EmailMessage()
#Define o Destinatário
email["To"] = "destinatario-exemplo@gmail.com"
#Define o Remetente
email["From"] = "remetente-exemplo@gmail.com"
#Define o Assunto
email["Subject"] = "Documento disponível"
#Escrevendo o conteúdo
email.set_content("""
Olá!

Informamos que o documento solicitado já está disponível.

Atenciosamente,
Equipe Administrativa
""")

#Mostra a mensgem
print(email)