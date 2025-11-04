import { useEffect, useState } from 'react'

function App() {
  const [health, setHealth] = useState('checking...')

  useEffect(() => {
    fetch('http://localhost:8000/health')
      .then(r => r.json())
      .then(d => setHealth(d.status || 'unknown'))
      .catch(() => setHealth('error'))
  }, [])

  return (
    <div style={{padding: 24, fontFamily:'system-ui'}}>
      <h1>HAIP MVP</h1>
      <p>Backend health: <b>{health}</b></p>
      <ol>
        <li>정기 예방접종 모드</li>
        <li>해외 출국 모드</li>
        <li>이상반응 안내</li>
      </ol>
    </div>
  )
}

export default App