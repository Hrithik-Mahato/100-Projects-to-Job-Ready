export function validate(input) {
  if (!input || typeof input !== "object" || Array.isArray(input)) throw new Error("Object required");
  const name = input.category;
  const value = input.amount;
  if (typeof name !== "string" || !name.trim() || name.length > 100) throw new Error("Invalid category");
  if (!(Number.isSafeInteger(value) && value >= 0)) throw new Error("Invalid amount");
  return { category: name.trim(), amount: value };
}
