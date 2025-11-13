import React from "react";
import { BrowserRouter, Routes, Route, Link } from "react-router-dom";
import Home from "./pages/Home";
import Upload from "./pages/Upload";
import Results from "./pages/Results";
import Login from "./pages/Auth";

export default function App(){
  return (
    <BrowserRouter>
      <div className="min-h-screen bg-gray-50">
        <nav className="bg-white shadow">
          <div className="max-w-6xl mx-auto px-4 py-4 flex justify-between">
            <div className="text-xl font-bold">AI Resume Screener</div>
            <div className="space-x-4">
              <Link to="/">Home</Link>
              <Link to="/upload">Upload</Link>
              <Link to="/results">Results</Link>
              <Link to="/login">Login</Link>
            </div>
          </div>
        </nav>
        <main className="max-w-6xl mx-auto p-6">
          <Routes>
            <Route path="/" element={<Home/>} />
            <Route path="/upload" element={<Upload/>} />
            <Route path="/results" element={<Results/>} />
            <Route path="/login" element={<Login/>} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  );
}
