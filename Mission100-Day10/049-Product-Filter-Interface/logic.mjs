export const search=(items,q,max)=>items.filter(x=>x.name.toLowerCase().includes(q.trim().toLowerCase())&&x.price<=max);

