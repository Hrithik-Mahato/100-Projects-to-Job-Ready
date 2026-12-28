export function book(store, slot, name) {
  if (typeof slot !== 'string' || !/^([01]\d|2[0-3]):[0-5]\d$/.test(slot) || typeof name !== 'string' || !name.trim()) throw Error('Invalid booking');
  if(store.has(slot)) return false;
  store.set(slot,name.trim()); return true;
}

