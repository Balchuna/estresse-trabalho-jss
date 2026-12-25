import importlib.util
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("gerar_painel", RAIZ / "scripts" / "gerar_painel.py")
painel = importlib.util.module_from_spec(spec)
spec.loader.exec_module(painel)


def test_pagina_publicada_esta_atualizada():
    assert (RAIZ / "docs/index.html").read_text(encoding="utf-8") == painel.montar()


def test_pagina_repete_a_sensibilidade_do_estudo():
    """O corte por unidade, refeito como no navegador, dá os números do resumo."""
    dados = painel.montar_dados()
    for u, linha in enumerate(dados["sensibilidade"]):
        gente = [p for p in dados["pessoas"] if p[0] == u]
        alta = lambda corte: sum(p[2] > corte[0] and p[3] <= corte[1] for p in gente)  # noqa: E731
        assert (alta(dados["cortes"][0]), alta(dados["cortes"][u + 1])) == (linha["geral"], linha["local"])


def test_pagina_so_usa_dado_sintetico():
    assert "privado" not in (RAIZ / "scripts/gerar_painel.py").read_text(encoding="utf-8").split('"""')[2]
