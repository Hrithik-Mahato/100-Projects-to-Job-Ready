export const select=(rows,q)=>rows.find(x=>x.login.toLowerCase()===q.trim().toLowerCase());
