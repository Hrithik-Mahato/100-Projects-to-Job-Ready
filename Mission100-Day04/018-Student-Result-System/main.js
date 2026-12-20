function result(marks) {
  if (!Array.isArray(marks) || !marks.length || !marks.every(m => Number.isFinite(m) && m >= 0 && m <= 100)) throw new Error('Invalid marks');
  const average = marks.reduce((a,b) => a+b,0) / marks.length;
  const passed = marks.every(m => m >= 40);
  return {average: Number(average.toFixed(2)), passed, grade: !passed ? 'F' : average >= 80 ? 'A' : average >= 60 ? 'B' : 'C'};
}
module.exports = { result };
if (require.main === module) {
  const args = JSON.parse(require("node:fs").readFileSync(process.argv[2] || require("node:path").join(__dirname,"sample.json"), "utf8"));
  console.log(JSON.stringify(result(...args), null, 2));
}
