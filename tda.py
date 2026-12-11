class Movimento:
    def __init__(self, hora, tipo, nif_maquinista, comboio, inicio, fim):
        self.hora = hora
        self.tipo = tipo
        self.nif_maquinista = nif_maquinista
        self.comboio = comboio
        self.inicio = inicio
        self.fim = fim

    def __str__(self):
        return f"{self.hora},{self.tipo},{self.nif_maquinista},{self.comboio}"

class Parque:
    def __init__(self):
        self.itens = []

    def entrar(self, item):
        self.itens.append(item)

    def sair(self):
        if self.esta_vazia():
            return None
        else:
            return self.itens.pop()

    def topo(self):
        if self.esta_vazia():
            return None
        else:
            return self.itens[-1]

    def esta_vazia(self):
        return self.itens == []
    
    def tamanho(self):
        return len(self.itens)

class Viagem:
    def __init__(self, hora, tipo, nif_maquinista, comboio=None):
        self.hora = hora
        self.tipo = tipo
        self.nif_maquinista = nif_maquinista
        self.comboio = comboio

    def __str__(self):
        if self.comboio:
            return f"{self.hora},{self.tipo},{self.nif_maquinista},{self.comboio}"
        return f"{self.hora},{self.tipo},{self.nif_maquinista}"

class Seguidor:
    def __init__(self, passageiro, seguido):
        self.passageiro = passageiro
        self.seguido = seguido

    def __str__(self):
        return f"{self.passageiro},{self.seguido}"
    
class PassageiroProcessado:
    def __init__(self, hora_chegada, nome, seguidos, hora_partida="", fim_compra="", chegada_plataforma="", entrada_comboio=""):
        self.hora_chegada = hora_chegada
        self.nome = nome
        self.seguidos = seguidos
        self.hora_partida = hora_partida
        self.fim_compra = fim_compra
        self.chegada_plataforma = chegada_plataforma
        self.entrada_comboio = entrada_comboio

class Bilheteira:
    def __init__(self):
        self.elements = []

    def entrar(self, passageiro):
        self.elements.append(passageiro)

    def atender(self):
        if self.esta_vazia():
            return None
        return self.elements.pop(0)
    
    def proximo(self):
        if self.esta_vazia():
            return None
        return self.elements[0]
    
    def ultimo(self):
        if self.esta_vazia():
            return None
        return self.elements[-1]

    def esta_vazia(self):
        return len(self.elements) == 0

    def tamanho(self):
        return len(self.elements)