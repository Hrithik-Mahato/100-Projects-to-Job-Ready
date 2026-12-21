export function lookup(rows,city){return rows.find(x=>x.city.toLowerCase()===city.trim().toLowerCase())??null;}
export function describe(row){return row?`${row.city}: ${row.temperature} °C, ${row.condition}`:'City not found';}
