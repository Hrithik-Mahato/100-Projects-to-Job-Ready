import { add, total, money } from './logic.mjs';
const form=document.querySelector('form'),field=document.querySelector('#field'),list=document.querySelector('#list'),status=document.querySelector('#status');
function button(text,action){const b=document.createElement('button');b.type='button';b.textContent=text;b.onclick=action;return b;}
const response=await fetch('./sample.json');if(!response.ok)throw Error('Sample unavailable');const sample=await response.json();
let items=sample;const render=()=>{list.replaceChildren();items.forEach(x=>{const li=document.createElement('li');li.textContent=x.label+': '+money(x.amount);list.append(li)});status.textContent='Total: '+money(total(items))};form.onsubmit=e=>{e.preventDefault();try{items=add(items,field.value,document.querySelector('#amount').value);form.reset();render()}catch(e){status.textContent=e.message}};render();
