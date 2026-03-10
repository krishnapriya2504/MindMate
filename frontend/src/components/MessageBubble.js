import React from 'react';

const MessageBubble = ({ message }) => {
  return (
    <div className={`message-bubble ${message.sender}`}>
      <div className="bubble-content">
        <p>{message.text}</p>
        {message.emotion && message.sender === 'bot' && (
          <span className="emotion-tag">{message.emotion}</span>
        )}
      </div>
    </div>
  );
};

export default MessageBubble;
