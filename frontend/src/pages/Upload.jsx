import React, {useState} from "react";
import axios from "axios";

export default function Upload(){
  const [file,setFile]=useState(null);
  const [jd,setJd]=useState("");
  const [res,setRes]=useState(null);

  async function submit(e){
    e.preventDefault();
    const token = localStorage.getItem("token");
    if(!token) return alert("Login first");
    if(!file) return alert("Choose file");
    const fd = new FormData();
    fd.append("file", file);
    fd.append("jd_text", jd);
    const r = await axios.post("/api/resumes/upload", fd, { headers: {"Authorization": `Bearer ${token}`}});
    setRes(r.data);
  }

  return (
    <div>
      <h2 className="text-xl mb-4">Upload Resume</h2>
      <form onSubmit={submit} className="space-y-4">
        <input type="file" onChange={e=>setFile(e.target.files[0])} />
        <textarea className="w-full border p-2" rows={6} placeholder="Paste job description" value={jd} onChange={e=>setJd(e.target.value)} />
        <button className="px-4 py-2 bg-indigo-600 text-white">Upload & Analyze</button>
      </form>
      {res && (
        <div className="mt-6 bg-white p-4 rounded shadow">
          <h3 className="font-semibold">Result</h3>
          <pre className="whitespace-pre-wrap">{JSON.stringify(res,null,2)}</pre>
        </div>
      )}
    </div>
  );
}
