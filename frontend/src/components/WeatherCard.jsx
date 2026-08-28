import React from 'react';
import { CloudSun, Thermometer, Droplets, Wind, AlertCircle } from 'lucide-react';

export default function WeatherCard({ weatherData, advisory }) {
  if (!weatherData) return null;

  return (
    <div className="glass-card">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '20px' }}>
        <div>
          <span style={{ fontSize: '0.85rem', color: '#94a3b8', textTransform: 'uppercase', letterSpacing: '0.05em' }}>
            Current Weather
          </span>
          <h3 style={{ fontSize: '1.5rem', fontWeight: '700', color: '#ffffff', marginTop: '4px' }}>
            {weatherData.city}
          </h3>
        </div>
        <span className="badge-emerald" style={{ display: 'flex', alignItems: 'center', gap: '4px' }}>
          <CloudSun size={14} /> Live Stream
        </span>
      </div>

      {/* Grid Stats */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '16px', marginBottom: '20px' }}>
        <div style={{ background: 'rgba(30, 41, 59, 0.5)', padding: '12px', borderRadius: '12px' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '6px', color: '#f59e0b', fontSize: '0.8rem' }}>
            <Thermometer size={16} /> Temperature
          </div>
          <p style={{ fontSize: '1.25rem', fontWeight: '700', color: '#fff', marginTop: '4px' }}>
            {weatherData.temp}°C
          </p>
        </div>

        <div style={{ background: 'rgba(30, 41, 59, 0.5)', padding: '12px', borderRadius: '12px' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '6px', color: '#06b6d4', fontSize: '0.8rem' }}>
            <Droplets size={16} /> Humidity
          </div>
          <p style={{ fontSize: '1.25rem', fontWeight: '700', color: '#fff', marginTop: '4px' }}>
            {weatherData.humidity}%
          </p>
        </div>

        <div style={{ background: 'rgba(30, 41, 59, 0.5)', padding: '12px', borderRadius: '12px' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '6px', color: '#94a3b8', fontSize: '0.8rem' }}>
            <Wind size={16} /> Wind Speed
          </div>
          <p style={{ fontSize: '1.25rem', fontWeight: '700', color: '#fff', marginTop: '4px' }}>
            {weatherData.wind_speed} m/s
          </p>
        </div>
      </div>

      {/* Irrigation Advisory Badge */}
      {advisory && (
        <div style={{
          background: advisory.status === 'SKIP' ? 'rgba(245, 158, 11, 0.1)' : 'rgba(16, 185, 129, 0.1)',
          border: `1px solid ${advisory.status === 'SKIP' ? 'rgba(245, 158, 11, 0.3)' : 'rgba(16, 185, 129, 0.3)'}`,
          padding: '12px 16px',
          borderRadius: '12px',
          display: 'flex',
          alignItems: 'center',
          gap: '12px'
        }}>
          <AlertCircle size={20} color={advisory.status === 'SKIP' ? '#f59e0b' : '#34d399'} />
          <div>
            <span style={{
              display: 'block',
              fontSize: '0.75rem',
              fontWeight: '700',
              color: advisory.status === 'SKIP' ? '#f59e0b' : '#34d399',
              textTransform: 'uppercase'
            }}>
              Irrigation Advisory: {advisory.status}
            </span>
            <p style={{ fontSize: '0.85rem', color: '#cbd5e1', marginTop: '2px' }}>
              {advisory.message}
            </p>
          </div>
        </div>
      )}
    </div>
  );
}
