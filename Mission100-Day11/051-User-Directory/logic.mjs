export const select=(rows,q)=>rows.filter(x=>x.name.toLowerCase().includes(q.toLowerCase()));
