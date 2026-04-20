from graphviz import Digraph
import re

# -------------------------
# NODO DEL ÁRBOL
# -------------------------
class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izq = None
        self.der = None

# -------------------------
# OPERADORES
# -------------------------
def es_operador(c):
    return c in ['+', '-', '*', '/']


def infija_a_postfija(exp):
    precedencia = {'+':1, '-':1, '*':2, '/':2}
    salida = []
    pila = []

    tokens = re.findall(r'\d+|[()+\-*/]', exp)

    for token in tokens:
        if token.isnumeric():
            salida.append(token)
        elif token == '(':
            pila.append(token)
        elif token == ')':
            while pila and pila[-1] != '(':
                salida.append(pila.pop())
            pila.pop()
        else:
            while (pila and pila[-1] != '(' and
                   precedencia[token] <= precedencia[pila[-1]]):
                salida.append(pila.pop())
            pila.append(token)

    while pila:
        salida.append(pila.pop())

    return salida

# -------------------------
# CONSTRUIR ÁRBOL
# -------------------------
def construir_arbol(postfija):
    pila = []

    for token in postfija:
        if not es_operador(token):
            pila.append(Nodo(token))
        else:
            nodo = Nodo(token)
            nodo.der = pila.pop()
            nodo.izq = pila.pop()
            pila.append(nodo)

    return pila[0]

# -------------------------
# DIBUJAR ÁRBOL (GRAPHVIZ)
# -------------------------
def dibujar_arbol(nodo):
    dot = Digraph()
    contador = [0]

    def nuevo_id():
        contador[0] += 1
        return str(contador[0])

    def recorrer(n, padre=None):
        if n:
            mi_id = nuevo_id()
            dot.node(mi_id, str(n.valor))

            if padre:
                dot.edge(padre, mi_id)

            recorrer(n.izq, mi_id)
            recorrer(n.der, mi_id)

    recorrer(nodo)
    return dot

# -------------------------
# EJECUCIÓN
# -------------------------
expresion = input("Ingresa expresión (ej: 3+5*(2-4)): ")

postfija = infija_a_postfija(expresion)
arbol = construir_arbol(postfija)

grafico = dibujar_arbol(arbol)
grafico.render("arbol_expresion", view=True)