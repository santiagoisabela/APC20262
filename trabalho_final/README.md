# Dados — PDAD 2024 (microdados públicos)

Fonte: **IPEDF** — Pesquisa Distrital por Amostra de Domicílios 2024,
[pdad.ipe.df.gov.br](https://pdad.ipe.df.gov.br). Não é preciso baixar mais nada:
estes já são os **microdados completos**.

## Arquivos

| Arquivo | Uma linha é… | Linhas × colunas | Só DF (`A01uf == 53`) | Peso |
|---|---|---|---|---|
| `moradores.csv` | uma pessoa | 69.542 × 134 | 50.643 | `peso_mor` |
| `domicilios.csv` | uma moradia | 24.845 × 128 | 18.130 | `peso_dom` |
| `dicionario_de_variaveis_pdada_2024_público.xlsx` | uma variável/código | abas `moradores`, `domicilios`, `anexo_1`…`anexo_11` | — | — |

**Formato dos CSVs:** separador `;`, decimal `,`, codificação UTF-8 com BOM →
`pd.read_csv(caminho, sep=";", decimal=",", encoding="utf-8-sig", low_memory=False)`.

**Somando os pesos (só DF):** ≈ 2,98 milhões de moradores e ≈ 1,24 milhão de domicílios.

## Armadilhas

1. **Goiás junto.** Os arquivos incluem 12 municípios do entorno (`A01uf == 52`,
   códigos 5241–5252). Filtrar `A01uf == 53` antes de qualquer conta.
2. **Sentinelas.** `99999` = não se aplica / não divulgado; `88888` = não sabe.
   Tratar como ausente.
3. **Renda com muitos ausentes.** `renda_domiciliar_pc_r` está preenchida em só
   3.565 dos 18.130 domicílios do DF (o resto é `99999`); `renda_ind_r`, em
   26.343 dos 50.643 moradores. Em algumas RAs a amostra de renda fica pequena.
4. **Chave entre as tabelas:** `A01nficha` (único em `domicilios`).
5. **Cidade Estrutural** aparece como **SCIA** (5325). **Área Rural** (5336) não
   é uma RA: fica fora do menu, mas entra no valor do DF inteiro.

## Variáveis mais usadas

| Coluna | Tabela | Significado |
|---|---|---|
| `A01nficha` | ambas | Número da ficha (identifica o domicílio) |
| `A01uf` | ambas | 53 = DF, 52 = Goiás |
| `localidade` | ambas | Código da RA (tabela abaixo) |
| `idade_calculada` | moradores | Idade |
| `escolaridade` | moradores | 1 Sem instrução … 5 Médio completo, 6 Superior incompleto, 7 Superior completo, 8 Sem classificação |
| `G05` | moradores | Possui plano de saúde (1 Sim, 2 Não) |
| `I09_9` | moradores | Transporte mais usado para o trabalho (1 Ônibus, 2 Automóvel, 3 App/táxi, 4 Metrô, 5 Moto, 6 Bicicleta, 7 A pé) |
| `I10` | moradores | Tempo até o trabalho (1 = até 15 min … 4 = até 1h; 5–9 = acima de 1h) |
| `renda_ind_r` | moradores | Renda individual, R$ de jul/2024 |
| `B03` | domicílios | Situação (1 Próprio quitado, 2 Próprio pagando, 3 Alugado, 4–5 Cedido) |
| `B14` | domicílios | Ligado à rede de esgoto (1 Sim, 2 Não) |
| `C05` | domicílios | Internet (1 Própria, 2 Compartilhada, 3 Não) |
| `D15` | domicílios | Recebeu benefício social no último mês (1 Sim, 2 Não) |
| `renda_domiciliar_pc_r` | domicílios | Renda domiciliar per capita, R$ de jul/2024 |

Descrição completa de cada coluna e código: abas `moradores` e `domicilios` do dicionário.

## Códigos das RAs (`localidade`, aba `anexo_1`)

| Código | RA | Código | RA |
|---|---|---|---|
| 5301 | Plano Piloto | 5319 | Candangolândia |
| 5302 | Gama | 5320 | Águas Claras |
| 5303 | Taguatinga | 5321 | Riacho Fundo II |
| 5304 | Brazlândia | 5322 | Sudoeste e Octogonal |
| 5305 | Sobradinho | 5323 | Varjão |
| 5306 | Planaltina | 5324 | Park Way |
| 5307 | Paranoá | 5325 | SCIA (Estrutural) |
| 5308 | Núcleo Bandeirante | 5326 | Sobradinho II |
| 5309 | Ceilândia | 5327 | Jardim Botânico |
| 5310 | Guará | 5328 | Itapoã |
| 5311 | Cruzeiro | 5329 | SIA |
| 5312 | Samambaia | 5330 | Vicente Pires |
| 5313 | Santa Maria | 5331 | Fercal |
| 5314 | São Sebastião | 5332 | Sol Nascente / Pôr do Sol |
| 5315 | Recanto das Emas | 5333 | Arniqueira |
| 5316 | Lago Sul | 5334 | Arapoanga |
| 5317 | Riacho Fundo | 5335 | Água Quente |
| 5318 | Lago Norte | 5336 | Área Rural |
