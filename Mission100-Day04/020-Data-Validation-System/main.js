function validate(data) {
  if (!data || typeof data !== 'object') throw new Error('Expected object');
  const errors = [];
  if (typeof data.name !== 'string' || data.name.trim().length < 2) errors.push('Name too short');
  if (typeof data.email !== 'string' || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(data.email)) errors.push('Invalid email');
  if (!Number.isInteger(data.age) || data.age < 18 || data.age > 120) errors.push('Invalid age');
  return {valid: errors.length === 0, errors};
}
module.exports = { validate };
if (require.main === module) {
  const args = JSON.parse(require("node:fs").readFileSync(process.argv[2] || require("node:path").join(__dirname,"sample.json"), "utf8"));
  console.log(JSON.stringify(validate(...args), null, 2));
}
