/* Cálculo de burn e runway da /calculadora-runway. Sem dependências; exportado para testes. */
(function (root) {
  var MAX_MONTHS = 36;

  function parseNumber(value) {
    var s = String(value == null ? "" : value).trim().replace(/[R$\s%]/g, "");
    if (!s) return NaN;
    if (s.indexOf(",") >= 0) s = s.replace(/\./g, "").replace(",", ".");
    else if (/^\d{1,3}(\.\d{3})+$/.test(s)) s = s.replace(/\./g, "");
    return Number(s);
  }

  /** Projeta mês a mês: receita cresce growthPct ao mês, despesas ficam constantes. */
  function computeRunway(input) {
    var cash = input.cash, revenue = input.revenue, expenses = input.expenses;
    var g = (input.growthPct || 0) / 100;
    var netBurn = expenses - revenue;
    if (cash <= 0) return { netBurn: netBurn, runwayMonths: 0, coversWithin36: false };
    var balance = cash;
    for (var m = 1; m <= MAX_MONTHS; m++) {
      var net = expenses - revenue * Math.pow(1 + g, m - 1);
      if (net > 0 && balance - net <= 0) {
        return { netBurn: netBurn, runwayMonths: m - 1 + balance / net, coversWithin36: false };
      }
      balance -= net;
    }
    return { netBurn: netBurn, runwayMonths: null, coversWithin36: true };
  }

  /** Mês/ano em que o caixa zera, contando a partir do mês de `today`. */
  function zeroMonthLabel(runwayMonths, today) {
    var d = new Date(today.getFullYear(), today.getMonth() + Math.floor(runwayMonths), 1);
    var s = d.toLocaleDateString("pt-BR", { month: "long", year: "numeric" });
    return s.charAt(0).toUpperCase() + s.slice(1);
  }

  var api = { parseNumber: parseNumber, computeRunway: computeRunway, zeroMonthLabel: zeroMonthLabel, MAX_MONTHS: MAX_MONTHS };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  root.BelRunway = api;

  if (typeof document === "undefined") return;
  var brl = new Intl.NumberFormat("pt-BR", { style: "currency", currency: "BRL", maximumFractionDigits: 0 });
  var form = document.getElementById("runway-form");
  if (!form) return;
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var f = form.elements;
    var cash = parseNumber(f.cash.value), revenue = parseNumber(f.revenue.value), expenses = parseNumber(f.expenses.value);
    var growth = f.growth.value.trim() ? parseNumber(f.growth.value) : 0;
    var out = document.getElementById("runway-result");
    if ([cash, revenue, expenses, growth].some(function (n) { return isNaN(n); })) {
      out.innerHTML = "<p>Preencha saldo, receita e despesas com números (ex.: 500.000).</p>";
      return;
    }
    var r = computeRunway({ cash: cash, revenue: revenue, expenses: expenses, growthPct: growth });
    var burn = r.netBurn > 0 ? brl.format(r.netBurn) + " por mês" : "Sem burn: a receita atual cobre as despesas";
    var runway, zero;
    if (r.coversWithin36) {
      runway = "Mais de 36 meses";
      zero = "Caixa não zera em 36 meses";
    } else {
      runway = r.runwayMonths.toLocaleString("pt-BR", { maximumFractionDigits: 1 }) + " meses";
      zero = zeroMonthLabel(r.runwayMonths, new Date());
    }
    out.innerHTML = '<dl class="result">' +
      "<dt>Burn líquido mensal</dt><dd data-testid=\"burn\">" + burn + "</dd>" +
      "<dt>Runway</dt><dd data-testid=\"runway\">" + runway + "</dd>" +
      "<dt>Mês estimado em que o caixa zera</dt><dd data-testid=\"zero\">" + zero + "</dd></dl>" +
      '<p class="small">Estimativa: despesas constantes e receita crescendo à taxa informada. Não é recomendação financeira.</p>';
  });
})(typeof window !== "undefined" ? window : globalThis);
