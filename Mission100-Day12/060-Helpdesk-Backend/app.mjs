import express from 'express';
import { queue } from './logic.mjs';
export function createApp() {
const app=express(); const store=new Map();
app.use(express.json({limit:'16kb'}));
let nextId=1;
app.post('/issues',(req,res)=>{const {title,priority}=req.body;if(typeof title!=='string'||!title.trim()||!['high','medium','low'].includes(priority))throw Error('Invalid issue');const issue={id:nextId++,title:title.trim(),priority};store.set(issue.id,issue);res.status(201).json(issue);});
app.get('/queue',(req,res)=>res.json(queue([...store.values()])));
app.delete('/issues/:id',(req,res)=>res.sendStatus(store.delete(Number(req.params.id))?204:404));
app.use((req,res)=>res.status(404).json({error:'Not found'}));
app.use((err,req,res,next)=>{if(res.headersSent)return next(err);res.status(err.status===413?413:400).json({error:'Invalid request'});});
return app;
}

