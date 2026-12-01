import { test } from "node:test";
import assert from "node:assert/strict";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const { parseNumber, computeRunway } = require("../calculadora/runway.js");

test("lê números no formato brasileiro", () => {
  assert.equal(parseNumber("500.000"), 500000);
  assert.equal(parseNumber("R$ 78.400,50"), 78400.5);
  assert.equal(parseNumber("5%"), 5);
  assert.ok(Number.isNaN(parseNumber("")));
});

test("runway sem crescimento é caixa dividido pelo burn", () => {
  const r = computeRunway({ cash: 500000, revenue: 40000, expenses: 78400 });
  assert.equal(r.netBurn, 38400);
  assert.ok(Math.abs(r.runwayMonths - 500000 / 38400) < 1e-9);
  assert.equal(r.coversWithin36, false);
});

test("crescimento da receita aumenta o runway", () => {
  const flat = computeRunway({ cash: 500000, revenue: 40000, expenses: 78400 });
  const growing = computeRunway({ cash: 500000, revenue: 40000, expenses: 78400, growthPct: 5 });
  assert.ok(growing.coversWithin36 || growing.runwayMonths > flat.runwayMonths);
});

test("receita que cobre as despesas não zera o caixa", () => {
  const r = computeRunway({ cash: 100000, revenue: 90000, expenses: 80000 });
  assert.equal(r.coversWithin36, true);
  assert.equal(r.runwayMonths, null);
});

test("sem caixa o runway é zero", () => {
  assert.equal(computeRunway({ cash: 0, revenue: 0, expenses: 10000 }).runwayMonths, 0);
});
