# Sistema Comparativo da PDAD 2024

Trabalho final de **Algoritmos e Programação de Computadores (APC) — UnB**.
Autora: **Isabela Mundim Santiago** · Desenvolvido em dezembro de 2026.

Programa em Python, com menu em texto, que compara **regiões administrativas
(RAs) do Distrito Federal** em um tema da **PDAD 2024** e gera um **relatório em
PDF** com gráfico de barras.

> 📅 **Apresentação oral: segunda, 14/12/2026.**

## Como rodar

```bash
cd ~/Downloads/"Trabalho final python apc"   # pasta do projeto
python3 -m venv .venv                       # só na primeira vez
source .venv/bin/activate
pip install -r requirements.txt             # só na primeira vez
python3 main.py
```

Nas próximas vezes, basta `cd` até a pasta, `source .venv/bin/activate` e `python3 main.py`.
(No Windows, ative com `.venv\Scripts\activate` e use `python` no lugar de `python3`.)

Requisitos: Python 3.10+, `pandas` e `matplotlib` (`openpyxl` só para abrir o dicionário de variáveis).

## Como usar

```
========== Sistema Comparativo da PDAD 2024 ==========
Tema: (nenhum)
RAs:  (nenhuma)
-------------------------------------------------------
1 - Selecionar tema
2 - Selecionar regiões administrativas
3 - Gerar relatório
0 - Sair
```

1. **Tema:** escolha um dos 5 temas pelo número.
2. **RAs:** digite os números separados por vírgula (`1, 25, 9`), quantas quiser
   (mínimo 2), ou `T` para todas.
3. **Relatório:** o PDF é salvo **na pasta de onde o programa foi executado**, por exemplo
   `relatorio_comparativo_renda_per_capita_plano_piloto_scia_estrutural_2026-12-14.pdf`.

| # | Tema | Área |
|---|---|---|
| 1 | Renda domiciliar per capita | Renda |
| 2 | Moradores com plano de saúde | Saúde |
| 3 | Adultos (25+) com ensino superior completo | Educação |
| 4 | Trabalhadores que levam mais de 1 hora até o trabalho | Transporte |
| 5 | Domicílios ligados à rede de esgoto | Moradia e saneamento |

Todos os valores são **estimativas ponderadas pelo peso amostral**, só com domicílios do DF.
Exemplos de relatórios gerados estão em [`exemplos/`](exemplos/).

## Estrutura

```
.
├── main.py                  ← o programa (6 partes comentadas)
├── requirements.txt
├── dados/
│   ├── README.md            ← arquivos, códigos das RAs, armadilhas dos dados
│   ├── moradores.csv
│   ├── domicilios.csv
│   └── dicionario_de_variaveis_pdada_2024_público.xlsx
├── exemplos/                ← PDFs gerados pelo programa
└── docs/
    ├── ESPECIFICACAO.md     ← o que o professor pediu + checklist
    ├── EXPLICACAO_DO_CODIGO.md ← como o código funciona, perguntas prováveis, roteiro
    ├── TEMAS.md             ← temas, colunas e valores de referência
    ├── GUIA_PANDAS_PDAD.md  ← resumo do guia de pandas do professor
    └── originais/           ← transcrição do áudio e PDF do professor
```

## Status

- [x] Organização da pasta e documentação
- [x] 5 temas definidos e validados nos dados
- [x] Menu, seleção de tema e seleção de RAs (**bônus: N RAs**)
- [x] Cálculos ponderados por tema
- [x] Geração do PDF (cabeçalho + gráfico + legenda)
- [x] Testes com entradas inválidas, 2, 4, 6, 8 e 35 RAs
- [ ] Rodar no próprio computador (conferir data/hora local no PDF)
- [ ] Subir no GitHub
- [ ] Preparar a apresentação (roteiro em `docs/EXPLICACAO_DO_CODIGO.md`)

## Dados

PDAD 2024 — IPEDF ([pdad.ipe.df.gov.br](https://pdad.ipe.df.gov.br)), microdados
públicos. Detalhes em [`dados/README.md`](dados/README.md).
