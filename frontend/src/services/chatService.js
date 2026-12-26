import { chatApi } from '../api/chat.api';

const chatService = {
  sendMessage: async (
    message,
    userId = 'web_user',
    latitude = null,
    longitude = null,
    sessionId = null
  ) => {
    try {
      return await chatApi.send(message, userId, {
        latitude,
        longitude,
        ...(sessionId ? { session_id: sessionId } : {}),
      });
    } catch (error) {
      throw error;
    }
  },

  simulateTyping: (duration = 1000) => {
    return new Promise(resolve => setTimeout(resolve, duration));
  },
};

export default chatService;
