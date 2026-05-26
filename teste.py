import os
import shutil
import time

from arvore_avl import arvoreAVL
from rubro_negro import arvoreRubroNegra


# limpa o terminal para simular uma animacao simples
def limpar_terminal():
    os.system("cls" if os.name == "nt" else "clear")


# pausa o terminal para o usuario conseguir ler a saida antes da proxima etapa
def pausar_terminal(mensagem="Pressione ENTER para continuar..."):
    input("\n" + mensagem)


# mostra a arvore no terminal usando indentacao por nivel
def mostrar_arvore(no, nivel=0, prefixo="Raiz: "):
    if no is None:
        print(" " * nivel + prefixo + "vazio")
        return

    cor = ""
    if hasattr(no, "cor"):
        cor = f" ({no.cor})"

    print(" " * nivel + prefixo + str(no.valor) + cor)

    if no.esquerda is not None or no.direita is not None:
        mostrar_arvore(no.esquerda, nivel + 4, "E: ")
        mostrar_arvore(no.direita, nivel + 4, "D: ")


# adiciona os nos e ligacoes no objeto do graphviz
def adicionar_no_graphviz(grafo, no):
    if no is None:
        return

    identificador = str(id(no))
    cor = getattr(no, "cor", "preto")

    if cor == "vermelho":
        cor_fundo = "red"
        cor_fonte = "white"
    else:
        cor_fundo = "black"
        cor_fonte = "white"

    grafo.node(
        identificador,
        str(no.valor),
        style="filled",
        fillcolor=cor_fundo,
        fontcolor=cor_fonte,
    )

    if no.esquerda is not None:
        grafo.edge(identificador, str(id(no.esquerda)), label="E")
        adicionar_no_graphviz(grafo, no.esquerda)

    if no.direita is not None:
        grafo.edge(identificador, str(id(no.direita)), label="D")
        adicionar_no_graphviz(grafo, no.direita)


# desenha a arvore em arquivo usando graphviz
def desenhar_arvore(no, nome_arquivo="arvore"):
    try:
        from graphviz import Digraph
        from graphviz.backend.execute import ExecutableNotFound
    except ImportError:
        print("Graphviz nao encontrado. Instale com: pip install graphviz")
        return

    grafo = Digraph()
    grafo.attr("node", shape="circle")

    if no is None:
        grafo.node("vazio", "vazio")
    else:
        adicionar_no_graphviz(grafo, no)

    if shutil.which("dot") is None:
        caminho_dot = nome_arquivo + ".dot"
        grafo.save(caminho_dot)
        print("Executavel 'dot' nao encontrado.")
        print("Instale o Graphviz para Windows e adicione a pasta bin no PATH.")
        print("Download: https://graphviz.org/download/")
        print(f"Arquivo DOT salvo para visualizacao futura: {caminho_dot}")
        return

    try:
        caminho = grafo.render(nome_arquivo, format="png", cleanup=True)
        print(f"Arquivo gerado: {caminho}")
    except ExecutableNotFound:
        caminho_dot = nome_arquivo + ".dot"
        grafo.save(caminho_dot)
        print("Executavel 'dot' nao encontrado.")
        print("Instale o Graphviz para Windows e adicione a pasta bin no PATH.")
        print("Download: https://graphviz.org/download/")
        print(f"Arquivo DOT salvo para visualizacao futura: {caminho_dot}")


# formata o resultado da busca para nao mostrar o endereco do objeto na memoria
def mostrar_resultado_busca(valor, resultado):
    if resultado is None:
        print(f"Buscar {valor}: nao encontrado")
        return

    cor = ""
    if hasattr(resultado, "cor"):
        cor = f", cor = {resultado.cor}"

    print(f"Buscar {valor}: encontrado (valor = {resultado.valor}{cor})")


# insere valores mostrando a arvore apos cada insercao
def animar_insercoes(arvore, valores, titulo, delay=1.5):
    for valor in valores:
        limpar_terminal()
        print(titulo)
        print(f"Inserindo valor: {valor}\n")
        arvore.adicionar(valor)
        mostrar_arvore(arvore.root)
        time.sleep(delay)


def testar_avl():
    arvore = arvoreAVL()

    # inserindo valores com visualizacao no terminal
    valores = [10, 20, 30, 40, 50, 25]
    animar_insercoes(arvore, valores, "=== INSERCAO ARVORE AVL ===")

    print("\n=== TESTE INSERCAO ARVORE AVL ===")
    print("Raiz:", arvore.root.valor)

    # teste minimo e maximo
    print("\n=== TESTE MIN/MAX ===")
    print("Minimo:", arvore.minimo(arvore.root).valor)
    print("Maximo:", arvore.maximo(arvore.root).valor)

    # funcao auxiliar para verificar balanceamento
    def verificar_balanceamento(no):
        if no is None:
            return True

        fb = no.fator_de_balanceamento()
        print(f"No {no.valor}: fator de balanceamento = {fb}")

        if fb < -1 or fb > 1:
            print(f"Desbalanceado no no {no.valor}, fator = {fb}")
            return False

        return verificar_balanceamento(no.esquerda) and verificar_balanceamento(no.direita)

    print("\n=== TESTE BALANCEAMENTO ===")
    if verificar_balanceamento(arvore.root):
        print("Arvore balanceada corretamente")
    else:
        print("Erro no balanceamento")

    # teste remocao folha
    print("\n=== REMOCAO FOLHA (25) ===")
    arvore.remover(25)
    mostrar_arvore(arvore.root)
    print("Raiz apos remocao:", arvore.root.valor)

    # teste remocao no com 1 filho
    print("\n=== REMOCAO NO COM 1 FILHO (50) ===")
    arvore.remover(50)
    mostrar_arvore(arvore.root)
    print("Raiz apos remocao:", arvore.root.valor)

    # teste remocao no com 2 filhos
    print("\n=== REMOCAO NO COM 2 FILHOS (30) ===")
    arvore.remover(30)
    mostrar_arvore(arvore.root)
    print("Raiz apos remocao:", arvore.root.valor)

    # verificar balanceamento final
    print("\n=== BALANCEAMENTO FINAL ===")
    if verificar_balanceamento(arvore.root):
        print("Arvore continua balanceada")
    else:
        print("Erro apos remocoes")

    # percurso em ordem (deve sair ordenado)
    print("\n=== EM ORDEM (ORDENADO) ===")

    def em_ordem(no):
        if no is not None:
            em_ordem(no.esquerda)
            print(no.valor, end=" ")
            em_ordem(no.direita)

    em_ordem(arvore.root)
    print("\n")

    # gera uma imagem da arvore AVL final
    desenhar_arvore(arvore.root, "arvore_avl")
    print("=== FIM DO TESTE AVL ===")
    pausar_terminal("Pressione ENTER para iniciar o teste da Rubro-Negra...")


def testar_arvore_rubro_negra():
    arvore = arvoreRubroNegra()

    # inserindo valores com visualizacao no terminal
    valores = [10, 20, 30, 15, 5, 1, 25]
    animar_insercoes(arvore, valores, "=== INSERCAO RUBRO-NEGRA ===")

    print("\n=== TESTE INSERCAO RUBRO-NEGRA ===")
    mostrar_arvore(arvore.root)

    print("\nBuscando valores existentes:")
    for valor in valores:
        resultado = arvore.buscar(valor)
        mostrar_resultado_busca(valor, resultado)

    print("\nBuscando valores inexistentes:")
    testes = [0, 7, 100]

    for valor in testes:
        resultado = arvore.buscar(valor)
        mostrar_resultado_busca(valor, resultado)

    # gera uma imagem da arvore rubro-negra final
    desenhar_arvore(arvore.root, "arvore_rubro_negra")
    print("=== FIM DO TESTE RUBRO-NEGRA ===")
    pausar_terminal("Pressione ENTER para encerrar...")


# executar teste
testar_avl()
testar_arvore_rubro_negra()
