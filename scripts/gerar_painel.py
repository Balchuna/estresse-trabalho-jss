"""Gera a página interativa docs/index.html com as respostas sintéticas.

Mostra um ponto por pessoa, então só aceita data/limpo, que é simulado.
Não existe opção --privado aqui, de propósito.
Se os quadrantes não baterem com resultados/resumo.json, a geração para.
"""
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "src"))

import pandas as pd  # noqa: E402

from jss.analise import calcular_cortes, classificar  # noqa: E402
from jss.pontuacao import calcular_escores  # noqa: E402

AQUI = Path(__file__).parent
INGLES = {"Administrativo": "Administration", "Logística": "Logistics", "Manutenção": "Maintenance",
          "Produção": "Production", "Qualidade": "Quality", "Expedição": "Shipping", "Outros": "Other"}


def montar_dados() -> dict:
    escores = calcular_escores(pd.read_csv(RAIZ / "data/limpo/respostas_limpas.csv"))
    resumo = json.loads((RAIZ / "resultados/resumo.json").read_text(encoding="utf-8"))
    geral = calcular_cortes(escores)
    assert geral == resumo["cortes_mediana"], "cortes não batem com o resumo"
    classificado = classificar(escores, geral)
    validos = classificado[classificado["quadrante"].notna()]
    assert validos["quadrante"].value_counts().to_dict() == resumo["quadrantes_geral"], "quadrantes não batem"
    unidades = sorted(validos["unidade"].unique())
    setores = sorted(validos["setor"].unique())
    locais = [calcular_cortes(escores[escores["unidade"] == u]) for u in unidades]
    return {
        "setores": setores, "setoresEn": [INGLES[s] for s in setores], "apoio": geral["apoio"],
        "cortes": [[c["demanda"], c["controle"]] for c in (geral, *locais)],
        "grupos": sorted({(unidades.index(u), setores.index(s)) for u, s in zip(validos["unidade"], validos["setor"])}),
        "pessoas": sorted([unidades.index(u), setores.index(s), int(d), int(c), int(a)] for u, s, d, c, a in
                          validos[["unidade", "setor", "demanda", "controle", "apoio"]].itertuples(index=False)),
        "sensibilidade": resumo["sensibilidade"],
    }


def montar() -> str:
    dados = montar_dados()
    maior = max(dados.pop("sensibilidade"), key=lambda r: abs(r["geral"] - r["local"]))
    ler = lambda nome: (AQUI / nome).read_text(encoding="utf-8")  # noqa: E731
    pagina = ler("painel.html")
    trocas = {
        "/*CSS*/": ler("pagina.css"), "/*JS*/": ler("pagina.js"),
        "/*DADOS*/": json.dumps(dados, ensure_ascii=False, separators=(",", ":")),
        "<!--TOPO-->": """<header class="topo"><a class="rb" href="https://balchuna.github.io/" aria-label="Rafael Balchuna">RB<i></i></a><span data-en="Workplace stress">Estresse no trabalho</span>
<div class="fim"><a href="https://github.com/Balchuna/estresse-trabalho-jss" data-en="Code">Código</a><span><button data-idioma="pt">PT</button><button data-idioma="en">EN</button></span><button id="tema">Escuro</button></div></header>""",
        "{{N}}": str(len(dados["pessoas"])), "{{DE}}": str(maior["geral"]), "{{PARA}}": str(maior["local"]),
    }
    for marca, valor in trocas.items():
        assert marca in pagina, f"marca {marca} não está no modelo"
        pagina = pagina.replace(marca, valor)
    return pagina


if __name__ == "__main__":
    (RAIZ / "docs/index.html").write_text(montar(), encoding="utf-8", newline="\n")
