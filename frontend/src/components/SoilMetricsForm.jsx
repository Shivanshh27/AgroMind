import React, { useState } from 'react';
import { Sparkles, FlaskConical } from 'lucide-react';

export default function SoilMetricsForm({ onSubmit, loading }) {
  const [formData, setFormData] = useState({
    nitrogen: 90,
    phosphorus: 42,
    potassium: 43,
    temperature: 25.5,
    humidity: 78.0,
    ph: 6.5,
    rainfall: 202.0
  });

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: parseFloat(e.target.value) || 0
    });
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    onSubmit(formData);
  };

  return (
    <form onSubmit={handleSubmit} className="glass-card">
      <div style={{ display: 'flex', alignItems: 'center', gap: '10px', marginBottom: '20px' }}>
        <FlaskConical size={22} color="#34d399" />
        <h3 style={{ fontSize: '1.25rem', fontWeight: '700', color: '#ffffff' }}>
          Input Soil & Climate Metrics
        </h3>
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(2, 1fr)', gap: '16px', marginBottom: '20px' }}>
        <div>
          <label style={{ display: 'block', fontSize: '0.8rem', color: '#94a3b8', marginBottom: '6px' }}>
            Nitrogen (N) - mg/kg
          </label>
          <input
            type="number"
            name="nitrogen"
            value={formData.nitrogen}
            onChange={handleChange}
            className="input-field"
            required
          />
        </div>

        <div>
          <label style={{ display: 'block', fontSize: '0.8rem', color: '#94a3b8', marginBottom: '6px' }}>
            Phosphorus (P) - mg/kg
          </label>
          <input
            type="number"
            name="phosphorus"
            value={formData.phosphorus}
            onChange={handleChange}
            className="input-field"
            required
          />
        </div>

        <div>
          <label style={{ display: 'block', fontSize: '0.8rem', color: '#94a3b8', marginBottom: '6px' }}>
            Potassium (K) - mg/kg
          </label>
          <input
            type="number"
            name="potassium"
            value={formData.potassium}
            onChange={handleChange}
            className="input-field"
            required
          />
        </div>

        <div>
          <label style={{ display: 'block', fontSize: '0.8rem', color: '#94a3b8', marginBottom: '6px' }}>
            Soil pH (0 - 14)
          </label>
          <input
            type="number"
            step="0.1"
            name="ph"
            value={formData.ph}
            onChange={handleChange}
            className="input-field"
            required
          />
        </div>

        <div>
          <label style={{ display: 'block', fontSize: '0.8rem', color: '#94a3b8', marginBottom: '6px' }}>
            Temperature (°C)
          </label>
          <input
            type="number"
            step="0.1"
            name="temperature"
            value={formData.temperature}
            onChange={handleChange}
            className="input-field"
            required
          />
        </div>

        <div>
          <label style={{ display: 'block', fontSize: '0.8rem', color: '#94a3b8', marginBottom: '6px' }}>
            Humidity (%)
          </label>
          <input
            type="number"
            step="0.1"
            name="humidity"
            value={formData.humidity}
            onChange={handleChange}
            className="input-field"
            required
          />
        </div>

        <div style={{ gridColumn: 'span 2' }}>
          <label style={{ display: 'block', fontSize: '0.8rem', color: '#94a3b8', marginBottom: '6px' }}>
            Annual Rainfall (mm)
          </label>
          <input
            type="number"
            step="0.1"
            name="rainfall"
            value={formData.rainfall}
            onChange={handleChange}
            className="input-field"
            required
          />
        </div>
      </div>

      <button type="submit" className="btn-primary" style={{ width: '100%', justifyContent: 'center' }} disabled={loading}>
        <Sparkles size={18} />
        {loading ? 'Executing ML Inference...' : 'Predict Optimal Crop'}
      </button>
    </form>
  );
}
