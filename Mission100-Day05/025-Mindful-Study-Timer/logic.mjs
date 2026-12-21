export function remaining(deadline,now){return Math.max(0,Math.ceil((deadline-now)/1000));}
export function duration(value){const n=Number(value);if(!Number.isInteger(n)||n<1||n>3600)throw Error('Enter 1–3600 seconds');return n;}
export function format(n){return `${String(Math.floor(n/60)).padStart(2,'0')}:${String(n%60).padStart(2,'0')}`;}
