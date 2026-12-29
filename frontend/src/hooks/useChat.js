import { useState, useEffect, useRef } from 'react';
import { useAssistantStore } from '@stores/assistant.store';
import chatService from '../services/chatService';
import { useLocation } from './useLocation';

const useChat = (sessionId = null) => {
  const messages = useAssistantStore((state) => state.messages);
  const isTyping = useAssistantStore((state) => state.isTyping);
  const addMessage = useAssistantStore((state) => state.addMessage);
  const clearMessages = useAssistantStore((state) => state.clearMessages);
  const setIsTyping = useAssistantStore((state) => state.setIsTyping);
  const { location } = useLocation();
  const [currentSessionId, setCurrentSessionId] = useState(sessionId);
  const messagesEndRef = useRef(null);

  const sendMessage = async (text) => {
    if (!text || !text.trim()) return;
    addMessage({ text, sender: 'user', timestamp: Date.now() });
    setIsTyping(true);
    try {
      const response = await chatService.sendMessage(text, 'user123', location?.lat, location?.lng, currentSessionId);
      if (response.session_id && !currentSessionId) setCurrentSessionId(response.session_id);
      await new Promise(resolve => setTimeout(resolve, 800 + Math.random() * 1200));
      addMessage({ text: response.answer || response.response || 'متأسفانه نتوانستم پاسخ دهم.', sender: 'bot', timestamp: Date.now(), avatar: '🌊', intent: response.intent, suggestions: response.suggestions });
      return response;
    } catch (error) {
      addMessage({ text: '❌ خطایی رخ داد. لطفاً دوباره تلاش کنید.', sender: 'bot', timestamp: Date.now(), avatar: '🌊' });
      throw error;
    } finally {
      setIsTyping(false);
    }
  };

  const clearChat = () => clearMessages();
  const scrollToBottom = () => messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });

  useEffect(() => { scrollToBottom(); }, [messages]);

  useEffect(() => {
    if (messages.length === 0) {
      addMessage({ text: '🌊 سلام! من دستیار هوشمند هرمزگان هستم. چگونه می‌تونم کمکتون کنم؟', sender: 'bot', timestamp: Date.now(), avatar: '🌊', suggestions: ['🏥 نزدیک‌ترین بیمارستان', '🍽️ رستوران‌های خوب', '🚗 تاکسی‌های آنلاین', '📍 خدمات نزدیک من'] });
    }
  }, [addMessage, messages.length]);

  return { messages, isLoading: false, isTyping, error: null, sessionId: currentSessionId, sendMessage, clearChat, scrollToBottom, messagesEndRef };
};

export { useChat };
export default useChat;
