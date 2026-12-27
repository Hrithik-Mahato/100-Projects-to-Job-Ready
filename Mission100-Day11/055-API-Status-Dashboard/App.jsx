import React,{useState,useEffect,useRef} from 'react';
import { count } from './logic.mjs';import {request} from './api.mjs';
export default function App(){const [rows,setRows]=useState([]),[q,setQ]=useState(''),[draft,setDraft]=useState(''),[error,setError]=useState(''),[busy,setBusy]=useState(true);const seq=useRef(0);
async function load(fail=false){const id=++seq.current;setBusy(true);setError('');try{const result=await request('/api/services'+(fail?'?fail=1':''));if(id===seq.current)setRows(result)}catch(e){if(id===seq.current)setError(e.message)}finally{if(id===seq.current)setBusy(false)}}
useEffect(()=>{load();return ()=>{seq.current++}},[]);
return <main><h1>API Status Dashboard</h1><p>Local demo API — sample data</p><button onClick={()=>load()}>Retry / Refresh</button>{busy?<p>Loading...</p>:error?<p role="alert">{error}</p>:<><p>{count(rows)} / {rows.length} healthy</p><ul>{rows.map(x=><li key={x.name}>{x.name}: {x.ok?"UP":"DOWN"}</li>)}</ul><button onClick={()=>load(true)}>Simulate failure</button></>}</main>}
