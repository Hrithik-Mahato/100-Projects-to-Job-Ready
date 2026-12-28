import express from 'express';
import { updateJob } from './logic.mjs';
export function createApp() {
const app=express(); const store=new Map();
app.use(express.json({limit:'16kb'}));
let nextId=1;
app.post('/jobs',(req,res)=>{const company=req.body.company;if(typeof company!=='string'||!company.trim())throw Error('Company required');const job={id:nextId++,company:company.trim(),status:'applied'};store.set(job.id,job);res.status(201).json(job);});
app.get('/jobs',(req,res)=>res.json([...store.values()]));
app.patch('/jobs/:id',(req,res)=>{const job=updateJob(store,Number(req.params.id),req.body.status);return job?res.json(job):res.sendStatus(404);});
app.delete('/jobs/:id',(req,res)=>res.sendStatus(store.delete(Number(req.params.id))?204:404));
app.use((req,res)=>res.status(404).json({error:'Not found'}));
app.use((err,req,res,next)=>{if(res.headersSent)return next(err);res.status(err.status===413?413:400).json({error:'Invalid request'});});
return app;
}

