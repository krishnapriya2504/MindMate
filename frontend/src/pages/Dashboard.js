import React, { useEffect, useState } from 'react';
import MoodTracker from '../components/MoodTracker';
import api from '../services/api';

const Dashboard = () => {
  const [moodHistory, setMoodHistory] = useState([]);

  const fetchMoodHistory = async () => {
    try {
      const response = await api.get('/api/mood/history');
      setMoodHistory(response.data);
    } catch (error) {
      console.error('Failed to fetch mood history:', error);
    }
  };

  useEffect(() => {
    fetchMoodHistory();
  }, []);

  const avgMood =
    moodHistory.length > 0
      ? (
          moodHistory.reduce((sum, m) => sum + m.mood_level, 0) /
          moodHistory.length
        ).toFixed(1)
      : '-';

  const latestMood =
    moodHistory.length > 0
      ? `${moodHistory[moodHistory.length - 1].mood_level}/10`
      : '-';

  return (
    <div className="dashboard">
      <h2>Your Wellness Dashboard</h2>
      <MoodTracker moodHistory={moodHistory} onMoodLogged={fetchMoodHistory} />

      <div className="dashboard-stats">
        <div className="stat-card">
          <h4>Total Check-ins</h4>
          <p className="stat-value">{moodHistory.length}</p>
        </div>
        <div className="stat-card">
          <h4>Average Mood</h4>
          <p className="stat-value">{avgMood}</p>
        </div>
        <div className="stat-card">
          <h4>Latest Mood</h4>
          <p className="stat-value">{latestMood}</p>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
