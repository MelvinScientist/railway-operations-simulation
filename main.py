import os
import csv
from tda import *
from funcoes import iniciar_viagens, iniciar_passageiros

try:
    with open("nome_do_problema.txt", "r", encoding="utf-8") as f:
        nome_problema = f.read().strip()
except FileNotFoundError:
    print("Erro: o ficheiro nome_do_problema.txt não existe.")
    nome_problema = None
except IOError:
    print("Erro ao abrir o ficheiro.")
    nome_problema = None

dir_in = f"Input/{nome_problema}"
dir_out = f"Output/{nome_problema}"
os.makedirs(dir_in, exist_ok=True)
os.makedirs(dir_out, exist_ok=True)

error_file = os.path.join(dir_out, "erro.txt")
with open(error_file, "w", encoding="utf-8"):
	pass

def ler_parametros(dir_in):
	config = {}
	with open(f"{dir_in}/parametros.csv", newline='', encoding="utf-8") as ficheiro:
		leitor = csv.reader(ficheiro)
		for linha in leitor:
			param = linha[0].strip()
			valor = linha[1].strip()
			if valor.isdigit():
				valor = int(valor)
			config[param] = valor
	return config
config = ler_parametros(dir_in)

def ler_parque(dir_in):
	parque = Parque()
	with open(f"{dir_in}/parque.csv", newline='', encoding="utf-8") as ficheiro:
		leitor = csv.reader(ficheiro)
		for linha in leitor:
			parque.entrar(linha)
	return parque
parque = ler_parque(dir_in)

def ler_passageiros(dir_in):
	passageiro = Bilheteira()
	with open(f"{dir_in}/passageiros.csv", newline='', encoding="utf-8") as ficheiro:
		leitor = csv.reader(ficheiro)
		for linha in leitor:
			passageiro.entrar(linha)
	return passageiro
passageiros = ler_passageiros(dir_in)

def ler_questoes_seguidores(dir_in):
	seguidor = []
	with open(f"{dir_in}/questoes_seguidores.csv", newline='', encoding="utf-8") as ficheiro:
		leitor = csv.reader(ficheiro)
		for linha in leitor:
			passageiro = linha[0].strip()
			seguido = linha[1].strip()
			seguidor.append(Seguidor(passageiro, seguido))
	return seguidor
questoes_seguidores = ler_questoes_seguidores(dir_in)

def ler_viagens(dir_in):
    viagens = []
    with open(f"{dir_in}/viagens.csv", "r", encoding="utf-8") as ficheiro:
        leitor = csv.reader(ficheiro)
        for linha in leitor:
            hora = linha[0].strip()
            tipo = linha[1].strip()
            identificador = linha[2].strip()
            comboio = linha[3].strip() if len(linha) == 4 else None
            viagens.append(Viagem(hora, tipo, identificador, comboio))
    return viagens
viagens = ler_viagens(dir_in)

movimentos = iniciar_viagens(viagens, config, error_file, parque)
passageiros_proc, placar_timeline, followers_map = iniciar_passageiros(passageiros, viagens, config)
respostas_seguidores = []
for q in questoes_seguidores:
	lista = followers_map.get(q.passageiro, [])
	respostas_seguidores.append((q.passageiro, q.seguido, q.seguido in lista))
	
def escrever_parque(dir_out, parque):
	with open(f"{dir_out}/parque.csv", "w", newline="", encoding="utf-8") as ficheiro:
		escritor = csv.writer(ficheiro)
		for item in parque.itens:
			escritor.writerow(item)
escrever_parque(dir_out, parque)

def escrever_passageiros(dir_out, passageiro):
	with open(f"{dir_out}/passageiros.csv", "w", newline="", encoding="utf-8") as ficheiro:
		escritor = csv.writer(ficheiro)
		for p in passageiro:
			escritor.writerow([p.hora_chegada, p.nome, p.hora_partida])
escrever_passageiros(dir_out, passageiros_proc)

def escrever_placar(dir_out, placar):
	with open(f"{dir_out}/placar.csv", "w", newline="", encoding="utf-8") as ficheiro:
		escritor = csv.writer(ficheiro)
		for hora, nomes in placar:
			escritor.writerow([hora] + nomes)
escrever_placar(dir_out, placar_timeline)

def escrever_questoes_seguidores(dir_out, respostas):
	with open(f"{dir_out}/questoes_seguidores.csv", "w", newline="", encoding="utf-8") as ficheiro:
		escritor = csv.writer(ficheiro)
		for seguidor, seguido, val in respostas:
			escritor.writerow([seguidor, seguido, str(val)])
escrever_questoes_seguidores(dir_out, respostas_seguidores)

def escrever_viagens(dir_out, viagem):
	with open(f"{dir_out}/viagens.csv", "w", newline="", encoding="utf-8") as ficheiro:
		escritor = csv.writer(ficheiro)
		for v in viagem:
			escritor.writerow([v.hora, v.tipo, v.nif_maquinista, v.comboio])
escrever_viagens(dir_out, movimentos)




