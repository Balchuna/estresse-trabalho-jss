import pandas as pd
from jss.analise import calcular_cortes, classificar, sensibilidade


def test_cortes_locais_respeitam_minimo_e_validos():
    frame = pd.DataFrame({
        "unidade": ["A"]*6 + ["B"]*4,
        "demanda": [1,2,3,4,5,6,7,8,9,10],
        "controle": [5,4,3,2,1,None,1,2,3,4],
        "apoio": [3]*10,
    })
    dados = classificar(frame, calcular_cortes(frame))
    resultado = sensibilidade(dados)
    assert len(resultado) == 1
    linha = resultado[0]
    assert linha["unidade"] == "A" and linha["n"] == 5
    assert linha["geral"] == 0 and linha["local"] == 2
    assert linha["mudaram"] >= 2
