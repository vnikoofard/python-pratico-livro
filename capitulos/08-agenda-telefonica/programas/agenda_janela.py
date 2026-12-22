"""Agenda telefônica com janela (Capítulo 8).

Uso, no terminal, dentro da pasta programas/:

    python agenda_janela.py

Usa a mesma lógica e o mesmo arquivo (saidas/agenda.json) do programa de terminal,
agenda.py: as funções são importadas de lá. Este arquivo só monta a janela.
"""
import tkinter as tk
from tkinter import messagebox

from agenda import ARQUIVO, buscar, carregar_agenda, inserir, listar, normalizar, salvar_agenda


def criar_janela(caminho=ARQUIVO):
    """Monta a janela da agenda guardada em `caminho` e a devolve (sem chamar mainloop)."""
    agenda = carregar_agenda(caminho)

    janela = tk.Tk()
    janela.title("Agenda telefônica")
    janela.resizable(width=False, height=False)

    nome = tk.StringVar()
    numero = tk.StringVar()
    mensagem = tk.StringVar(value=f"{len(agenda)} contatos na agenda")

    tk.Label(janela, text="Nome:").grid(row=0, column=0, sticky="e", padx=5, pady=5)
    tk.Entry(janela, textvariable=nome, width=28).grid(row=0, column=1, columnspan=2, padx=5)
    tk.Label(janela, text="Número:").grid(row=1, column=0, sticky="e", padx=5, pady=5)
    tk.Entry(janela, textvariable=numero, width=28).grid(row=1, column=1, columnspan=2, padx=5)
    tk.Label(janela, textvariable=mensagem, fg="#2a6fdb").grid(row=3, column=0, columnspan=3, pady=5)

    # Lista com todos os contatos; um clique num contato preenche as caixas
    lista = tk.Listbox(janela, width=40, height=8)
    lista.grid(row=4, column=0, columnspan=3, padx=8, pady=(0, 8))

    def atualizar_lista():
        lista.delete(0, tk.END)
        for linha in listar(agenda):
            lista.insert(tk.END, linha)

    def ao_escolher(evento):
        selecao = lista.curselection()
        if selecao:
            nome_escolhido, numero_escolhido = lista.get(selecao[0]).split(": ")
            nome.set(nome_escolhido)
            numero.set(numero_escolhido)

    def clicar_buscar():
        encontrado = buscar(agenda, nome.get())
        if encontrado is None:
            numero.set("")
            mensagem.set(f"{nome.get()} não está na agenda")
        else:
            numero.set(encontrado)
            mensagem.set(f"Encontrado: {nome.get()}")

    def clicar_gravar():
        if not normalizar(nome.get()) or not numero.get().strip():
            mensagem.set("Preencha o nome e o número")
            return
        antigo = buscar(agenda, nome.get())
        if antigo is not None and antigo != numero.get().strip():
            pergunta = f"{nome.get()} já tem o número {antigo}. Substituir?"
            if not messagebox.askyesno("Contato existente", pergunta):
                return
        inserir(agenda, nome.get(), numero.get())
        salvar_agenda(agenda, caminho)
        atualizar_lista()
        mensagem.set(f"Gravado: {nome.get()}")

    tk.Button(janela, text="Buscar", width=10, command=clicar_buscar).grid(row=2, column=1, pady=5)
    tk.Button(janela, text="Gravar", width=10, command=clicar_gravar).grid(row=2, column=2, pady=5)
    lista.bind("<<ListboxSelect>>", ao_escolher)
    atualizar_lista()

    # para o gerar_figuras.py preencher a janela por código
    janela.campos = {"nome": nome, "numero": numero, "buscar": clicar_buscar}
    return janela


if __name__ == "__main__":
    criar_janela().mainloop()
