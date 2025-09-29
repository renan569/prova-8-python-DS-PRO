class Funcionario:
    def __init__(self, nome, funcao, salario):
        self.nome = nome
        self.funcao = funcao
        self.salario = salario

    def __str__(self):
        return f"Funcionário: {self.nome}, Função: {self.funcao}, Salário: R${self.salario:.2f}"


class Quarto:
    def __init__(self, numero, preco_diaria):
        self.numero = numero
        self.preco_diaria = preco_diaria
        self.disponivel = True

    def __str__(self):
        status = "Disponível" if self.disponivel else "Ocupado"
        return f"Quarto {self.numero} - R${self.preco_diaria:.2f}/diária - {status}"


class Reserva:
    def __init__(self, hospede, dias, quarto: Quarto):
        self.hospede = hospede
        self.dias = dias
        self.quarto = quarto
        self.quarto.disponivel = False  # ao reservar, o quarto fica ocupado

    def calcular_conta(self):
        return self.dias * self.quarto.preco_diaria

    def finalizar_reserva(self):
        total = self.calcular_conta()
        self.quarto.disponivel = True  # quarto fica disponível novamente
        return total

    def __str__(self):
        return f"Reserva de {self.hospede} - {self.dias} dias - Quarto {self.quarto.numero}"


class Hotel:
    def __init__(self, nome):
        self.nome = nome
        self.funcionarios = []
        self.quartos = []
        self.reservas = []

    # Funcionários
    def adicionar_funcionario(self, nome, funcao, salario):
        f = Funcionario(nome, funcao, salario)
        self.funcionarios.append(f)

    def listar_funcionarios(self):
        for f in self.funcionarios:
            print(f)

    # Quartos
    def adicionar_quarto(self, numero, preco_diaria):
        q = Quarto(numero, preco_diaria)
        self.quartos.append(q)

    def listar_quartos(self):
        for q in self.quartos:
            print(q)

    def buscar_quarto_disponivel(self):
        for q in self.quartos:
            if q.disponivel:
                return q
        return None

    # Reservas
    def fazer_reserva(self, hospede, dias):
        quarto = self.buscar_quarto_disponivel()
        if quarto:
            r = Reserva(hospede, dias, quarto)
            self.reservas.append(r)
            print(f"Reserva feita com sucesso para {hospede} no quarto {quarto.numero}.")
        else:
            print("Nenhum quarto disponível no momento.")

    def finalizar_reserva(self, hospede):
        for r in self.reservas:
            if r.hospede == hospede:
                total = r.finalizar_reserva()
                self.reservas.remove(r)
                print(f"Reserva finalizada. Total a pagar por {hospede}: R${total:.2f}")
                return
        print("Reserva não encontrada.")


# ----------------- Exemplo de uso -----------------
hotel = Hotel("Hotel Paraíso")

# Adicionando funcionários
hotel.adicionar_funcionario("Carlos", "Gerente", 5000)
hotel.adicionar_funcionario("Ana", "Recepcionista", 2500)

# Adicionando quartos
hotel.adicionar_quarto(101, 200)
hotel.adicionar_quarto(102, 150)

print("\n--- Funcionários ---")
hotel.listar_funcionarios()

print("\n--- Quartos ---")
hotel.listar_quartos()

print("\n--- Reservas ---")
hotel.fazer_reserva("João", 3)
hotel.fazer_reserva("Maria", 2)

print("\n--- Quartos após reservas ---")
hotel.listar_quartos()

print("\n--- Finalizando reserva ---")
hotel.finalizar_reserva("João")

print("\n--- Quartos após finalização ---")
hotel.listar_quartos()
