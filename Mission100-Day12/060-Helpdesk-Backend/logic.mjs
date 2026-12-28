export function queue(items) {
  const rank={high:0,medium:1,low:2};
  return [...items].sort((a,b)=>rank[a.priority]-rank[b.priority]||a.id-b.id);
}

