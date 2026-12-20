function search(products, query, maxPrice) {
  if (!Array.isArray(products) || typeof query !== 'string' || !Number.isFinite(maxPrice) || maxPrice < 0) throw new Error('Invalid search');
  const q = query.trim().toLowerCase();
  return products.filter(p => p.name.toLowerCase().includes(q) && p.price <= maxPrice);
}
module.exports = { search };
if (require.main === module) {
  const args = JSON.parse(require("node:fs").readFileSync(process.argv[2] || require("node:path").join(__dirname,"sample.json"), "utf8"));
  console.log(JSON.stringify(search(...args), null, 2));
}
