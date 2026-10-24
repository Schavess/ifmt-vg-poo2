"""
Arquivos de texto: abrir, gravar, ler e fechar.

with fecha o arquivo mesmo se der erro no meio. encoding="utf-8" evita
surpresa com acentos no Windows.

Rode: python 02_arquivos.py
"""

from pathlib import Path

# O arquivo nasce ao lado deste script e é apagado no final,
# para a pasta de estudo não encher de exemplo.
caminho = Path(__file__).with_name("_exemplo_recado.txt")

linhas = ["Revisar logs\n", "Testar API\n"]

with caminho.open("w", encoding="utf-8") as arquivo:
    arquivo.writelines(linhas)

with caminho.open("r", encoding="utf-8") as arquivo:
    conteudo = arquivo.read()

print("gravado em", caminho.name)
print(conteudo)

# read().splitlines() tira a quebra de linha de cada item.
print("linhas:", conteudo.splitlines())

# "a" acrescenta no fim. "w" apaga o que já existia e começa de novo.
with caminho.open("a", encoding="utf-8") as arquivo:
    arquivo.write("Documentar\n")

print("depois de acrescentar:", caminho.read_text(encoding="utf-8").splitlines())

caminho.unlink()
print("arquivo de exemplo removido:", not caminho.exists())
