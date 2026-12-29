export function validate(input) {
  if (!input || typeof input !== "object" || Array.isArray(input)) throw new Error("Object required");
  const name = input.title;
  const value = input.body;
  if (typeof name !== "string" || !name.trim() || name.length > 100) throw new Error("Invalid title");
  if (!(typeof value === "string" && value.trim().length > 0 && value.length <= 500)) throw new Error("Invalid body");
  return { title: name.trim(), body: value };
}
