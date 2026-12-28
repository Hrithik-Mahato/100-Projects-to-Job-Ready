import express from 'express';
import { logEntry } from './logic.mjs';
export function createApp() {
const app=express(); const store=new Map();
app.use(express.json({limit:'16kb'}));
let sequence=0;
app.use((req,res,next)=>{const start=Date.now();res.on('finish',()=>{store.set(++sequence,logEntry(req.method,req.path,res.statusCode,start,Date.now()));if(store.size>100)store.delete(store.keys().next().value);});next();});
app.get('/ping',(req,res)=>res.json({ok:true}));
app.get('/logs',(req,res)=>res.json([...store.values()]));
app.use((req,res)=>res.status(404).json({error:'Not found'}));
app.use((err,req,res,next)=>{if(res.headersSent)return next(err);res.status(err.status===413?413:400).json({error:'Invalid request'});});
return app;
}

