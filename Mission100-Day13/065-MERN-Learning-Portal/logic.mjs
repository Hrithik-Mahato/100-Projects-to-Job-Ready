export function validate(input) {
  if (!input || typeof input !== "object" || Array.isArray(input)) throw new Error("Object required");
  const name = input.title;
  const value = input.done;
  if (typeof name !== "string" || !name.trim() || name.length > 100) throw new Error("Invalid title");
  if (!(typeof value === "boolean")) throw new Error("Invalid done");
  return { title: name.trim(), done: value };
}
