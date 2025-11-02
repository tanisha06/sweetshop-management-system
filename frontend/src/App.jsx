import React, {useEffect, useState} from 'react'

const API = 'http://localhost:8000'

function App(){
  const [sweets, setSweets] = useState([])
  const [token, setToken] = useState(null)
  const [form, setForm] = useState({username:'', password:''})

  useEffect(()=>{ fetch(`${API}/api/sweets`).then(r=>r.json()).then(setSweets).catch(()=>{}) },[])

  async function register(){
    await fetch(`${API}/api/auth/register`, {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({username:form.username,password:form.password})})
    alert('Registered. Now login.')
  }
  async function login(){
    const fd = new URLSearchParams(); fd.append('username', form.username); fd.append('password', form.password)
    const res = await fetch(`${API}/api/auth/login`, {method:'POST', body: fd})
    const j = await res.json(); setToken(j.access_token)
  }
  async function purchase(id){
    await fetch(`${API}/api/sweets/${id}/purchase`, {method:'POST', headers:{Authorization:`Bearer ${token}`}})
    // refresh
    const r = await fetch(`${API}/api/sweets`); setSweets(await r.json())
  }

  return <div style={{fontFamily:'Arial', padding:20}}>
    <h1>Sweet Shop</h1>
    <div style={{marginBottom:20}}>
      <input placeholder='username' value={form.username} onChange={e=>setForm({...form, username:e.target.value})}/>
      <input placeholder='password' type='password' value={form.password} onChange={e=>setForm({...form, password:e.target.value})}/>
      <button onClick={register}>Register</button>
      <button onClick={login}>Login</button>
    </div>
    <div>
      {sweets.map(s=>(
        <div key={s.id} style={{border:'1px solid #ddd', padding:10, marginBottom:8}}>
          <strong>{s.name}</strong> — {s.category} — ₹{s.price} — Qty: {s.quantity}
          <div><button onClick={()=>purchase(s.id)} disabled={s.quantity<=0 || !token}>Purchase</button></div>
        </div>
      ))}
    </div>
  </div>
}

export default App
