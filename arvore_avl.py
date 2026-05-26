class no:
  def __init__(self, valor, noPai = None):
    self.valor = valor
    self.noPai = noPai
    self.esquerda = None
    self.direita = None
    self.altura = 1

   #definindo altura direita
  def altura_direita(self):
    return 0 if self.direita is None else self.direita.altura

  #definindo altura esquerda
  def altura_esquerda(self):
    return 0 if self.esquerda is None else self.esquerda.altura

  #definindo fator de balanceamento
  def fator_de_balanceamento(self):
    return self.altura_direita() - self.altura_esquerda()

  #atualizar altura
  def atualizar_altura(self):
    self.altura = 1 + max(self.altura_direita(), self.altura_esquerda())

  def filho_esquerdo(self, no):
    self.esquerda = no
    if no is not None:
      no.noPai = self
    self.atualizar_altura()

  def filho_direito(self, no):
    self.direita = no
    if no is not None:
      no.noPai = self
    self.atualizar_altura()

  def e_pai_esquerdo(self):
    return self.noPai is not None and self.noPai.esquerda == self

  def e_pai_direito(self):
    return self.noPai is not None and self.noPai.direita == self


class arvoreAVL:
  def __init__(self):
    self.root = None
    self.tamanho = 0

  def rotacao_esquerda(self, no):
    # mostra quando a AVL faz rotacao para corrigir o balanceamento
    print(f"[ROTACAO ESQUERDA] no {no.valor}")
    no_direito = no.direita
    no.filho_direito(no_direito.esquerda)
    no_direito.filho_esquerdo(no)
    return no_direito

  def rotacao_direita(self, no):
    # mostra quando a AVL faz rotacao para corrigir o balanceamento
    print(f"[ROTACAO DIREITA] no {no.valor}")
    no_esquerdo = no.esquerda
    no.filho_esquerdo(no_esquerdo.direita)
    no_esquerdo.filho_direito(no)
    return no_esquerdo

  def rebalancear(self, no):
    if no is None:
      return None

    no.atualizar_altura()
    balanceamento = no.fator_de_balanceamento()
    # mostra o fator de balanceamento enquanto a insercao/remocao sobe na arvore
    print(f"[BALANCEAMENTO] no {no.valor}, fator = {balanceamento}")

    # caso esquerda pesada
    if balanceamento < -1:
      # indica que este no precisa ser reequilibrado
      print(f"[REEQUILIBRANDO] no {no.valor} esta pesado para a esquerda")
      if no.esquerda.fator_de_balanceamento() > 0:
        no.esquerda = self.rotacao_esquerda(no.esquerda)
      return self.rotacao_direita(no)

    # caso direita pesada
    if balanceamento > 1:
      # indica que este no precisa ser reequilibrado
      print(f"[REEQUILIBRANDO] no {no.valor} esta pesado para a direita")
      if no.direita.fator_de_balanceamento() < 0:
        no.direita = self.rotacao_direita(no.direita)
      return self.rotacao_esquerda(no)

    return no

  def adicionar(self, valor):
    self.tamanho += 1
    self.root = self._adicionar(self.root, valor, None)

  def _adicionar(self, atual, valor, pai):
    if atual is None:
      return no(valor, pai)

    if valor < atual.valor:
      atual.esquerda = self._adicionar(atual.esquerda, valor, atual)
    else:
      atual.direita = self._adicionar(atual.direita, valor, atual)

    return self.rebalancear(atual)

  # encontrar menor valor (mínimo)
  def minimo(self, no):
    while no.esquerda is not None:
      no = no.esquerda
    return no

  # encontrar maior valor (máximo)
  def maximo(self, no):
    while no.direita is not None:
      no = no.direita
    return no

  # remover nó
  def remover(self, valor):
    self.root = self._remover(self.root, valor)

  def _remover(self, atual, valor):
    if atual is None:
      return None

    if valor < atual.valor:
      atual.esquerda = self._remover(atual.esquerda, valor)

    elif valor > atual.valor:
      atual.direita = self._remover(atual.direita, valor)

    else:
      # caso 1: sem filho
      if atual.esquerda is None and atual.direita is None:
        return None

      # caso 2: um filho
      elif atual.esquerda is None:
        return atual.direita

      elif atual.direita is None:
        return atual.esquerda

      # caso 3: dois filhos
      sucessor = self.minimo(atual.direita)
      atual.valor = sucessor.valor
      atual.direita = self._remover(atual.direita, sucessor.valor)

    return self.rebalancear(atual)
