import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Navbar from './components/Navbar';
import Dashboard from './pages/Dashboard';
import Recommendations from './pages/Recommendations';
import Weather from './pages/Weather';
import ChatWidget from './components/ChatWidget';

export default function App() {
  return (
    <Router>
      <div style={{ minHeight: '100vh', backgroundColor: '#090d16', color: '#f8fafc' }}>
        <Navbar />
        <main style={{ maxWidth: '1200px', margin: '0 auto', padding: '0 24px' }}>
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/recommendations" element={<Recommendations />} />
            <Route path="/weather" element={<Weather />} />
          </Routes>
        </main>
        <ChatWidget />
      </div>
    </Router>
  );
}
