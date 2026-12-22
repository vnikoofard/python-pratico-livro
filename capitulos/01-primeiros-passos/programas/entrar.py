# Um formulário com variáveis monitoradas e um botão que faz alguma coisa (Seção 1.9, Figura 1.7).
import tkinter as tk

janela = tk.Tk()
janela.title("Entrar")

# Variáveis monitoradas: ligam o valor de um widget a uma variável do programa
usuario = tk.StringVar(janela)
lembrar = tk.BooleanVar(janela, value=False)
mensagem = tk.StringVar(janela, value="Digite seu nome e clique em Entrar.")


# A "receita" do que o botão faz quando é clicado (o Capítulo 3 explica o def)
def entrar():
    if lembrar.get():
        mensagem.set(f"Bem-vindo, {usuario.get()}! Vou lembrar de você.")
    else:
        mensagem.set(f"Bem-vindo, {usuario.get()}!")


tk.Label(janela, text="Usuário").grid(row=0, column=0, sticky="w")
tk.Entry(janela, textvariable=usuario).grid(row=0, column=1)
tk.Checkbutton(janela, text="Lembrar de mim", variable=lembrar).grid(
    row=1, column=0, columnspan=2, sticky="w")
tk.Button(janela, text="Entrar", command=entrar).grid(row=2, column=0, columnspan=2)
tk.Label(janela, textvariable=mensagem, fg="blue").grid(row=3, column=0, columnspan=2)

janela.mainloop()
