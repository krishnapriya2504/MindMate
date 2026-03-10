import React, { useEffect, useState } from 'react';
import api from '../services/api';

const HistoryPage = () => {
  const [conversations, setConversations] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchHistory = async () => {
      try {
        const response = await api.get('/api/history/conversations');
        setConversations(response.data);
      } catch (error) {
        console.error('Failed to fetch history:', error);
      } finally {
        setLoading(false);
      }
    };
    fetchHistory();
  }, []);

  if (loading) return <div className="loading">Loading conversations...</div>;

  return (
    <div className="history-page">
      <h2>Conversation History</h2>
      {conversations.length === 0 ? (
        <div className="empty-state">
          <p>No conversations yet. Start chatting with MindMate!</p>
        </div>
      ) : (
        <div className="history-list">
          {conversations.map((chat, idx) => (
            <div key={idx} className="history-card">
              <div className="history-user-msg">
                <strong>You:</strong> {chat.user_message}
              </div>
              <div className="history-bot-msg">
                <strong>MindMate:</strong> {chat.bot_response}
              </div>
              <div className="history-timestamp">
                {new Date(chat.timestamp).toLocaleString()}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default HistoryPage;
