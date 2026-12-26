export const toggle=(items,id)=>items.map(x=>x.id===id?{...x,done:!x.done}:x);

