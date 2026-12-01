# Kit financeiro para SaaS

Planilha modelo, calculadora de runway e fórmulas de métricas para founders de SaaS B2B no Brasil. Tudo em português, gratuito e de código aberto.

Mantido pela [Bel](https://www.belfin.com.br/?utm_source=github&utm_medium=referral&utm_campaign=kit-financeiro-saas), a CFO com IA do founder de SaaS.

## O que tem aqui

| Pasta | Conteúdo |
|---|---|
| [`planilha/`](planilha/) | `modelo-financeiro-saas.xlsx`: premissas, métricas SaaS, fluxo de caixa com runway e DRE gerencial em 12 meses, com fórmulas abertas. `gerar_planilha.py` gera o arquivo do zero. |
| [`calculadora/`](calculadora/) | Calculadora de burn líquido, runway e mês em que o caixa zera. Uma página HTML e um arquivo JavaScript sem dependências. |
| [`formulas/`](formulas/metricas-saas.md) | Definição e fórmula de runway, burn, MRR, ARR, churn, NRR, CAC, LTV, payback, burn multiple, ponto de equilíbrio e fator R, com exemplos em reais. |

## Planilha

Baixe [`planilha/modelo-financeiro-saas.xlsx`](planilha/modelo-financeiro-saas.xlsx) e abra no Excel, LibreOffice ou Google Sheets (Arquivo → Importar). Troque os valores de exemplo da aba **Premissas**; as outras abas recalculam sozinhas.

Os valores que vêm preenchidos são de uma empresa fictícia, a "SaaS Exemplo".

Para gerar o arquivo de novo:

```bash
pip install openpyxl
python3 planilha/gerar_planilha.py
```

## Calculadora de runway

Abra [`calculadora/index.html`](calculadora/index.html) no navegador. O cálculo roda localmente e nenhum dado sai da sua máquina.

Também dá para usar a lógica em outro projeto:

```js
const { computeRunway } = require("./calculadora/runway.js");

computeRunway({ cash: 500000, revenue: 40000, expenses: 78400, growthPct: 0 });
// { netBurn: 38400, runwayMonths: 13.02..., coversWithin36: false }
```

Sem crescimento, o runway é o saldo dividido pelo burn líquido. Com crescimento, a projeção é mês a mês por até 36 meses: a receita cresce à taxa informada e as despesas ficam constantes.

Versão online: [belfin.com.br/calculadora-runway](https://www.belfin.com.br/calculadora-runway/?utm_source=github&utm_medium=referral&utm_campaign=kit-financeiro-saas).

## Testes

```bash
node --test tests/*.mjs
```

## Sem planilha

A planilha funciona enquanto alguém atualiza os números à mão. A [Bel](https://app.belfin.com.br/?utm_source=github&utm_medium=referral&utm_campaign=kit-financeiro-saas) calcula caixa, runway, DRE e métricas de SaaS a partir dos seus extratos, e responde perguntas sobre esses números em português.

## Contribuições

Correções de fórmula, novos exemplos e traduções de termos são bem-vindos. Abra uma issue ou um pull request.

## Aviso

Material educativo. Não é recomendação financeira, contábil ou tributária. Confirme decisões de impostos com seu contador.

## Licença

[MIT](LICENSE).
