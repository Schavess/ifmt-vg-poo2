# Apostila de POO II e os exemplos dos capítulos

- **A apostila:** [`Apostila_POO_II_Python_Django_Aluno.pdf`](Apostila_POO_II_Python_Django_Aluno.pdf) (para ler) e [`.docx`](Apostila_POO_II_Python_Django_Aluno.docx) (editável).
- **Os exemplos dos capítulos 1 a 7** (Python puro) estão em `exemplos/capNN/`. Abra o arquivo e aperte **F5** ("Python: arquivo atual"), ou rode no terminal:

```powershell
cd apostila\exemplos\cap05
python polimorfismo.py
```

## Práticas: complete as lacunas `# TODO`

Cada capítulo de 0 a 7 tem uma **prática** em [`praticas/`](praticas): um arquivo com a classe começada
e **lacunas numeradas** (`# TODO 1`, `# TODO 2`...). Você completa na ordem e roda o arquivo (**F5**):
no fim dele, a **conferência automática** mostra o que já está certo.

```
[OK]    TODO 1: guarda nome e preço
[FALTA] TODO 2: descrição formatada  (AttributeError: ...)

Faltam 4 item(ns). Volte aos TODO marcados como [FALTA].
```

Quando aparecer **Tudo certo! Prática concluída.**, a prática está feita.

| Arquivo | Capítulo | O que você completa |
|---|---|---|
| `cap00_aquecimento.py` | Do zero | funções com `return`, `if`, `for`, lista e dicionário |
| `cap01_lanche.py` | Classes e objetos | a classe `Lanche`: atributos, métodos e dois objetos |
| `cap02_garrafa.py` | Encapsulamento | a `Garrafa` com `_volume` e `@property` |
| `cap03_formas.py` | Abstração | `Forma` abstrata, `Retangulo` e `Circulo` |
| `cap04_animais.py` | Herança | `Cachorro` e `Gato` herdando de `Animal`, com `super()` |
| `cap05_personagens.py` | Polimorfismo | `Guerreiro` e `Mago` atacando cada um do seu jeito |
| `cap06_mochila.py` | Composição | a `Mochila` que cria e guarda os seus `Item` |
| `cap07_caixa.py` | Exceções | exceções próprias de um caixa eletrônico |

## Os capítulos 8 a 18

Os capítulos 8 a 18 (Django) usam a Loja do Campus, construída em [`../atividades`](../atividades): cada etapa tem um `molde` com lacunas `# TODO` do mesmo jeito.

| Pasta | Capítulo | Arquivo |
|---|---|---|
| `cap01` | Classes e objetos | `cartao_cantina.py` |
| `cap02` | Encapsulamento e `@property` | `conta_cantina.py` |
| `cap03` | Abstração e classes abstratas | `formas_pagamento.py` |
| `cap04` | Herança e `super()` | `pessoas.py` |
| `cap05` | Polimorfismo | `polimorfismo.py` |
| `cap06` | Composição | `pedido.py` |
| `cap07` | Exceções | `excecoes.py` |
