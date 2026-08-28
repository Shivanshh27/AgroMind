import React, { useState } from 'react';
import SoilMetricsForm from '../components/SoilMetricsForm';
import CropRecommendationCard from '../components/CropRecommendationCard';
import { getCropRecommendation } from '../services/api';

export default function Recommendations() {
  const [recommendation, setRecommendation] = useState(null);
  const [loading, setLoading] = useState(false);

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
      <h1 style={{ fontSize: '2.25rem', fontWeight: '800', color: '#ffffff', marginBottom: '8px' }}>
        ML Crop Recommendation Engine
      </h1>
      <p style={{ color: '#94a3b8', marginBottom: '24px' }}>
        Enter Nitrogen, Phosphorus, Potassium, Soil pH, and micro-climate parameters.
      </p>

      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '24px' }}>
        <SoilMetricsForm onSubmit={handlePredict} loading={loading} />
        <div>
          {recommendation && <CropRecommendationCard result={recommendation} />}
        </div>
      </div>
    </div>
  );
}
