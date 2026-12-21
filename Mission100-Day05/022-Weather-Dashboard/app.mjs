import { lookup, describe } from './logic.mjs';
const form=document.querySelector('form'),field=document.querySelector('#field'),list=document.querySelector('#list'),status=document.querySelector('#status');
function button(text,action){const b=document.createElement('button');b.type='button';b.textContent=text;b.onclick=action;return b;}
const response=await fetch('./sample.json');if(!response.ok)throw Error('Sample unavailable');const sample=await response.json();
form.onsubmit=async e=>{e.preventDefault();status.textContent='Loading…';try{const response=await fetch('./sample.json');if(!response.ok)throw Error('Request failed');const rows=await response.json();list.textContent=describe(lookup(rows,field.value));status.textContent='Demo data (not live)'}catch(e){status.textContent=e.message}};list.textContent='Enter Chennai or Delhi';
