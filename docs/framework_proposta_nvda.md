# Proposta de Framework — *Stress Testing* de Crédito da NVIDIA

**Autor:** Américo Serra · **Estado:** proposta para debate (v1 · dados corrigidos) · **Dados:** SEC EDGAR (XBRL)

> Documento de trabalho para acordar o **framework** antes de produzir o relatório final.
> Todos os números são preliminares e servem só para ilustrar o desenho — ver *Itens de
> integridade de dados* antes de qualquer valor ir a comité.

---

## 0. Objetivo

Relatório de risco de crédito **exclusivamente para a NVIDIA** que responde a três perguntas:

1. **A partir de que nível de dívida** é que a qualidade creditícia começa a deteriorar-se?
2. **A partir de que nível de receita** (queda) é que se deteriora?
3. Como se comportam os **rácios-chave** — alavancagem, Dívida/EBITDA, cobertura de juros,
   FCF/dívida, entre muitos outros — em **4 cenários**?

O framework responde às perguntas 1 e 2 com uma lente de **reverse-stress** (fixamos a fronteira
de rating e resolvemos para o choque que a quebra) e à pergunta 3 com uma **matriz de rácios ×
cenários**. É deliberadamente mais rico em rácios do que o pedido mínimo.

## Princípio central

A história da própria NVIDIA **não contém nenhuma recessão**: mesmo o seu pior trimestre
(percentil 5) corresponde ainda a ~+10%/ano de crescimento. Amostrar percentis da história dá,
por isso, cenários "severos" que continuam em crescimento — inúteis para um comité de crédito.
Os cenários de stress têm de ser **impostos** (narrativos), e cada um é **etiquetado com o
percentil histórico** que lhe corresponde para manter a leitura de probabilidade. É esta a
abordagem **híbrida** que se propõe.

## Snapshot atual (SEC EDGAR, ilustrativo)

| Item | Valor | | Item | Valor |
|---|---|---|---|---|
| Receita (run-rate, últ. trim. ×4) | ~253 mM | | Dívida financeira | 8,5 mM |
| Margem bruta | 73,9% | | Leases | 3,9 mM |
| Capex / receita | 2,7% | | Compromissos de compra | 22,7 mM |
| Dias de inventário (DIO) | 114 d | | Liquidez (caixa + invest. CP) | 50,3 mM |
| Âncora qualitativa | +4,0 notches (score 1,0 → A1) | | **Dívida líquida ajustada (L4)** | **~−15 mM (net cash)** |

> **Integridade de dados:** **(i)** *RESOLVIDO* — a liquidez estava subcaptada (só caixa, 13,2 mM)
> porque a NVDA migrou o tag de investimentos de curto prazo para `DebtSecuritiesCurrent`; com o
> alias corrigido a liquidez passa a ~50 mM (caixa 13 + investimentos 37), logo **net cash**;
> **(ii)** confirmar a fonte dos compromissos de compra (nota "*Commitments and Contingencies*"
> do 10-K vs XBRL); **(iii)** convenção de anualização (run-rate do último trimestre vs *trailing
> twelve months*).

---

## 1. Métrica de qualidade creditícia

Um **score tipo Moody's** (1 = Aaa … 18 = Caa) construído a partir de um **scorecard ponderado
de rácios** mais **uma âncora qualitativa** calibrada uma única vez ao rating efetivo da NVDA
(A1). O modelo é informativo sobre **variações (notches)**, não sobre o nível absoluto.
Deterioração = migração de notches e travessia de fronteiras de rating (A → Baa → Ba).

## 2. Definições de dívida — a escolha é a conclusão

Apresentamos uma **escada** de definições, não um número único, porque para a NVIDIA a definição
adotada muda a conclusão:

| Definição | Composição | Uso no relatório |
|---|---|---|
| D1 | Dívida financeira bruta | referência |
| D4 | D1 + leases + compromissos de compra | **headline bruta ajustada** |
| L4 | D4 − liquidez | **headline líquida ajustada** |

O núcleo usa **D4** e **L4**. A grelha completa de 8 definições (leases dentro/fora ×
compromissos dentro/fora, em bruta e líquida) fica no **anexo avançado**.

## 3. Os 4 cenários (híbrido)

Trajetórias de receita **explícitas**; as variáveis secundárias (margem, capex, DIO, retorno a
acionistas) movem-se por **esperança condicional histórica**, o que preserva o co-movimento
empírico entre volume e margem em vez de o impor. As percentagens abaixo são **defaults para o
debate**.

| # | Nome | Receita YoY | Narrativa | vs história NVDA |
|---|---|---|---|---|
| S1 | Base | +15% | moderação do hiper-crescimento | ~P50 prospetivo |
| S2 | Abrandamento | 0% (plano) | digestão do capex de IA | abaixo de P05 |
| S3 | Recessão de semicondutores | −15% | ciclo descendente clássico | muito abaixo de P05 |
| S4 | Choque severo | −30% | *pullback* de *hyperscalers* + controlo de exportações | imposto |

**Sobreposição de dívida.** Cada cenário corre também a níveis de **emissão incremental de
dívida** (0 / 50 / 100 / 200 mM USD), o que permite cruzar os **dois eixos** — receita × dívida
— na mesma vista e responder às perguntas 1 e 2 em conjunto.

## 4. Taxonomia de rácios (muito além dos ~4 pedidos)

Cada rácio é mostrado com as suas **fronteiras de rating Moody's** (Aaa … B), para que a
deterioração seja visível rácio a rácio. São ~24 rácios em 6 famílias:

| Família | Rácios |
|---|---|
| **Alavancagem** | Dívida/EBITDA · Dívida líq./EBITDA · Dívida/Capital · Dívida/Ativo |
| **Cobertura de juros** | EBITDA/Juros · EBITA/Juros · EBIT/Juros · (EBITDA−capex)/Juros · FFO/Juros |
| **Fluxo de caixa / serviço de dívida** | FCF/Dívida · FFO/Dívida · CFO/Dívida · RCF/Dívida líq. · DCF/Dívida · FCF/Resultado |
| **Liquidez** | Liquidez/Dívida · Liquidez/Dívida CP · Meses de caixa |
| **Margem / eficiência** | Margem EBITA · Margem operacional · Dias de inventário · Compromissos/Receita |
| **Custo / compósito** | Custo da dívida implícito · **Score / Rating Moody's** (*headline*) |

## 5. Pontos de stress — a lente "a partir de que nível"

Para cada rácio-chave e cada fronteira de rating (Baa, Ba) resolvemos numericamente:

- **Ponto de rutura de receita** — a queda mínima de receita que leva o rácio à fronteira,
  mantendo a política financeira constante.
- **Ponto de rutura de dívida** — a emissão mínima de dívida que leva o rácio à fronteira,
  mantendo a receita constante.

A saída é uma **tabela de limiares** mais a identificação da **restrição ativa** (o rácio que
quebra primeiro). No estado atual dos dados (net cash), a restrição ativa é a **Margem EBITA**, e
a fronteira Baa só quebra com uma queda de receita de **−39%/ano** — ou, a receita constante,
com ~**245 mM USD** de emissão de dívida nova — ou seja, *a receita não é o
risco de crédito da NVIDIA; a política de balanço (emissão de dívida) é*. Complementa-se com uma
**superfície de stress**: o rating implícito sobre a grelha receita × dívida, uma imagem que
responde aos dois eixos de uma só vez.

## 6. Entregáveis do relatório final

- **Matriz rácios × 4 cenários** — a tabela central pedida pelo chefe.
- **Tabelas de pontos de stress** (receita-para-quebrar e dívida-para-quebrar) + restrição ativa.
- **Superfície de stress** + gráficos de rácio-vs-receita e rácio-vs-dívida.
- **Sumário de 1 página** para comité + **apêndice técnico**.

## 7. Módulos avançados (opcionais, em anexo)

Monte Carlo (probabilidade de descer abaixo de cada fronteira, por horizonte) · custo da dívida
**endógeno** (o spread responde ao rating, resolvido por ponto fixo) · grelha completa de 8
definições de dívida · sensibilidade a custos e pressupostos.

## 8. Decisões em aberto para o debate

1. Trajetórias exatas de receita e **horizonte** (3 anos trimestral? 5 anos anual?).
2. **Grelha de rating** (confirmar contra a metodologia Moody's publicada) e âncora-alvo (A1).
3. Qual a definição de dívida **headline** (D4? L4? ambas lado a lado?).
4. **Validação da captura de liquidez** (ver itens de integridade de dados).
5. Tratamento dos **compromissos de compra** — são a maior componente da dívida ajustada.

---

*Nota de implementação: o motor de cálculo (scorecard, cenários, reverse-stress) já existe e foi
validado; a construção do relatório final arranca depois de este framework ser acordado.*
