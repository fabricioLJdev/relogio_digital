from datetime import datetime
from zoneinfo import ZoneInfo
import time
import keyboard

def mostra_relogio_24h():
    print("\nPressione a tecla '0' para voltar ao menu principal")
    while True:
        data = datetime.now()
        horas = data.strftime("%H:%M:%S")
        print(f"Atualmente são: {horas}", end="\r")
        time.sleep(1)

        if keyboard.is_pressed('0'):
            while keyboard.is_pressed('0'):
                time.sleep(0.01)
            print()
            return 

def mostra_relogio_12():
    print("\nPressione '0' para voltar ao menu principal")
    while True:
        data = datetime.now()
        print(f"Atualmente são: {data.strftime("%I:%M:%S:%p")}", end="\r")
        time.sleep(1)

        if keyboard.is_pressed('0'):
            while keyboard.is_pressed('0'):
                time.sleep(0.01)
            print()
            return 

def mostrar_data_atual():
    data = datetime.now()
    data_formatada = data.strftime("%d/%m/%Y")
    return f"\n=== Data de hoje {data_formatada}===\n"

def cronometro_progressivo():
    inicio = time.perf_counter()
    pause = True
    tempo_acumulado = 0
    print("\n=== Pressione '0' para pausar o cronômetro ===")

    while pause:
        tempo_percorrido = time.perf_counter() - inicio
        minutos = int(tempo_percorrido // 60)
        segundos = int(tempo_percorrido % 60)
        milissegundos = int((tempo_percorrido % 1) * 1000)

        print(f"{minutos:02d}-{segundos:02d}:{milissegundos:02d}", end="\r")
        time.sleep(0.001)

        if keyboard.is_pressed('0'):
            while keyboard.is_pressed('0'):
                time.sleep(0.01)
                
            print(f"{minutos:02d}-{segundos:02d}:{milissegundos:03d}")
            pause = False
        
            opcao = input("Deseja continuar? (1)Sim (2)Não (3)Reniciar cronômetro: ")
            
            if opcao == "1":
                tempo_acumulado = tempo_percorrido
                inicio = time.perf_counter() - tempo_acumulado
                print("\n=== Pressione '0' para pausar o cronômetro ===")
                pause = True

            elif opcao == "2":
                return f"\n{minutos:02d}-{segundos:02d}:{milissegundos:03d}\n"

            elif opcao == "3":
                inicio = time.perf_counter()
                tempo_percorrido = time.perf_counter() - inicio
                print("\n=== Pressione '0' para pausar o cronômetro ===")
                pause = True

            else:
                print("\n=== Opção inválida. Digite somente 1 ou 2 ===\n")
                tempo_acumulado = tempo_percorrido
                inicio = time.perf_counter() - tempo_acumulado
                print("\n=== Pressione '0' para pauser o cronômetro ===")
                pause = True

def temporizador():
    try:
        horas = int(input("Defina as horas: "))
        minutos = int(input("Defina os minutos: "))
        if minutos > 59 or minutos < 0:
            print("numero invalido")
            return
        segundos = int(input("Defina os segundos: "))
        if segundos > 59 or segundos < 0:
            print("número inválido")
            return
        while True:
            print(f"=== Resta: {horas:02d}:{minutos:02d}:{segundos:02d} ===", end='\r')
            time.sleep(1)

            if segundos == 0:
                if minutos == 0:
                    if horas == 0:
                        print()
                        print("\n === Tempo Acabou ===\n")
                        break
                    horas -= 1
                    minutos = 60
                minutos -= 1
                segundos = 59
            else:
                segundos -= 1
    except ValueError:
        print("\n=== Digite somente números ===\n")

def fuso_horario():
    dicionario_fuso_horarios = {
        "Brasília":ZoneInfo("America/Sao_Paulo"), 
        "Nova York":ZoneInfo("America/New_York"), 
        "Londres":ZoneInfo("Europe/London"), 
        "Paris":ZoneInfo("Europe/Paris"), 
        "Tóquio":ZoneInfo("Asia/Tokyo"), 
        "Sydney":ZoneInfo("Australia/Sydney"), 
        "Dubai":ZoneInfo("Asia/Dubai")}

    for i, f in enumerate(dicionario_fuso_horarios.keys(), start=1):
        print(f"{i} - {f}")
    
    try:
        escolha = int(input("\nQual fuso horário você deseja consultar: "))
        
        if escolha <= 0:
            print("Escolha um número maior que zero")
            return

        items = list(dicionario_fuso_horarios.items())

        local,fuso = items[escolha - 1]

        data = datetime.now(fuso)
        print(f"\n=== {local} ===\n")
        print(f"Data: {data.strftime("%d/%m/%Y")}")
        print(f"Hora: {data.strftime("%H:%M:%S")}\n")
        return
    
    except IndexError:
        print("Erro: numero inválido")
    except ValueError:
        print("Só é permitido números")

def menu():
    print("Bem vindo ao relógio digital")
    while True:
        print("1. Formato 24 horas")
        print("2. Formato 12 horas")
        print("3. Mostrar a data atual")
        print("4. Cronômetro")
        print("5. Temporizador")
        print("6. Escolher fuso horário")
        print("7. Sair")

    
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            mostra_relogio_24h()
        elif opcao == "2":
            mostra_relogio_12()
        elif opcao == "3":
            print(mostrar_data_atual())
        elif opcao == "4":
            print(cronometro_progressivo())
        elif opcao == "5":
            temporizador()
        elif opcao == "6":
            fuso_horario()
        elif opcao == "7":
            print("Encerrando o programa...")
            break
        else:
            print("=== Opção inválida ===")

if __name__ == "__main__":
    menu()