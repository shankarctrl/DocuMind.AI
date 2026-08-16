import React, { useState } from 'react';
import type { ChatMessage } from '../types';
import { Send, Bot, User, Sparkles, FileText, Globe } from 'lucide-react';

interface ChatAssistantProps {
  messages: ChatMessage[];
  onSendMessage: (text: string) => void;
  isLoading: boolean;
}

export const ChatAssistant: React.FC<ChatAssistantProps> = ({
  messages,
  onSendMessage,
  isLoading,
}) => {
  const [inputText, setInputText] = useState('');

  const handleSend = () => {
    if (!inputText.trim() || isLoading) return;
    onSendMessage(inputText);
    setInputText('');
  };

  const handleKeyDown = (e: React.KeyboardEvent<HTMLInputElement>) => {
    if (e.key === 'Enter') {
      handleSend();
    }
  };

  const samplePrompts = [
    'Why is the employee count contradicted?',
    'What calculation errors exist?',
    'What was the total tax?',
    'Explain the CEO transition',
  ];

  return (
    <div className="panel">
      <div className="panel-header">
        <div className="panel-title-group">
          <Bot size={16} color="var(--color-primary)" />
          <span className="panel-title">Multimodal RAG Assistant</span>
        </div>
        <span className="panel-badge">Grounded</span>
      </div>

      <div className="panel-body" style={{ display: 'flex', flexDirection: 'column', height: '100%' }}>
        {/* Suggested Prompts */}
        <div style={{ display: 'flex', gap: '6px', flexWrap: 'wrap', marginBottom: '8px' }}>
          {samplePrompts.map((prompt, idx) => (
            <button
              key={idx}
              className="btn btn-ghost btn-sm"
              style={{
                fontSize: '11px',
                padding: '3px 8px',
                background: 'var(--bg-surface-elevated)',
                border: '1px solid var(--border-subtle)',
                borderRadius: 'var(--radius-full)',
              }}
              onClick={() => onSendMessage(prompt)}
            >
              <Sparkles size={10} color="var(--color-primary)" />
              {prompt}
            </button>
          ))}
        </div>

        {/* Message Stream */}
        <div className="chat-messages-container">
          {messages.map((msg) => (
            <div key={msg.id} className={`chat-bubble ${msg.sender}`}>
              <div style={{ display: 'flex', alignItems: 'center', gap: '6px', fontSize: '11px', opacity: 0.8, marginBottom: '2px' }}>
                {msg.sender === 'assistant' ? <Bot size={12} /> : <User size={12} />}
                <span>{msg.sender === 'assistant' ? 'DocuMind Intelligence' : 'You'}</span>
                <span style={{ marginLeft: 'auto', fontSize: '10px' }}>{msg.timestamp}</span>
              </div>

              <div style={{ whiteSpace: 'pre-wrap', lineHeight: 1.5 }}>{msg.text}</div>

              {/* Citations */}
              {msg.citations && msg.citations.length > 0 && (
                <div style={{ marginTop: '8px', display: 'flex', flexDirection: 'column', gap: '4px' }}>
                  <span style={{ fontSize: '10px', fontWeight: 700, color: 'var(--text-muted)', textTransform: 'uppercase' }}>
                    Grounded Citations & Evidence
                  </span>
                  {msg.citations.map((cite, cIdx) => (
                    <div key={cIdx} className="chat-citation-card">
                      <div style={{ display: 'flex', alignItems: 'center', gap: '4px' }}>
                        {cite.domain ? <Globe size={10} /> : <FileText size={10} />}
                        <span className="chat-citation-title">
                          {cite.source || cite.domain || 'Document Source'} {cite.page ? `(Page ${cite.page})` : ''}
                        </span>
                      </div>
                      {cite.snippet && <span style={{ fontSize: '10px', opacity: 0.85 }}>"{cite.snippet}"</span>}
                    </div>
                  ))}
                </div>
              )}
            </div>
          ))}

          {isLoading && (
            <div className="chat-bubble assistant">
              <span style={{ fontStyle: 'italic', color: 'var(--text-muted)' }}>
                DocuMind is cross-referencing document context and web evidence...
              </span>
            </div>
          )}
        </div>

        {/* Chat Input */}
        <div className="chat-input-box" style={{ marginTop: 'auto' }}>
          <input
            type="text"
            className="chat-input"
            placeholder="Ask anything about this document, math, or web facts..."
            value={inputText}
            onChange={(e) => setInputText(e.target.value)}
            onKeyDown={handleKeyDown}
            disabled={isLoading}
          />
          <button className="btn btn-primary btn-sm" onClick={handleSend} disabled={isLoading}>
            <Send size={13} />
          </button>
        </div>
      </div>
    </div>
  );
};
