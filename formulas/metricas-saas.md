# Fórmulas financeiras para SaaS B2B

Definições e fórmulas usadas na planilha e na calculadora deste repositório, com um exemplo numérico de uma empresa fictícia ("SaaS Exemplo"). Valores mensais, em reais. No mês do exemplo a empresa começou com 70 clientes, perdeu 2 e ganhou 12, terminando com 80.

> Use sempre a mesma definição de um mês para o outro. Uma métrica calculada de jeitos diferentes em meses diferentes mostra uma tendência que não existe.

## Caixa

| Métrica | Fórmula | Exemplo |
|---|---|---|
| Burn bruto | Total de saídas de caixa no mês | R$ 78.400 |
| Burn líquido | Saídas do mês − entradas do mês | 78.400 − 40.000 = **R$ 38.400** |
| Runway (meses) | Saldo em caixa ÷ burn líquido | 500.000 ÷ 38.400 ≈ **13 meses** |
| Mês em que o caixa zera | Mês atual + runway | — |

- Burn e runway são métricas de **caixa**: use o que entrou e saiu da conta, não o que foi faturado. Um contrato anual pago à vista entra no caixa de uma vez, mas no MRR conta 1/12 por mês.
- Com crescimento de receita, o runway é calculado mês a mês (é o que faz a [calculadora](../calculadora/)): a receita cresce à taxa informada, as despesas ficam constantes e o runway é o mês em que o saldo chega a zero.
- Burn líquido negativo significa que a empresa gera caixa: o runway não se aplica.

## Receita recorrente

| Métrica | Fórmula | Exemplo |
|---|---|---|
| MRR | Soma das mensalidades recorrentes ativas no fim do mês | R$ 40.000 |
| ARR | MRR × 12 | R$ 480.000 |
| Net new MRR | MRR novo + expansão − contração − cancelado | 6.000 + 1.500 − 500 − 1.200 = **R$ 5.800** |
| ARPA | MRR ÷ clientes ativos | 40.000 ÷ 80 = **R$ 500** |

- Planos anuais entram no MRR divididos por 12. Taxa de setup, consultoria e serviços avulsos ficam fora do MRR.
- Descontos entram: o MRR é o que o cliente paga, não o preço de tabela.

## Retenção

| Métrica | Fórmula | Exemplo |
|---|---|---|
| Churn de clientes (logo churn) | Clientes que cancelaram no mês ÷ clientes no início do mês | 2 ÷ 70 ≈ **2,9%** |
| Churn de receita bruto | (MRR cancelado + contração) ÷ MRR do início do mês | (1.200 + 500) ÷ 34.200 ≈ **5,0%** |
| NRR (retenção líquida de receita) | (MRR inicial + expansão − contração − cancelado) ÷ MRR inicial, sobre os mesmos clientes | (34.200 + 1.500 − 500 − 1.200) ÷ 34.200 ≈ **99,4%** |

- NRR acima de 100% quer dizer que a base existente cresce sozinha, mesmo sem cliente novo.
- Churn mensal de 2,9% equivale a perder cerca de 30% dos clientes em um ano: 1 − (1 − 0,029)^12.

## Eficiência de crescimento

| Métrica | Fórmula | Exemplo |
|---|---|---|
| Margem bruta | (Receita − custo de servir) ÷ receita | (40.000 − 8.000) ÷ 40.000 = **80%** |
| CAC | Gasto de vendas e marketing do período ÷ clientes novos no período | 18.000 ÷ 12 = **R$ 1.500** |
| Payback de CAC (meses) | CAC ÷ (ARPA × margem bruta) | 1.500 ÷ (500 × 0,8) ≈ **3,8 meses** |
| LTV | ARPA × margem bruta ÷ churn mensal de clientes | 500 × 0,8 ÷ 0,029 ≈ **R$ 13.800** |
| LTV ÷ CAC | LTV ÷ CAC | 13.800 ÷ 1.500 ≈ **9,2** |
| Burn multiple | Burn líquido ÷ net new ARR | 38.400 ÷ (5.800 × 12) ≈ **0,55** |

- O custo de servir inclui hospedagem, ferramentas por cliente, gateway de pagamento e o suporte dedicado a clientes.
- Com poucos clientes, LTV é instável: um cancelamento muda muito o churn. Prefira olhar o payback de CAC.
- Burn multiple abaixo de 1 é considerado eficiente; acima de 2 indica que cada real de receita nova está custando caro.

## Resultado

| Métrica | Fórmula |
|---|---|
| DRE gerencial | Receita bruta − impostos sobre receita = receita líquida; − custo de servir = lucro bruto; − despesas operacionais = resultado operacional |
| Ponto de equilíbrio (MRR) | Despesas fixas mensais ÷ margem bruta |
| Regra dos 40 | Crescimento anual da receita (%) + margem operacional (%) ≥ 40 |

Exemplo de ponto de equilíbrio: despesas fixas de R$ 70.400 e margem bruta de 80% pedem um MRR de 70.400 ÷ 0,8 = **R$ 88.000**.

## Impostos no Simples Nacional: fator R

Para muitas atividades de software e serviços de tecnologia no Simples Nacional, o anexo depende do fator R:

```
Fator R = folha de salários dos últimos 12 meses (inclui pró-labore e encargos) ÷ receita bruta dos últimos 12 meses
```

- Fator R de 28% ou mais: tributação pelo **Anexo III**, com alíquota inicial de 6%.
- Abaixo de 28%: **Anexo V**, com alíquota inicial de 15,5%.

O enquadramento depende do CNAE, e as regras mudam com a reforma tributária a partir de 2026. Confirme com seu contador antes de decidir pró-labore ou folha em função do fator R.

## Leitura recomendada

Guias completos, com exemplos e perguntas frequentes, no site da Bel:

- [Burn rate e runway](https://www.belfin.com.br/burn-rate-e-runway/?utm_source=github&utm_medium=referral&utm_campaign=kit-financeiro-saas)
- [Métricas SaaS](https://www.belfin.com.br/metricas-saas/?utm_source=github&utm_medium=referral&utm_campaign=kit-financeiro-saas)
- [CAC e LTV em SaaS](https://www.belfin.com.br/cac-e-ltv-saas/?utm_source=github&utm_medium=referral&utm_campaign=kit-financeiro-saas)
- [Ponto de equilíbrio em SaaS](https://www.belfin.com.br/break-even-saas/?utm_source=github&utm_medium=referral&utm_campaign=kit-financeiro-saas)
- [DRE gerencial para startups](https://www.belfin.com.br/dre-gerencial-startups/?utm_source=github&utm_medium=referral&utm_campaign=kit-financeiro-saas)
- [Impostos no caixa de um SaaS](https://www.belfin.com.br/impostos-no-caixa-saas/?utm_source=github&utm_medium=referral&utm_campaign=kit-financeiro-saas)
- [Todos os guias](https://www.belfin.com.br/guias/?utm_source=github&utm_medium=referral&utm_campaign=kit-financeiro-saas)
