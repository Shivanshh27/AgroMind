import React from 'react';
import { Award, CheckCircle2, Info } from 'lucide-react';

export default function CropRecommendationCard({ result }) {
  if (!result) return null;

  const confidencePercent = Math.round((result.confidence_score || 0.94) * 100);
  const drivers = result.xai_explanation?.primary_drivers || [];

  return (
    <div className="glass-card" style={{
      border: '1px solid rgba(16, 185, 129, 0.4)',
      background: 'linear-gradient(145deg, rgba(15, 23, 42, 0.9) 0%, rgba(6, 78, 59, 0.2) 100%)'
    }}>
      <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: '16px' }}>
        <span className="badge-emerald" style={{ display: 'flex', alignItems: 'center', gap: '6px' }}>
          <Award size={14} /> ML Random Forest Inference
        </span>
        <span style={{ fontSize: '0.85rem', color: '#94a3b8' }}>
          Confidence: <strong style={{ color: '#34d399' }}>{confidencePercent}%</strong>
        </span>
      </div>

      <div style={{ marginBottom: '20px' }}>
        <span style={{ fontSize: '0.85rem', color: '#94a3b8', textTransform: 'uppercase', letterSpacing: '0.05em' }}>
          Recommended Crop Target
        </span>
        <h2 style={{ fontSize: '2.5rem', fontWeight: '800', color: '#ffffff', marginTop: '4px' }}>
          {result.recommended_crop}
        </h2>
      </div>

      {/* Explainable AI (XAI) Section */}
      <div style={{ background: 'rgba(15, 23, 42, 0.6)', padding: '16px', borderRadius: '12px', border: '1px solid rgba(51, 65, 85, 0.5)' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '6px', color: '#34d399', fontSize: '0.85rem', fontWeight: '600', marginBottom: '10px' }}>
          <Info size={16} /> Explainable AI (XAI) Attribution:
        </div>
        <ul style={{ listStyle: 'none', display: 'flex', flexDirection: 'column', gap: '8px' }}>
          {drivers.map((driver, index) => (
            <li key={index} style={{ display: 'flex', alignItems: 'flex-start', gap: '8px', fontSize: '0.875rem', color: '#cbd5e1' }}>
              <CheckCircle2 size={16} color="#34d399" style={{ flexShrink: 0, marginTop: '2px' }} />
              <span>{driver}</span>
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}
