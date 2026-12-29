"""
# PROJETO 2 - CHAT COM MEMÓRIA PERSISTENTE

## Criar um programa que simula um chat via terminal entre usuário e sistema:
- ler o histórico salvo em .txt no início da execução
- exibir todo o histórico antes de iniciar a conversa
- entrar em um loop contínuo de conversa
- gerar uma resposta simples e determinística (sem IA)
- encerrar quando o usuário digitar /stop (ou /sair, como na aula)

## Regras obrigatórias:
- Cada mensagem do usuário e cada resposta são salvas em uma nova linha do .txt
- O histórico não pode ser perdido e é reaproveitado nas próximas execuções
- Em memória, as mensagens são dicionários: {"role": "human" | "ai", "content": "..."}
"""

from pathlib import Path

# O histórico fica na mesma pasta deste arquivo, não importa de onde o programa é executado
ARQUIVO_HISTORICO = Path(__file__).parent / "historico.txt"

COMANDOS_SAIDA = ("/stop", "/sair")

# Como cada role aparece no arquivo e no terminal
NOMES = {"human": "Human", "ai": "AI"}

# Lendo o histórico (no formato "Human: mensagem") e convertendo para dicionários
historico = []
if ARQUIVO_HISTORICO.exists():
    with open(ARQUIVO_HISTORICO, "r", encoding="utf-8") as arquivo:
        linhas = arquivo.read().splitlines()

    historico = [
        {"role": linha.split(": ", 1)[0].lower(), "content": linha.split(": ", 1)[1]}
        for linha in linhas
        if ": " in linha
    ]

# Exibindo o histórico
print("=" * 15 + " HISTÓRICO " + "=" * 15)
for mensagem in historico:
    print(f"{NOMES[mensagem['role']]}: {mensagem['content']}")
print("=" * 41)
print("Digite /stop para encerrar.\n")

# Loop da conversa
entrada_usuario = input("Human: ")

while entrada_usuario.strip().lower() not in COMANDOS_SAIDA:
    # Resposta determinística: os 5 primeiros caracteres da mensagem
    resposta_ia = entrada_usuario[:5]
    print(f"AI: {resposta_ia}")

    novas_mensagens = [
        {"role": "human", "content": entrada_usuario},
        {"role": "ai", "content": resposta_ia},
    ]
    historico.extend(novas_mensagens)

    # Salva a cada troca, para não perder nada se o programa for fechado sem o /stop
    with open(ARQUIVO_HISTORICO, "a", encoding="utf-8") as arquivo:
        for mensagem in novas_mensagens:
            arquivo.write(f"{NOMES[mensagem['role']]}: {mensagem['content']}\n")

    entrada_usuario = input("Human: ")

print("Conversa encerrada.")
