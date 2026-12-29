import React,{useEffect,useState} from 'react';
import {createRoot} from 'react-dom/client';
import './style.css';
function App(){
 const [rows,setRows]=useState([]),[title,setTitle]=useState(''),[error,setError]=useState(''),[busy,setBusy]=useState(false);
 async function request(path='',method='GET',body){const r=await fetch('/api/lessons'+path,{method,headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});if(!r.ok)throw Error('HTTP '+r.status);return r.status===204?null:r.json();}
 async function refresh(){setRows(await request());}
 useEffect(()=>{refresh().catch(e=>setError(e.message));},[]);
 async function change(path,method,body){setBusy(true);setError('');try{await request(path,method,body);await refresh();if(method==='POST')setTitle('');}catch(e){setError(e.message);}finally{setBusy(false);}}
 return <main><h1>Learning portal</h1><form onSubmit={e=>{e.preventDefault();change('','POST',{title,done:false});}}><label>Lesson <input required maxLength={100} value={title} onChange={e=>setTitle(e.target.value)}/></label><button disabled={busy}>Add</button></form><p role="status">{error}</p><p>{rows.filter(r=>r.done).length} / {rows.length} complete</p><ul>{rows.map(r=><li key={r._id}><label><input type="checkbox" checked={r.done} disabled={busy} onChange={e=>change('/'+r._id,'PUT',{title:r.title,done:e.target.checked})}/>{r.title}</label><button disabled={busy} onClick={()=>change('/'+r._id,'DELETE')}>Delete</button></li>)}</ul></main>;
}
createRoot(document.getElementById('root')).render(<App/>);
