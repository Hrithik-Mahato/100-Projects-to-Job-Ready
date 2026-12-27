export async function request(url,options){const r=await fetch(url,options);if(!r.ok)throw Error(`HTTP ${r.status}`);return r.json();}
