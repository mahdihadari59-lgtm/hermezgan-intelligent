import { api } from "./client";

export const chatApi = {
  send(message, userId = "web_user", options = {}) {
    return api.post("/chat", {
      message,
      user_id: userId,
      conversation_id: options.session_id,
      location: {
        latitude: options.latitude,
        longitude: options.longitude,
      },
    });
  },
};
