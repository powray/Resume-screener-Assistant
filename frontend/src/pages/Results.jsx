import React, {useEffect, useState} from "react";
import axios from "axios";

export default function Results(){
  const [items,setItems]=useState([]);
  useEffect(()=>{
    async function load(){
      const token = localStorage.getItem("token");
      if(!token) return;
      const r = await axios.get("/api/resumes/list", { headers: {"Authorization": `Bearer ${token}`}});
      setItems(r.data || []);
    }
    load();
  },[]);
  return (
    <div>
      <h2 className="text-xl mb-4">Results</h2>
      {items.length===0 && <p>No resumes yet.</p>}
      <div className="space-y-4">
        {items.map(it=>(
          <div key={it._id} className="bg-white p-4 rounded shadow">
            <div className="flex justify-between"><div className="font-semibold">{it.filename}</div><div>Score: {it.score}</div></div>
            <div className="mt-2"><pre className="whitespace-pre-wrap">{JSON.stringify(it.summary,null,2)}</pre></div>
          </div>
        ))}
      </div>
    </div>
  );
}
