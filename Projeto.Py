times = list()
qtd = 0

while True:
    valido = False
    r = input("Deseja começar o programa? S = Sim N - Não ").strip().upper()
    if r == 'N':
        break
    elif r != 'S':
        print('Digite S ou N.')
        continue
    else:
      while valido == False:
        nometime = input("\nDigite o nome do time: ")
        nometime = nometime.strip()
        if nometime != '':
            valido = True
            dic = {"nome" : nometime,
                    "pontos_partidas" : 0,
                    "total" : 0 ,
                    "vitorias" : 0 ,
                    "aproveitamento" : 0.0
                    }
            qtd += 1
            ponto = tuple()
            pontoT = list()
            soma = 0
            qtdvit = 0
            for cont in range(0,5):
                while True:
                    pon = input(f"\nDigite os pontos da {cont + 1}° partida: ")
                    if pon.strip() not in ('0', '1', '3'):
                        print('Use 0 para derrota, 1 para empate ou 3 para vitória.')
                        continue
                    if pon.strip() in ('0', '1', '3'):
                        intpon = int(pon)
                        if intpon == 3:
                            pontoT.append(intpon)
                            soma += intpon
                            qtdvit += 1
                            break
                        if intpon == 1 or intpon == 0:
                            pontoT.append(intpon)
                            soma += intpon

                            break

            ponto = tuple(pontoT)
            dic["pontos_partidas"] =  ponto
            dic["total"] = soma
            dic["vitorias"] = qtdvit
            dic["aproveitamento"] = (soma / 15) * 100
            times.append(dic)
if qtd:
    # Empates em pontos mantêm a ordem de cadastro.
    classificacao = sorted(range(qtd), key=lambda i: times[i]['total'], reverse=True)
    contCampeao = classificacao[0]
    contMenor = min(range(qtd), key=lambda i: times[i]['total'])
    contvit = max(range(qtd), key=lambda i: times[i]['vitorias'])
    if qtd > 1:
        contViceCampeao = classificacao[1]
    print("=" * 120)
    print("Tabela de Resultados")
    print("=" * 120)
    for time in times:
        print('Time:', time['nome'])
        print('Pontos das partidas:', time['pontos_partidas'])
        print('Total de pontos:', time['total'])
        print('Vitórias:', time['vitorias'])
        print('Aproveitamento: {:.2f}%'.format(time['aproveitamento']))
        print("")
    print("=" * 120)
    if qtd > 1:
        print("Campeão:", times[contCampeao]['nome'], "|| Vice-campeão:", times[contViceCampeao]['nome'])
    else:
        print("Cadastre pelo menos dois times para definir campeão e vice.")
    print("=" * 120)
    print ("Time com Mais Vitórias:", times[contvit]['nome'])
    print("=" * 120)
    print ("Time com Menor Pontuação:", times[contMenor]['nome'])
    print("=" * 120)
