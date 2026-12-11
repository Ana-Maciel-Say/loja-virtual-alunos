"""Testes "que não testam": exercício da Aula 05.

Todos passam. Prove, alterando o código para uma versão errada, que
eles não protegem nada. Depois reescreva cada um.
"""

import pytest

from carrinho import Carrinho
from descontos.cupom import aplica_cupom
from frete import calcula_frete


def test_aplica_cupom():
    resultado = aplica_cupom(100, "PROMO10")
    # assert resultado == aplica_cupom(100, "PROMO10")

    # test_aplica_cupom compara a função com ela mesma. Isso é sempre verdadeiro, qualquer que seja o resultado. Falta um valor esperado, escrito à mão.
    assert aplica_cupom(100, "PROMO10") == 90


def test_cupom_invalido():
    # try:
    #     aplica_cupom(100, "XYZ")
    # except Exception:
    #     pass

    # Se a função lançar erro, o teste passa. Se não lançar erro nenhum, o teste também passa. Além disso, o except Exception é amplo demais e ignoraria qualquer bug.
    with pytest.raises(ValueError, match="cupom inválido"):
        aplica_cupom(100, "XYZ")
    


def test_frete():
    #assert calcula_frete(total=200, peso=3) is not None

    # test_frete só garante que a função retorna alguma coisa. Se calcula_frete retornar 0, -50 ou "banana", o teste passa.
    assert calcula_frete(total=200, peso=3) == 15.0


def test_total_carrinho():
    c = Carrinho()
    c.adicionar("caneca", preco=30.0, quantidade=2)
    # assert c.total() == c.total()

    # test_total_carrinho tem o mesmo problema do primeiro: c.total() == c.total() é sempre verdadeiro. O teste monta um carrinho com valor conhecido (2 × 30,0) e depois não usa isso.
    assert c.total() == 60.0
