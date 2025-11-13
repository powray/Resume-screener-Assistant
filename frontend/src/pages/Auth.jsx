import React, {useState} from "react";
import axios from "axios";

export default function Login(){
  const [email,setEmail]=useState(""); const [pw,setPw]=useState("");
  const [token,setToken]=useState("");
  async function signup(){
    const r = await axios.post("/api/auth/signup", {email, password: pw, name: ""});
    setToken(r.data.token);
    localStorage.setItem("token", r.data.token);
    alert("Signed up");
  }
  async function login(){
    const r = await axios.post("/api/auth/login", {email, password: pw});
    setToken(r.data.token);
    localStorage.setItem("token", r.data.token);
    alert("Logged in");
  }
  return (
    <div>
      <h2 className="text-xl mb-2">Auth</h2>
      <input className="border p-2 mb-2" placeholder="email" value={email} onChange={e=>setEmail(e.target.value)} />
      <input className="border p-2 mb-2" placeholder="password" type="password" value={pw} onChange={e=>setPw(e.target.value)} />
      <div className="space-x-2">
        <button className="px-4 py-2 bg-blue-600 text-white" onClick={signup}>Signup</button>
        <button className="px-4 py-2 bg-green-600 text-white" onClick={login}>Login</button>
      </div>
      {token && <div className="mt-4">Token saved.</div>}
    </div>
  );
}
