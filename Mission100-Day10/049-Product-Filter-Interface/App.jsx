import React, {useState} from "react";
import { search } from "./logic.mjs";
import sample from "./sample.json";
export default function App() { const [q,setQ]=useState(''); const [max,setMax]=useState(100); const found=search(sample,q,max); return <><label>Search <input value={q} onChange={e=>setQ(e.target.value)}/></label><label>Budget: {max}<input type="range" min="0" max="200" value={max} onChange={e=>setMax(Number(e.target.value))}/></label>{found.length?<ul>{found.map(x=><li key={x.id}>{x.name}: Rs {x.price}</li>)}</ul>:<p>No products</p>}</>; }

