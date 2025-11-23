# Crie uma classe base chamada Veículo que tenha um método chamdado movimentar. Este método deve imprimir a mensagem "Veículo está em movimento". para indicar que qualquer veículo está em movimento. Em seguida, crie duas subclasses chamadas Carro e Moto que herdem de Veiculo. Dentro de cada uma dessas subclasses, sobrescreva o método movimentar para imprimir mensagens específicas para cada tipo de veículo. Na classe Carro, o método movimentar deve imprimir "Carro está dirigindo", enquanto na classe Moto, o método deve imprimir "Moto está acelerando."
# Ao final, instancie os objetos das classes Veículos, Carro e Moto, e chame o método movimentar de cada um para demonstrar o funcionamento.

class Veiculo:
    def __init__(self,modelo):
        self.modelo = modelo

    def movimentar(self):
        print("Veículo está em movimento")

class Carro(Veiculo):
    def __init__(self, modelo):
        super().__init__(modelo)
    
    def movimentar(self):
        print("Carro está dirigindo")
        

class Moto(Veiculo):
    def __init__(self, modelo):
        super().__init__(modelo)
        
    def movimentar(self):
        print("Moto está acelerando")

veiculo = Veiculo("Genérico")
veiculo.movimentar()

carro = Carro("Rodas")
carro.movimentar()

moto = Moto("Rodas")
moto.movimentar()