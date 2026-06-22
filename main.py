import os
import tkinter as tk
from tkinter import scrolledtext, simpledialog

import chatbot
import conhecimento


ARQUIVO_CONHECIMENTO = "base_conhecimento.txt"
NOME_BOT = "mel_bot"


def adicionar_mensagem(remetente, mensagem):
    caixa_chat.configure(state="normal")
    caixa_chat.insert(tk.END, f"{remetente}: {mensagem}\n")
    caixa_chat.see(tk.END)
    caixa_chat.configure(state="disabled")


def enviar_mensagem(event=None):
    texto = entrada.get().strip()
    if not texto:
        return

    entrada.delete(0, tk.END)
    adicionar_mensagem(nome_usuario_exibicao, texto)

    # palavrão
    if chatbot.contem_palavrao(texto):
        adicionar_mensagem(NOME_BOT, "Opa, vamos tentar conversar sem palavrão pra ficar legal 🙂")
        return

    # saída
    if chatbot.e_mensagem_saida(texto):
        despedida = f"Valeu pela conversa, {nome_usuario_exibicao}! Até a próxima."
        adicionar_mensagem(NOME_BOT, despedida)
        raiz.after(1500, raiz.destroy)
        return

    # resposta "inteligente", usando o nome do usuário
    resposta = chatbot.responder(ARQUIVO_CONHECIMENTO, texto, nome_usuario)
    adicionar_mensagem(NOME_BOT, resposta)


# cria base de conhecimento se não existir
if not os.path.exists(ARQUIVO_CONHECIMENTO):
    conhecimento.criar_base(ARQUIVO_CONHECIMENTO)

# janela principal
raiz = tk.Tk()
raiz.title("Assistente de privacidade digital") 

# pergunta o nome do usuário antes de começar o chat
nome_usuario = simpledialog.askstring("Bem-vindo", "Qual é o seu nome?")

if nome_usuario:
    nome_usuario = nome_usuario.strip()
else:
    nome_usuario = ""

# para exibir no chat (se vier vazio, mostra 'Você')
nome_usuario_exibicao = nome_usuario if nome_usuario else "Você"

caixa_chat = scrolledtext.ScrolledText(raiz, width=150, height=40, state="disabled", wrap="word" )
caixa_chat.pack(padx=10, pady=10)

frame_inferior = tk.Frame(raiz)
frame_inferior.pack(fill="x", padx=10, pady=(0, 10))

entrada = tk.Entry(frame_inferior)
entrada.pack(side="left", fill="x", expand=True, padx=(0, 5))
entrada.bind("<Return>", enviar_mensagem)

botao_enviar = tk.Button(frame_inferior, text="Enviar", command=enviar_mensagem)
botao_enviar.pack(side="right")

# saudação inicial usando o nome do usuário
saudacao_inicial = chatbot.gerar_saudacao(NOME_BOT, nome_usuario)
adicionar_mensagem(NOME_BOT, saudacao_inicial)

entrada.focus()

if __name__ == "__main__":
    raiz.mainloop()
