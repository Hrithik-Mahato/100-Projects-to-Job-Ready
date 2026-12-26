import React, {useState} from "react";
import { toggle } from "./logic.mjs";
import sample from "./sample.json";
export default function App() { const [items,setItems]=useState(sample); return <>{items.map(x=><label key={x.id}><input type="checkbox" checked={x.done} onChange={()=>setItems(v=>toggle(v,x.id))}/>{x.title}</label>)}<p>{items.filter(x=>x.done).length} / {items.length} complete</p></>; }

