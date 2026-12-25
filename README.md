# Workplace Stress by Department

**English** · [Português](README.pt-BR.md)

**Where are the high-strain teams, and how do you report on small groups without exposing anyone?**

A people-analytics pipeline that goes from a messy survey export to a report: cleaning, anonymisation, scoring, segmentation and a comparison between two sites. It uses the short Job Stress Scale, which measures job demand, control and social support.

**All 130 responses are synthetic**, produced by a [seeded script](scripts/gerar_dados.py). The differences between departments were planted. This shows a method, not a finding about any company.

[**Move the cut-off yourself**](https://balchuna.github.io/people/?lang=en) · [Full report](https://balchuna.github.io/people/relatorio.html) · [Notebook](analise.ipynb) · [Scoring method and sources](docs/METODO.md) (the last three in Portuguese)

[![Interactive quadrant: 129 simulated workers by demand and control, with movable cut-offs](docs/quadrante.png)](https://balchuna.github.io/people/?lang=en)

## Two decisions that change the answer

**The cut-off moves people between groups.** "High demand" means above the median. Which median? Switching from one shared median to a median per site reclassifies **24 of 129 people**, and high-strain cases at the second site drop from 19 to 7. To compare sites, both need the same reference, so the report uses the shared one and shows the alternative.

**Small groups identify people.** Four departments had fewer than 5 respondents, 10 people in total. They are pooled into "Other", and the analysis code refuses to output any group smaller than 5, even if someone calls it by mistake. ID, timestamps, e-mail and name are dropped while the file is being read, so no table ever holds them.

## Results on the synthetic data

| Dimension | Site 1 median | Site 2 median | Mann-Whitney p | Effect r | Cronbach's alpha |
|---|---:|---:|---:|---:|---:|
| Demand | 15.0 | 17.0 | 0.12 | -0.16 | 0.81 |
| Control | 17.5 | 15.0 | 0.0002 | 0.39 | 0.87 |
| Support | 19.0 | 21.0 | 0.06 | -0.19 | 0.80 |

34 of 129 people (26%) fall in the high-strain quadrant, concentrated in Shipping (5 of 8) and Production (12 of 26) at the second site. Only control differs clearly between sites, which would point to autonomy before workload.

## Run it

```bash
pip install -r requirements.txt
python scripts/gerar_dados.py      # synthetic raw survey
python scripts/limpar.py           # clean and anonymise
python scripts/analisar.py         # tables and charts in resultados/
python scripts/gerar_relatorio.py  # HTML report
python scripts/gerar_painel.py     # interactive page, synthetic data only
python -m pytest -q
```

CI runs the test suite on Linux (Python 3.11 and 3.13) and Windows. It covers reversed items, the minimum group size, removal of personal columns, and that the published report matches the tables.

## Limits

- Self-reported and cross-sectional: it shows perception at one moment, not cause.
- It is a screening scale. It says where to look and diagnoses no one.
- In groups of 5 to 10 people, one answer moves the percentage a lot.
- "High" and "low" are relative to this group, because the cut is a median.

## Built with

Python, pandas, SciPy, matplotlib, pytest, Jupyter, GitHub Actions.

Code under [MIT](LICENSE). The questionnaire belongs to its authors and its items are not reproduced here: Alves MGM, Chor D, Faerstein E, Lopes CS, Werneck GL. *Rev Saúde Pública*. 2004;38(2):164-171. [doi:10.1590/S0034-89102004000200003](https://doi.org/10.1590/S0034-89102004000200003)
