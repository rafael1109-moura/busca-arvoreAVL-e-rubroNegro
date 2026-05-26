# Busca com Arvore AVL e Rubro-Negra

Projeto em Python com implementacao de Arvore AVL e Arvore Rubro-Negra.

O arquivo de teste mostra as arvores no terminal, imprime logs de balanceamento e rotacoes da AVL, e tenta gerar uma visualizacao grafica usando Graphviz.

## Arquivos do projeto

- `arvore_avl.py`: implementacao da Arvore AVL.
- `rubro_negro.py`: implementacao da Arvore Rubro-Negra.
- `teste.py`: testes, visualizacao em ASCII, animacao no terminal e desenho com Graphviz.

## Como executar

No terminal, dentro da pasta do projeto, rode:

```bash
python teste.py
```

O teste executa primeiro a Arvore AVL e depois a Arvore Rubro-Negra.

Depois do teste da AVL, o programa pausa com:

```text
Pressione ENTER para iniciar o teste da Rubro-Negra...
```

Essa pausa evita que a informacao da AVL suma rapido demais do terminal.

## Visualizacao em ASCII

A funcao abaixo imprime a arvore no terminal:

```python
mostrar_arvore(arvore.root)
```

Ela mostra:

- `Raiz`: no principal da arvore.
- `E`: filho da esquerda.
- `D`: filho da direita.
- `vazio`: quando nao existe filho naquela direcao.

Na Rubro-Negra, a cor tambem aparece ao lado do valor:

```text
Raiz: 20 (preto)
    E: 10 (vermelho)
    D: 30 (preto)
```

## Animacao no terminal

A funcao abaixo insere valores um por um:

```python
animar_insercoes(arvore, valores, "=== INSERCAO ARVORE AVL ===")
```

A cada insercao, ela:

- limpa o terminal;
- mostra o valor inserido;
- imprime a arvore atual;
- espera alguns segundos antes da proxima insercao.

O tempo de espera fica no parametro `delay`:

```python
animar_insercoes(arvore, valores, "Titulo", delay=1.5)
```

## Logs da AVL

Durante insercoes e remocoes, a AVL mostra:

```text
[BALANCEAMENTO] no 20, fator = 2
[REEQUILIBRANDO] no 20 esta pesado para a direita
[ROTACAO DIREITA] no 40
[ROTACAO ESQUERDA] no 20
```

Essas mensagens ajudam a entender quando a arvore esta sendo reequilibrada.

## Graphviz

A funcao abaixo tenta gerar uma imagem `.png` da arvore:

```python
desenhar_arvore(arvore.root, "arvore_avl")
```

Se tudo estiver instalado corretamente, serao gerados arquivos como:

```text
arvore_avl.png
arvore_rubro_negra.png
```

Na Rubro-Negra, os nos vermelhos aparecem em vermelho e os nos pretos aparecem em preto.

## Instalando Graphviz

Instale o pacote Python:

```bash
pip install graphviz
```

No Windows, tambem e necessario instalar o programa Graphviz:

```text
https://graphviz.org/download/
```

Depois, adicione a pasta `bin` do Graphviz ao PATH do Windows. Normalmente ela fica em:

```text
C:\Program Files\Graphviz\bin
```

Se o executavel `dot` nao for encontrado, o programa nao quebra. Ele salva um arquivo `.dot`, por exemplo:

```text
arvore_avl.dot
arvore_rubro_negra.dot
```

Esses arquivos podem ser usados depois, quando o Graphviz estiver instalado.

## Funcoes principais adicionadas

```python
limpar_terminal()
```

Limpa o terminal usando `cls` no Windows ou `clear` em outros sistemas.

```python
pausar_terminal()
```

Pausa o programa ate o usuario pressionar ENTER.

```python
mostrar_arvore(no, nivel=0, prefixo="Raiz: ")
```

Mostra a arvore em formato hierarquico no terminal.

```python
desenhar_arvore(no, nome_arquivo="arvore")
```

Gera uma visualizacao grafica com Graphviz.

```python
animar_insercoes(arvore, valores, titulo, delay=1.5)
```

Mostra as insercoes passo a passo no terminal.
