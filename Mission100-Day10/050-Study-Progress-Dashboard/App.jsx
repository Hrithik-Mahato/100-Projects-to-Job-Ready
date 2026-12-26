import React, {useState} from "react";
import { progress, advance } from "./logic.mjs";
import sample from "./sample.json";
function Subject({item,onAdvance}) {return <article><h3>{item.name}</h3><progress value={item.done} max={item.total}/><p>{item.done}/{item.total}</p><button disabled={item.done===item.total} onClick={onAdvance}>Add lesson</button></article>;}
export default function App() { const [items,setItems]=useState(sample); return <><h2>Overall: {progress(items)}%</h2>{items.map(x=><Subject key={x.id} item={x} onAdvance={()=>setItems(v=>advance(v,x.id))}/>)}</>; }

