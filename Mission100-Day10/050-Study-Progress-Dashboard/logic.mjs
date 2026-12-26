export const progress=items=>{const total=items.reduce((s,x)=>s+x.total,0);return total?Math.round(100*items.reduce((s,x)=>s+x.done,0)/total):0;}; export const advance=(items,id)=>items.map(x=>x.id===id?{...x,done:Math.min(x.total,x.done+1)}:x);

