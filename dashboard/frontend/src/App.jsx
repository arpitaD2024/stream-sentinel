// dashboard/frontend/src/App.jsx
import React, { useEffect, useState } from 'react';
import io from 'socket.io-client';

const socket = io('http://localhost:4000');

function App() {
  const [metrics, setMetrics] = useState({});
  const [alert, setAlert] = useState(null);

  useEffect(() => {
    socket.on('new-data', (data) => {
      if (data.topic === 'system-metrics') setMetrics(data.payload);
      if (data.topic === 'ai-predictions') setAlert(data.payload);
    });
  }, []);

  return (
    <div className="p-8 bg-slate-900 min-h-screen text-white">
      <h1 className="text-3xl font-bold border-b border-slate-700 pb-4">StreamSentinel 📡</h1>
      <div className="grid grid-cols-2 gap-6 mt-8">
        <div className="bg-slate-800 p-6 rounded-lg border border-cyan-500/30">
          <h2 className="text-cyan-400 font-mono">LIVE TELEMETRY</h2>
          <p className="text-5xl mt-4">{metrics.cpu}% <span className="text-xl text-slate-400">CPU</span></p>
        </div>
        <div className={`p-6 rounded-lg border ${alert?.risk_score > 0.7 ? 'bg-red-900/20 border-red-500' : 'bg-slate-800 border-slate-700'}`}>
          <h2 className="text-orange-400 font-mono">AI INSIGHT</h2>
          <p className="mt-4">{alert?.explanation || "Monitoring..."}</p>
          <p className="text-xs mt-2 text-slate-500">Risk Score: {alert?.risk_score}</p>
        </div>
      </div>
    </div>
  );
}
export default App;