export function updateJob(store,id,status) {
  if(!['applied','interview','rejected','offer'].includes(status)) throw Error('Invalid status');
  if(!store.has(id)) return null;
  const job={...store.get(id),status};store.set(id,job);return job;
}

