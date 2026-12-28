export function shorten(store, url) {
  const parsed = new URL(url);
  if (!['http:', 'https:'].includes(parsed.protocol)) throw Error('Invalid URL');
  const code = String(store.size + 1);
  store.set(code, parsed.href); return code;
}

