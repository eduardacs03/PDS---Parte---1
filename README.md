# PDS---Parte---1

# Estudo Dirigido – Parte 1: Sinais e Sistemas Discretos no Tempo

- **Disciplina:** Processamento Digital de Sinais (PDS)
- **Integrantes:** Maria Eduarda Correia Sousa
- **Período / Ano:** 2026

---

## Descrição do Problema
Este repositório contém as simulações computacionais, os scripts de análise, os conjuntos de dados e o relatório técnico referentes à **Parte 1 do Estudo Dirigido de Processamento Digital de Sinais (IFPB – 2026.2)**. O objetivo é investigar os conceitos fundamentais de sinais e sistemas discretos no tempo, abrangendo representação contínua e discreta, amostragem (critério de Nyquist-Shannon), quantização e resolução digital, sequências fundamentais, operações básicas, energia e potência, propriedades de sistemas discretos, sistemas lineares e invariantes no tempo (LTI), resposta ao impulso e convolução discreta.

No **Mini Projeto Integrador**, aborda-se o problema de adquirir e processar digitalmente um sinal de vibração composto por duas componentes senoidais ($5\text{ Hz}$ com amplitude $1,0$ e $15\text{ Hz}$ com amplitude $0,3$) contaminado por ruído gaussiano aditivo ($\sigma = 0,22$). Para solucionar o problema, o sinal contínuo foi amostrado a $f_s = 100\text{ Hz}$ ($T_s = 0,01\text{ s}$), quantizado em resoluções de $4\text{ bits}$ ($16\text{ níveis}$) e $8\text{ bits}$ ($256\text{ níveis}$) e filtrado por um sistema LTI passa-baixas:
- **Filtro LTI Utilizado:** Filtro de média móvel causal de ordem $M = 5$ ($h[n] = \frac{1}{5}$ para $0 \leq n \leq 4$), aplicado via convolução discreta ($y[n] = x_r[n] * h[n]$) para suavizar as flutuações de alta frequência introduzidas pelo ruído.

---

## Ferramenta Computacional Utilizada
- **Linguagem:** Python 3.10+
- **Bibliotecas:**
  - `numpy` (geração de vetores temporais, sequências discretas, ruído gaussiano e convolução `np.convolve`)
  - `matplotlib` (visualização gráfica no domínio contínuo e discreto)
  - `pandas` / `openpyxl` (estruturação e exportação dos dados numéricos em `.csv` e `.xlsx`)

---

## Organização dos Arquivos

```text
PDS-Parte-1/
├── relatorio/
│   └── PDS___Estudo_Dirigido_Parte_1___2026_2.pdf
├── simulacoes/
│   ├── sinais/
│   │   └── sim_sinais.py
│   ├── amostragem/
│   │   └── sim_amostragem.py
│   ├── quantizacao/
│   │   └── sim_quantizacao.py
│   ├── sistemas/
│   │   └── sim_sistemas.py
│   └── convolucao/
│       └── sim_convolucao.py
├── mini-projeto/
│   ├── codigo/
│   │   └── sim_vibracao_lti.py
│   ├── dados/
│   │   ├── dados_mini_projeto.csv
│   │   ├── dados_mini_projeto_separado.csv
│   │   └── dados_mini_projeto_separado.xlsx
│   └── figuras/
│       ├── Figura_11_sinal_vibracao_original.png
│       ├── Figura_12_continuo_amostrado.png
│       ├── Figura_13_quantizacao_4_8bits.png
│       ├── Figura_14_inclusao_ruido.png
│       ├── Figura_15_resposta_impulso_filtro.png
│       └── Figura_16_comparacao_filtragem.png
├── resultados/
│   ├── Figura_01_sinais_continuo_discreto.png
│   ├── Figura_02_amostragem.png
│   ├── Figura_03_quantizacao.png
│   ├── Figura_04_sequencias_fundamentais.png
│   ├── Figura_05_operacoes_sinais.png
│   ├── Figura_06_energia_potencia.png
│   ├── Figura_07_sistemas_discretos.png
│   ├── Figura_08_resposta_impulso.png
│   ├── Figura_09_convolucao_discreta.png
│   └── Figura_10_filtro_media_movel.png
└── README.md
