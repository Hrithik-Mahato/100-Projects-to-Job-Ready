export function validate(input) {
  if (!input || typeof input !== "object" || Array.isArray(input)) throw new Error("Object required");
  const name = input.name;
  const value = input.phone;
  if (typeof name !== "string" || !name.trim() || name.length > 100) throw new Error("Invalid name");
  if (!(typeof value === "string" && /^\d{10}$/.test(value))) throw new Error("Invalid phone");
  return { name: name.trim(), phone: value };
}
