import { chatApi } from "./chat.api";
import { api } from "./client";

jest.mock("./client", () => ({
  api: { post: jest.fn() },
}));

test("sends chat messages through the canonical API route", async () => {
  api.post.mockResolvedValue({ answer: "سلام" });

  await chatApi.send("سلام", "user-1", {
    session_id: "session-1",
    latitude: 27.2,
    longitude: 56.3,
  });

  expect(api.post).toHaveBeenCalledWith("/chat", {
    message: "سلام",
    user_id: "user-1",
    conversation_id: "session-1",
    location: { latitude: 27.2, longitude: 56.3 },
  });
});
