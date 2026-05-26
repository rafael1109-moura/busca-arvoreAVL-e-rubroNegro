class no:
  def __init__(self, valor, cor="vermelho", noPai=None):
    self.valor = valor
    self.cor = cor
    self.noPai = noPai
    self.esquerda = None
    self.direita = None


class arvoreRubroNegra:
  def __init__(self):
    self.root = None

  # verificar se nó é vermelho
  def eh_vermelho(self, no):
    return no is not None and no.cor == "vermelho"

  # rotação esquerda
  def rotacao_esquerda(self, no):
    no_direito = no.direita
    no.direita = no_direito.esquerda

    if no_direito.esquerda is not None:
      no_direito.esquerda.noPai = no

    no_direito.noPai = no.noPai

    if no.noPai is None:
      self.root = no_direito
    elif no == no.noPai.esquerda:
      no.noPai.esquerda = no_direito
    else:
      no.noPai.direita = no_direito

    no_direito.esquerda = no
    no.noPai = no_direito

  # rotação direita
  def rotacao_direita(self, no):
    no_esquerdo = no.esquerda
    no.esquerda = no_esquerdo.direita

    if no_esquerdo.direita is not None:
      no_esquerdo.direita.noPai = no

    no_esquerdo.noPai = no.noPai

    if no.noPai is None:
      self.root = no_esquerdo
    elif no == no.noPai.direita:
      no.noPai.direita = no_esquerdo
    else:
      no.noPai.esquerda = no_esquerdo

    no_esquerdo.direita = no
    no.noPai = no_esquerdo

  # inserção
  def adicionar(self, valor):
    novo = no(valor)
    pai = None
    atual = self.root

    while atual is not None:
      pai = atual
      if valor < atual.valor:
        atual = atual.esquerda
      else:
        atual = atual.direita

    novo.noPai = pai

    if pai is None:
      self.root = novo
    elif valor < pai.valor:
      pai.esquerda = novo
    else:
      pai.direita = novo

    # corrigir propriedades da rubro-negra
    self.corrigir_insercao(novo)

  # corrigir após inserção
  def corrigir_insercao(self, no):
    while no != self.root and self.eh_vermelho(no.noPai):
      if no.noPai == no.noPai.noPai.esquerda:
        tio = no.noPai.noPai.direita

        # caso 1: tio vermelho
        if self.eh_vermelho(tio):
          no.noPai.cor = "preto"
          tio.cor = "preto"
          no.noPai.noPai.cor = "vermelho"
          no = no.noPai.noPai

        else:
          # caso 2: rotação esquerda
          if no == no.noPai.direita:
            no = no.noPai
            self.rotacao_esquerda(no)

          # caso 3: rotação direita
          no.noPai.cor = "preto"
          no.noPai.noPai.cor = "vermelho"
          self.rotacao_direita(no.noPai.noPai)

      else:
        tio = no.noPai.noPai.esquerda

        if self.eh_vermelho(tio):
          no.noPai.cor = "preto"
          tio.cor = "preto"
          no.noPai.noPai.cor = "vermelho"
          no = no.noPai.noPai

        else:
          if no == no.noPai.esquerda:
            no = no.noPai
            self.rotacao_direita(no)

          no.noPai.cor = "preto"
          no.noPai.noPai.cor = "vermelho"
          self.rotacao_esquerda(no.noPai.noPai)

    self.root.cor = "preto"

  # buscar valor
  def buscar(self, valor):
    atual = self.root
    while atual is not None:
      if valor == atual.valor:
        return atual
      elif valor < atual.valor:
        atual = atual.esquerda
      else:
        atual = atual.direita
    return None

  # mínimo
  def minimo(self, no):
    while no.esquerda is not None:
      no = no.esquerda
    return no

  # máximo
  def maximo(self, no):
    while no.direita is not None:
      no = no.direita
    return no

  # transplante (usado na remoção)
  def transplantar(self, u, v):
    if u.noPai is None:
      self.root = v
    elif u == u.noPai.esquerda:
      u.noPai.esquerda = v
    else:
      u.noPai.direita = v

    if v is not None:
      v.noPai = u.noPai

  # remover nó
  def remover(self, valor):
    no = self.buscar(valor)
    if no is None:
      return

    if no.esquerda is None:
      self.transplantar(no, no.direita)
    elif no.direita is None:
      self.transplantar(no, no.esquerda)
    else:
      sucessor = self.minimo(no.direita)

      if sucessor.noPai != no:
        self.transplantar(sucessor, sucessor.direita)
        sucessor.direita = no.direita
        sucessor.direita.noPai = sucessor

      self.transplantar(no, sucessor)
      sucessor.esquerda = no.esquerda
      sucessor.esquerda.noPai = sucessor

