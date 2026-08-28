import React, { useState, useEffect } from 'react';
import WeatherCard from '../components/WeatherCard';
import { getWeatherAdvisory } from '../services/api';

export default function Weather() {
  const [city, setCity] = useState('New Delhi');
  const [data, setData] = useState(null);

  useEffect(() => {
    fetchWeather(city);
  }, []);

  const fetchWeather = (searchCity) => {
    getWeatherAdvisory(searchCity).then(setData).catch(console.error);
  };

  return (
    <div style={{ padding: '32px 0' }}>
      <h1 style={{ fontSize: '2.25rem', fontWeight: '800', color: '#ffffff', marginBottom: '8px' }}>
        Weather Intelligence & Irrigation Alerts
      </h1>
      <p style={{ color: '#94a3b8', marginBottom: '24px' }}>
        Live OpenWeatherMap streams & automated irrigation decision state machine.
      </p>

      <div style={{ maxWidth: '600px', margin: '0 auto' }}>
        {data && <WeatherCard weatherData={data.weather} advisory={data.advisory} />}
      </div>
    </div>
  );
}
