import mongoose from 'mongoose';
await mongoose.connect(process.env.MONGO_URL || 'mongodb://127.0.0.1:27017/mission062');
const Note = mongoose.model('Note', new mongoose.Schema({title:{type:String,required:true},body:{type:String,required:true}}, {versionKey:false}));
export const store = { list:()=>Note.find().lean(), add:async x=>(await Note.create(x)).toObject(), update:async(id,x)=>Note.findByIdAndUpdate(id,x,{new:true,runValidators:true}).lean(), remove:async id=>!!(await Note.findByIdAndDelete(id)) };
