import test from 'node:test';
import assert from 'node:assert/strict';
import {createApp} from './app.mjs';
test('HTTP create, read, update, delete',async()=>{
 let row=null; const id='0123456789abcdef01234567';
 const server=createApp({list:async()=>row?[row]:[],add:async x=>(row={...x,_id:id}),update:async(i,x)=>(row={...x,_id:i}),remove:async()=>{row=null;return true;}}).listen(0,'127.0.0.1');
 await new Promise(r=>server.once('listening',r));
 const url=`http://127.0.0.1:${server.address().port}/api/notes`;
 const body={"title": "Linux", "body": "Practice grep"};
 try{const send=(method,data,path='')=>fetch(url+path,{method,headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});
 assert.equal((await send('POST',{})).status,400);
 assert.equal((await send('POST',body)).status,201);
 assert.equal((await (await fetch(url)).json()).length,1);
 assert.equal((await send('PUT',body,'/'+id)).status,200);
 assert.equal((await fetch(url+'/'+id,{method:'DELETE'})).status,204);
 }finally{await new Promise(r=>server.close(r));}
});
