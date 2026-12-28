import express from 'express';
import { shorten } from './logic.mjs';
export function createApp() {
const app=express(); const store=new Map();
app.use(express.json({limit:'16kb'}));
app.post('/links', (req,res) => res.status(201).json({code:shorten(store,req.body.url)}));
app.get('/r/:code', (req,res) => store.has(req.params.code) ? res.redirect(302,store.get(req.params.code)) : res.sendStatus(404));
app.use((req,res)=>res.status(404).json({error:'Not found'}));
app.use((err,req,res,next)=>{if(res.headersSent)return next(err);res.status(err.status===413?413:400).json({error:'Invalid request'});});
return app;
}

