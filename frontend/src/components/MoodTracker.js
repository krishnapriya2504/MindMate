import React, { useState } from 'react';
import { Line } from 'react-chartjs-2';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
  Filler,
} from 'chart.js';
import api from '../services/api';

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
  Filler
);

const MoodTracker = ({ moodHistory, onMoodLogged }) => {
  const [moodLevel, setMoodLevel] = useState(5);
  const [note, setNote] = useState('');

  const moodEmojis = ['😢', '😞', '😔', '😕', '😐', '🙂', '😊', '😄', '😃', '🤩'];

  const logMood = async () => {
    try {
      await api.post('/api/mood/log', { mood_level: moodLevel, note });
      setNote('');
      setMoodLevel(5);
      if (onMoodLogged) onMoodLogged();
    } catch (error) {
      console.error('Failed to log mood:', error);
    }
  };

  const chartData = {
    labels: moodHistory.map((m) =>
      new Date(m.timestamp).toLocaleDateString()
    ),
    datasets: [
      {
        label: 'Mood Level',
        data: moodHistory.map((m) => m.mood_level),
        borderColor: '#5B8C7B',
        backgroundColor: 'rgba(91, 140, 123, 0.1)',
        fill: true,
        tension: 0.4,
        pointBackgroundColor: '#5B8C7B',
        pointRadius: 6,
        pointHoverRadius: 8,
      },
    ],
  };

  const chartOptions = {
    responsive: true,
    plugins: {
      legend: { display: false },
      title: {
        display: true,
        text: 'Your Mood Over Time',
        font: { size: 16 },
      },
    },
    scales: {
      y: { min: 1, max: 10, ticks: { stepSize: 1 } },
    },
  };

  return (
    <div className="mood-tracker">
      <div className="mood-input-section">
        <h3>How are you feeling right now?</h3>
        <div className="mood-slider">
          <span className="mood-emoji">{moodEmojis[moodLevel - 1]}</span>
          <input
            type="range"
            min="1"
            max="10"
            value={moodLevel}
            onChange={(e) => setMoodLevel(parseInt(e.target.value))}
            className="slider"
          />
          <span className="mood-value">{moodLevel}/10</span>
        </div>
        <textarea
          value={note}
          onChange={(e) => setNote(e.target.value)}
          placeholder="Add a note about how you're feeling (optional)..."
          rows="2"
        />
        <button onClick={logMood} className="log-mood-btn">
          Log Mood
        </button>
      </div>

      {moodHistory.length > 0 && (
        <div className="mood-chart-section">
          <Line data={chartData} options={chartOptions} />
        </div>
      )}
    </div>
  );
};

export default MoodTracker;
