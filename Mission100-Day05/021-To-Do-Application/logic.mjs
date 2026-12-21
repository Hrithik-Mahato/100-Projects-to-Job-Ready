export function add(items,text){text=text.trim();if(!text)throw Error('Task required');return [...items,{text,done:false}];}
export function toggle(items,i){return items.map((x,j)=>j===i?{...x,done:!x.done}:x);}
export function remove(items,i){return items.filter((_,j)=>j!==i);}
