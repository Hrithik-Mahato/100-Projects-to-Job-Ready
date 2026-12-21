export function add(notes,text){if(!text.trim())throw Error('Note required');return [...notes,text.trim()];}
export function remove(notes,i){return notes.filter((_,j)=>j!==i);}
export function decode(raw,fallback=[]){try{const v=JSON.parse(raw);return Array.isArray(v)&&v.every(x=>typeof x==='string')?v:fallback}catch{return fallback}}
