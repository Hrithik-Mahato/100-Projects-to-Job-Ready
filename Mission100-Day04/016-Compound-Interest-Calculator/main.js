function compound(p, rate, years, n = 1) {
  if (![p, rate, years, n].every(Number.isFinite) || p < 0 || rate < 0 || years < 0 || !Number.isInteger(n) || n < 1) throw new Error('Invalid values');
  const amount = p * (1 + rate / 100 / n) ** (n * years);
  if (!Number.isFinite(amount)) throw new Error('Amount too large');
  return { amount: Number(amount.toFixed(2)), interest: Number((amount - p).toFixed(2)) };
}
module.exports = { compound };
if (require.main === module) {
  const args = JSON.parse(require("node:fs").readFileSync(process.argv[2] || require("node:path").join(__dirname,"sample.json"), "utf8"));
  console.log(JSON.stringify(compound(...args), null, 2));
}
