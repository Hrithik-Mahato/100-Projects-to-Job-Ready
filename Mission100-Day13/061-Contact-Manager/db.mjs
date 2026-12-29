import { MongoClient, ObjectId } from 'mongodb';
const client = new MongoClient(process.env.MONGO_URL || 'mongodb://127.0.0.1:27017');
await client.connect();
const collection = client.db('mission061').collection('contacts');
export const store = {
 list:()=>collection.find().sort({_id:1}).toArray(),
 add:async x=>{const r=await collection.insertOne(x);return {...x,_id:r.insertedId};},
 update:async(id,x)=>collection.findOneAndUpdate({_id:new ObjectId(id)},{$set:x},{returnDocument:'after'}),
 remove:async id=>(await collection.deleteOne({_id:new ObjectId(id)})).deletedCount===1,
};
