import { add, toggle, remove } from './logic.mjs';
const form=document.querySelector('form'),field=document.querySelector('#field'),list=document.querySelector('#list'),status=document.querySelector('#status');
function button(text,action){const b=document.createElement('button');b.type='button';b.textContent=text;b.onclick=action;return b;}
const response=await fetch('./sample.json');if(!response.ok)throw Error('Sample unavailable');const sample=await response.json();
let items=sample; const render=()=>{list.replaceChildren();items.forEach((x,i)=>{const li=document.createElement('li');li.textContent=(x.done?'✓ ':'○ ')+x.text+' ';li.append(button('Toggle',()=>{items=toggle(items,i);render()}),button('Delete',()=>{items=remove(items,i);render()}));list.append(li)})}; form.onsubmit=e=>{e.preventDefault();try{items=add(items,field.value);field.value='';status.textContent='Added';render()}catch(e){status.textContent=e.message}};render();
