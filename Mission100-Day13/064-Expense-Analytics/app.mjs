import express from 'express';
import {validate} from './logic.mjs';
export function createApp(store) {
 const app=express(); app.use(express.json({limit:'16kb'}));
 const path='/api/expenses';
 const parse=(req,res,next)=>{try{req.record=validate(req.body);next();}catch(e){res.status(400).json({error:e.message});}};
 app.param('id',(req,res,next,id)=>/^[a-f0-9]{24}$/i.test(id)?next():res.status(400).json({error:'Invalid ID'}));
 app.get(path,async(req,res)=>res.json(await store.list()));
 app.post(path,parse,async(req,res)=>res.status(201).json(await store.add(req.record)));
 app.put(path+'/:id',parse,async(req,res)=>{const row=await store.update(req.params.id,req.record);res.status(row?200:404).json(row||{error:'Not found'});});
 app.delete(path+'/:id',async(req,res)=>{if(await store.remove(req.params.id))res.sendStatus(204);else res.status(404).json({error:'Not found'});});
 app.get('/api/summary',async(req,res)=>res.json(await store.summary()));
 app.use((err,req,res,next)=>res.status(err.status===400?400:500).json({error:'Request failed'}));
 return app;
}
