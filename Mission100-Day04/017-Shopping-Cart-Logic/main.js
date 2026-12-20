function cartTotal(items) {
  if (!Array.isArray(items)) throw new Error('Expected array');
  return items.reduce((total, item) => {
    if (!Number.isSafeInteger(item.pricePaise) || item.pricePaise < 0 || !Number.isSafeInteger(item.qty) || item.qty < 1) throw new Error('Invalid item');
    const next = total + item.pricePaise * item.qty;
    if (!Number.isSafeInteger(next)) throw new Error('Total too large');
    return next;
  }, 0);
}
module.exports = { cartTotal };
if (require.main === module) {
  const args = JSON.parse(require("node:fs").readFileSync(process.argv[2] || require("node:path").join(__dirname,"sample.json"), "utf8"));
  console.log(JSON.stringify(cartTotal(...args), null, 2));
}
