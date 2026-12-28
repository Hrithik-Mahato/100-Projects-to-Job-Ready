import express from 'express';
import { book } from './logic.mjs';
export function createApp() {
const app=express(); const store=new Map();
app.use(express.json({limit:'16kb'}));
app.post('/appointments',(req,res)=>book(store,req.body.slot,req.body.name)?res.status(201).json({booked:true}):res.status(409).json({error:'Slot taken'}));
app.get('/appointments',(req,res)=>res.json(Object.fromEntries(store)));
app.use((req,res)=>res.status(404).json({error:'Not found'}));
app.use((err,req,res,next)=>{if(res.headersSent)return next(err);res.status(err.status===413?413:400).json({error:'Invalid request'});});
return app;
}

