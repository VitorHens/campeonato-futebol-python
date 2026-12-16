# ⚽ Sistema de Campeonato de Futebol

Programa desenvolvido em **Python** para registrar e analisar o desempenho de times em um campeonato de futebol.

O sistema permite cadastrar equipes e informar a pontuação obtida em **5 partidas**, utilizando a pontuação tradicional do futebol:

- 🟢 Vitória: 3 pontos
- 🟡 Empate: 1 ponto
- 🔴 Derrota: 0 pontos

## 🚀 Funcionalidades

- Cadastro de times
- Registro dos resultados de 5 partidas
- Cálculo da pontuação total
- Contagem de vitórias
- Cálculo do percentual de aproveitamento
- Identificação do campeão e vice-campeão
- Identificação do time com mais vitórias
- Identificação do time com menor pontuação
- Validação dos dados informados pelo usuário

## 🧠 Conceitos utilizados

- Listas
- Tuplas
- Dicionários
- Laços de repetição
- Estruturas condicionais
- Entrada e validação de dados
- Formatação de resultados

## ▶️ Como executar

Com o Python instalado, execute:

```bash
python Projeto.Py
```

O programa funciona pelo terminal e solicita os dados dos times e das partidas de forma interativa.

## Exemplo de classificação

| Equipe | Pontos nas cinco partidas | Total | Vitórias | Aproveitamento |
| --- | --- | ---: | ---: | ---: |
| Azul | 3, 1, 3, 0, 3 | 10 | 3 | 66,67% |
| Verde | 1, 1, 3, 0, 1 | 6 | 1 | 40,00% |

Em [Projeto.Py](Projeto.Py), o aproveitamento divide a pontuação pelos 15 pontos possíveis. Empates na classificação mantêm a ordem de cadastro. O programa só indica campeão e vice com duas ou mais equipes.

## 🎯 Objetivo do projeto

Praticar lógica de programação e estruturas de dados em Python por meio de um sistema simples de análise de resultados esportivos.

---

Desenvolvido por **Vitor Hens**.
