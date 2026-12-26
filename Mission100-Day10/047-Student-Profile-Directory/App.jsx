import React, {useState} from "react";
import { initials } from "./logic.mjs";
import sample from "./sample.json";
function Profile({student}) {return <article><strong>{initials(student.name)}</strong><h2>{student.name}</h2><p>{student.course}</p></article>;}
export default function App() { return <section>{sample.map(s=><Profile key={s.id} student={s}/>)}</section>; }

