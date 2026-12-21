export function add(items,label,rupees){const amount=Math.round(Number(rupees)*100);if(!label.trim()||!Number.isSafeInteger(amount)||amount<=0)throw Error('Valid label and positive amount required');return [...items,{label:label.trim(),amount}];}
export function total(items){return items.reduce((sum,x)=>sum+x.amount,0);}
export function money(paise){return `₹${(paise/100).toFixed(2)}`;}
