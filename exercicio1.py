import tkinter as tk

class Calculadora:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora - SM")
        self.root.geometry("400x500")  # Tamanho inicial maior
        self.root.minsize(350, 450)    # Tamanho mínimo para não desconfigurar

        self.expressao = ""
        self.novo_numero = True  # Controla se o próximo dígito inicia nova expressão

        # Configurar pesos das linhas/colunas para tornar a interface responsiva
        self.root.grid_rowconfigure(0, weight=1)  # Display
        for i in range(1, 6):
            self.root.grid_rowconfigure(i, weight=2)  # Botões
        for j in range(4):
            self.root.grid_columnconfigure(j, weight=1)

        # Display
        self.display = tk.Entry(root, font=("Arial", 24), bd=10,
                                justify='right', state='readonly')
        self.display.grid(row=0, column=0, columnspan=4, padx=5, pady=10, sticky="nsew")

        # Layout dos botões
        botoes = [
            ['7', '8', '9', '/'],
            ['4', '5', '6', '*'],
            ['1', '2', '3', '-'],
            ['0', '.', 'C', '+']
        ]

        for i, linha in enumerate(botoes):
            for j, texto in enumerate(linha):
                if texto == 'C':
                    cmd = self.limpar
                elif texto == '.':
                    cmd = self.inserir_ponto
                else:
                    # Usando lambda com valor padrão para evitar problemas de escopo
                    cmd = lambda x=texto: self.adicionar(x)
                btn = tk.Button(root, text=texto, font=("Arial", 20))
                btn.config(command=cmd)
                btn.grid(row=i+1, column=j, padx=3, pady=3, sticky="nsew")

        # Botão "=" (Enter) ocupa a última linha
        btn_igual = tk.Button(root, text='=', font=("Arial", 20),
                              command=self.calcular)
        btn_igual.grid(row=5, column=0, columnspan=4, padx=3, pady=3, sticky="nsew")

    def adicionar(self, valor):
        """Adiciona um dígito ou operador à expressão."""
        if self.novo_numero and valor.isdigit():
            # Após um resultado ou erro, começa nova expressão com o dígito
            self.expressao = valor
            self.novo_numero = False
        else:
            self.expressao += str(valor)
            self.novo_numero = False
        self.atualizar_display()

    def inserir_ponto(self):
        """Insere ponto decimal evitando múltiplos pontos no mesmo número."""
        if self.novo_numero:
            self.expressao = "0."
            self.novo_numero = False
        else:
            # Verifica se o último número já contém ponto
            # Encontra a posição do último operador
            ultimo_operador = -1
            for op in '+-*/':
                pos = self.expressao.rfind(op)
                if pos > ultimo_operador:
                    ultimo_operador = pos
            if ultimo_operador == -1:
                numero_atual = self.expressao
            else:
                numero_atual = self.expressao[ultimo_operador+1:]
            if '.' not in numero_atual:
                self.expressao += '.'
        self.atualizar_display()

    def limpar(self):
        """Limpa toda a expressão e reseta o estado."""
        self.expressao = ""
        self.novo_numero = True
        self.atualizar_display()

    def calcular(self):
        """Avalia a expressão e mostra o resultado."""
        if not self.expressao:
            return
        try:
            resultado = eval(self.expressao, {"__builtins__": None}, {})
            # Formata o resultado (remove .0 de inteiros)
            if isinstance(resultado, float) and resultado.is_integer():
                resultado = int(resultado)
            self.expressao = str(resultado)
            self.novo_numero = True  # Após o resultado, próximo dígito começa nova conta
        except ZeroDivisionError:
            self.expressao = "Erro: divisão por zero"
            self.novo_numero = True
        except Exception:
            self.expressao = "Erro"
            self.novo_numero = True
        self.atualizar_display()

    def atualizar_display(self):
        """Atualiza o texto no display."""
        self.display.config(state='normal')
        self.display.delete(0, tk.END)
        self.display.insert(tk.END, self.expressao)
        self.display.config(state='readonly')

if __name__ == "__main__":
    root = tk.Tk()
    app = Calculadora(root)
    root.mainloop()