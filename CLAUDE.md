# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Visão geral

Loja virtual de exemplo (Python ≥ 3.10, sem dependências de runtime) usada no módulo "Especificar e construir com IA". Código, docstrings, nomes e mensagens de erro são em português do Brasil. Mantenha esse padrão.

## Comandos

O ambiente virtual fica em `.venv/` (Windows: `.venv\Scripts\activate`; Git Bash: `source .venv/Scripts/activate`).

```bash
pip install -r requirements.txt                 # pytest + ruff
pytest                                          # todos os testes
pytest tests/test_pedidos.py::test_promo10_da_dez_por_cento   # um teste
ruff check .                                    # lint
ruff format .                                   # formatação (line-length 88)
```

## Arquitetura

- **Imports planos a partir de `src/`**: `pyproject.toml` define `pythonpath = ["src"]`, então os módulos se importam como `from carrinho import Carrinho`, `from descontos.cupom import aplica_cupom` — nunca `from src.…`. Não há pacote instalável.
- **Fluxo do pedido**: `Carrinho.total()` (soma preço × quantidade) → `pedidos.total_pedido()` aplica o cupom opcional (`descontos/cupom.py`) → resultado arredondado. O frete (`frete.calcula_frete`) é calculado **à parte** e não entra em `total_pedido`.
- **Dinheiro**: valores são `float`, mas todo resultado monetário passa por `utils.arredonda_moeda` (Decimal, 2 casas, `ROUND_HALF_UP`). Exibição usa `utils.formata_moeda` (`R$ 1.234,50`).
- **Erros de negócio**: toda exceção de regra de negócio herda de `erros.ErroLoja` (ex.: `CupomInvalido`, `ItemInvalido`). Novas exceções devem ser adicionadas em `src/erros.py`.
- **Cupons**: dicionário `CUPONS` em `descontos/cupom.py` (código → percentual). Códigos são normalizados com `strip().upper()`; código inexistente lança `CupomInvalido`.

## Testes

Testes em `tests/`, funções `test_*` com nomes descritivos em português; o padrão Arrange/Act/Assert aparece nos testes do carrinho.

## Configuração

`.env.example` lista as variáveis (`DATABASE_URL`, `GATEWAY_PAGAMENTO_TOKEN`, `COTACAO_API_URL`); copie para `.env`, que é ignorado pelo git. O código atual ainda não lê essas variáveis.
