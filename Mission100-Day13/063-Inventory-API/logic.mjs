export function validate(input) {
  if (!input || typeof input !== "object" || Array.isArray(input)) throw new Error("Object required");
  const name = input.name;
  const value = input.quantity;
  if (typeof name !== "string" || !name.trim() || name.length > 100) throw new Error("Invalid name");
  if (!(Number.isSafeInteger(value) && value >= 0)) throw new Error("Invalid quantity");
  return { name: name.trim(), quantity: value };
}
