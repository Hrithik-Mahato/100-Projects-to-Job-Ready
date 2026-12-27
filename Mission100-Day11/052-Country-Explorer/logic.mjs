export const select=(rows,q)=>rows.filter(x=>!q||x.region===q);
