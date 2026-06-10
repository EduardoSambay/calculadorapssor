import tkinter as tk
from tkinter import messagebox, PhotoImage


# =========================
# FUNÇÕES
# =========================

def adicionar(valor):
    display.insert(tk.END, valor)


def limpar():
    display.delete(0, tk.END)


def apagar():
    texto = display.get()
    display.delete(0, tk.END)
    display.insert(0, texto[:-1])


def calcular():
    try:
        expressao = display.get()

        expressao = expressao.replace('X', '*')
        expressao = expressao.replace('÷', '/')

        resultado = eval(expressao)

        display.delete(0, tk.END)
        display.insert(tk.END, str(resultado))

    except ZeroDivisionError:
        messagebox.showerror("Erro", "Divisão por zero!")
        limpar()

    except Exception:
        messagebox.showerror("Erro", "Expressão inválida!")
        limpar()


def inverter_sinal():
    try:
        valor = float(display.get())
        display.delete(0, tk.END)
        display.insert(tk.END, str(-valor))
    except:
        pass


def entrar(event):
    event.widget.config(bg="#ff0033")


def sair(event):
    texto = event.widget["text"]

    if texto in ["+", "-", "X", "÷", "="]:
        event.widget.config(bg=cor_operador)

    elif texto in ["C", "±", "⌫"]:
        event.widget.config(bg=cor_especial)

    else:
        event.widget.config(bg=cor_numero)


# =========================
# JANELA
# =========================

janela = tk.Tk()
janela.title("Furacão Calc")
janela.geometry("380x650")
janela.resizable(False, False)

# =========================
# CORES
# =========================

cor_fundo = "#111111"
cor_numero = "#2b2b2b"
cor_operador = "#c8102e"
cor_especial = "#555555"

janela.configure(bg=cor_fundo)

# =========================
# CABEÇALHO
# =========================

topo = tk.Frame(
    janela,
    bg="#c8102e",
    height=70
)

topo.grid(
    row=0,
    column=0,
    columnspan=4,
    sticky="ew"
)

# Escudo
try:
    escudo = PhotoImage(file="image/escudo_athletico.png")
    escudo = escudo.subsample(8, 8)

    label_escudo = tk.Label(
        topo,
        image=escudo,
        bg="#c8102e"
    )

    label_escudo.pack(side="left", padx=10)

except Exception as erro:
    print("Erro ao carregar escudo:", erro)

titulo = tk.Label(
    topo,
    text="FURACÃO CALC",
    font=("Bahnschrift", 18, "bold"),
    fg="white",
    bg="#c8102e"
)

titulo.pack(side="left", pady=15)

# =========================
# DISPLAY
# =========================

display = tk.Entry(
    janela,
    font=("Bahnschrift", 30, "bold"),
    justify="right",
    bd=0,
    bg="#000000",
    fg="white",
    insertbackground="white"
)

display.grid(
    row=1,
    column=0,
    columnspan=4,
    padx=10,
    pady=15,
    sticky="nsew",
    ipady=20
)

# =========================
# BOTÕES
# =========================

botoes = [
    'C', '⌫', '±', '÷',
    '7', '8', '9', 'X',
    '4', '5', '6', '-',
    '1', '2', '3', '+',
    '0', '.', '='
]

row = 2
col = 0

for botao in botoes:

    if botao == 'C':
        comando = limpar
        cor = cor_especial

    elif botao == '⌫':
        comando = apagar
        cor = cor_especial

    elif botao == '±':
        comando = inverter_sinal
        cor = cor_especial

    elif botao == '=':
        comando = calcular
        cor = cor_operador

    elif botao in ['÷', 'X', '-', '+']:
        comando = lambda valor=botao: adicionar(valor)
        cor = cor_operador

    else:
        comando = lambda valor=botao: adicionar(valor)
        cor = cor_numero

    btn = tk.Button(
        janela,
        text=botao,
        font=("Bahnschrift", 18, "bold"),
        bg=cor,
        fg="white",
        activebackground="#ff0033",
        activeforeground="white",
        bd=0,
        relief="flat",
        cursor="hand2",
        command=comando,
        height=2
    )

    if botao == "=":

        btn.grid(
            row=row,
            column=col,
            columnspan=2,
            padx=3,
            pady=3,
            sticky="nsew"
        )

        col += 2

    else:

        btn.grid(
            row=row,
            column=col,
            padx=3,
            pady=3,
            sticky="nsew"
        )

        col += 1

    btn.bind("<Enter>", entrar)
    btn.bind("<Leave>", sair)

    if col > 3:
        col = 0
        row += 1

# =========================
# GRID RESPONSIVO
# =========================

for i in range(4):
    janela.grid_columnconfigure(i, weight=1)

for i in range(8):
    janela.grid_rowconfigure(i, weight=1)

# =========================
# EXECUÇÃO
# =========================

janela.mainloop()