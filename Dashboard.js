import React, {useEffect, useState} from 'react';
import axios from 'axios';
export default function Dashboard(){
  const [stats,setStats] = useState(null);
  useEffect(()=>{ fetchStats(); const t = setInterval(fetchStats,3000); return ()=>clearInterval(t); },[]);
  async function fetchStats(){ try{ const r = await axios.get('/api/stats'); setStats(r.data);}catch(e){console.log(e)}}
  async function start(){ await axios.post('/api/start'); }
  async function stop(){ await axios.post('/api/stop'); }
  return (<div>
    <div>
      <button onClick={start}>Start Demo</button>
      <button onClick={stop}>Stop Demo</button>
    </div>
    <pre>{JSON.stringify(stats, null, 2)}</pre>
  </div>);
}
