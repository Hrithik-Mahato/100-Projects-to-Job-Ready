import React, {useState} from "react";
import { change } from "./logic.mjs";
import sample from "./sample.json";
export default function App() { const [n,setN]=useState(sample.start); return <><p>Count: {n}</p><button onClick={()=>setN(v=>change(v,1))}>Add</button><button onClick={()=>setN(v=>change(v,-1))}>Subtract</button><button onClick={()=>setN(0)}>Reset</button></>; }

