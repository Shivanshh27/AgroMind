import React, { useState, useEffect } from 'react';
import WeatherCard from '../components/WeatherCard';
import SoilMetricsForm from '../components/SoilMetricsForm';
import CropRecommendationCard from '../components/CropRecommendationCard';
import { getCropRecommendation, getWeatherAdvisory } from '../services/api';
import { Sprout, ShieldCheck, Cpu } from 'lucide-react';

export default function Dashboard() {
  const [weather, setWeather] = useState(null);
  const [advisory, setAdvisory] = useState(null);
  const [recommendation, setRecommendation] = useState(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    getWeatherAdvisory('New Delhi').then((data) => {
      setWeather(data.weather);
      setAdvisory(data.advisory);
    }).catch((err) => console.error(err));
  }, []);

  const handlePredict = async (formData) => {
    setLoading(true);
    try {
      const res = await getCropRecommendation(formData);
      setRecommendation(res);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ padding: '32px 0' }}>
      {/* Hero Section */}
      <div style={{ marginBottom: '32px' }}>
        <div style={{ display: 'inline-flex', alignItems: 'center', gap: '8px', padding: '6px 14px', background: 'rgba(16, 185, 129, 0.12)', border: '1px solid rgba(16, 185, 129, 0.3)', borderRadius: '20px', color: '#34d399', fontSize: '0.85rem', fontWeight: '600', marginBottom: '12px' }}>
          <Cpu size={16} /> Enterprise ML Decision Engine
        </div>
        <h1 style={{ fontSize: '2.5rem', fontWeight: '800', color: '#ffffff', letterSpacing: '-0.5px' }}>
          Farm Overview & Analytics
        </h1>
        <p style={{ color: '#94a3b8', fontSize: '1.05rem', marginTop: '6px' }}>
          Real-time weather streams, soil chemistry evaluation, and Random Forest crop recommendations.
        </p>
      </div>

      {/* Grid Layout */}
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '24px' }}>
        <div>
          <SoilMetricsForm onSubmit={handlePredict} loading={loading} />
        </div>

        <div style={{ display: 'flex', flexDirection: 'column', gap: '24px' }}>
          {weather && <WeatherCard weatherData={weather} advisory={advisory} />}
          {recommendation ? (
            <CropRecommendationCard result={recommendation} />
          ) : (
            <div className="glass-card" style={{ textAlign: 'center', padding: '40px 20px', color: '#94a3b8' }}>
              <Sprout size={48} color="#334155" style={{ margin: '0 auto 12px' }} />
              <p style={{ fontSize: '1rem', fontWeight: '500' }}>Submit soil metrics on the left form to generate ML recommendations.</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
