# Vitrine dos widgets básicos do Tkinter (Seção 1.6, Figura 1.3).
import tkinter as tk

janela = tk.Tk()
janela.title("Widgets")

# Label: texto fixo
tk.Label(janela, text="Label: um texto fixo").pack(pady=2)

# Button: um botão (ainda sem ação; veja a Seção 1.9)
tk.Button(janela, text="Button: um botão").pack(pady=2)

# Entry: uma linha de texto que o usuário pode editar
entrada = tk.Entry(janela, width=30)
entrada.insert(0, "Entry: uma linha de texto")
entrada.pack(pady=2)

# Text: várias linhas de texto
texto = tk.Text(janela, width=30, height=3)
texto.insert("1.0", "Text: várias linhas\nde texto,\ncomo um bloco de notas")
texto.pack(pady=2)

# Checkbutton: uma caixa de marcar (select() a deixa marcada)
caixa = tk.Checkbutton(janela, text="Checkbutton: marcar ou não")
caixa.select()
caixa.pack(pady=2)

# Canvas: uma tela para desenhar (coordenadas em pixels, a partir do canto superior esquerdo)
tela = tk.Canvas(janela, width=240, height=90, bg="white")
tela.create_rectangle(10, 10, 90, 80, fill="lightblue")   # canto (10, 10) até (90, 80)
tela.create_oval(110, 10, 180, 80, fill="orange")         # elipse dentro desse retângulo
tela.create_line(190, 80, 230, 10, width=3)               # linha de (190, 80) a (230, 10)
tela.pack(pady=2)

# Frame: um quadro que agrupa outros widgets
quadro = tk.Frame(janela, bd=2, relief="groove")
quadro.pack(pady=4)
tk.Label(quadro, text="Frame: um quadro que agrupa").pack(side="left")
tk.Button(quadro, text="OK").pack(side="left")

janela.mainloop()
