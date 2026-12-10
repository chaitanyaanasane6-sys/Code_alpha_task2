"use client";

import { useState, useRef, useEffect, useCallback } from "react";
import { sendMessage, getQuickReplies } from "@/lib/api";
import Header from "./Header";
import MessageBubble from "./MessageBubble";
import TypingIndicator from "./TypingIndicator";
import QuickReplies from "./QuickReplies";
import ChatInput from "./ChatInput";

// Greeting shown when the chat first loads.
const GREETING = {
  role: "bot",
  text: "Hi! I'm the Sant Gadge Baba University helpdesk assistant. Ask me anything about admissions, courses, fees, exams, hostel, library, or placements — or tap a topic below to get started.",
  isGreeting: true,
};

export default function ChatApp() {
  const [messages, setMessages] = useState([GREETING]);
  const [quickReplies, setQuickReplies] = useState([]);
  const [isTyping, setIsTyping] = useState(false);
  const [input, setInput] = useState("");
  const scrollRef = useRef(null);
  const idRef = useRef(1);

  const nextId = () => ++idRef.current;

  // Load initial quick replies from the backend (with a static fallback so the
  // UI is still useful if the Flask server is not running yet).
  useEffect(() => {
    getQuickReplies()
      .then((replies) => {
        if (Array.isArray(replies) && replies.length) setQuickReplies(replies);
      })
      .catch(() => {
        setQuickReplies([
          "How do I apply for admission to the university?",
          "What is the tuition fee structure for various programs?",
          "When are the semester end examinations held?",
          "How do I apply for hostel accommodation?",
          "Does the university have a placement cell?",
        ]);
      });
  }, []);

  // Auto-scroll to the newest message / typing indicator.
  const scrollToBottom = useCallback(() => {
    const el = scrollRef.current;
    if (el) el.scrollTo({ top: el.scrollHeight, behavior: "smooth" });
  }, []);

  useEffect(scrollToBottom, [messages, isTyping]);

  const handleSend = useCallback(
    async (rawText) => {
      const text = (rawText ?? input).trim();
      if (!text || isTyping) return;

      const userMsg = { id: nextId(), role: "user", text };
      setMessages((prev) => [...prev, userMsg]);
      setInput("");
      setIsTyping(true);

      try {
        const res = await sendMessage(text);

        // Simulate a brief "typing" pause so the indicator is visible.
        await new Promise((r) => setTimeout(r, 550));

        const botMsg = {
          id: nextId(),
          role: "bot",
          text: res.answer,
          question: res.question,
          category: res.category,
          confidence: res.confidence,
          matched: res.matched,
          isFallback: !res.matched,
        };
        setMessages((prev) => [...prev, botMsg]);

        // After a real answer, offer related follow-ups; on fallback keep the
        // full category list so the user can pick a fresh topic.
        const suggestions =
          res.suggestions && res.suggestions.length
            ? res.suggestions
            : quickReplies;
        setQuickReplies(suggestions.slice(0, 6));
      } catch (err) {
        await new Promise((r) => setTimeout(r, 400));
        setMessages((prev) => [
          ...prev,
          {
            id: nextId(),
            role: "bot",
            text: "I couldn't reach the FAQ backend. Please make sure the Flask server is running (see the README) and try again.",
            isFallback: true,
          },
        ]);
      } finally {
        setIsTyping(false);
      }
    },
    [input, isTyping, quickReplies]
  );

  const handleQuickReply = useCallback(
    (q) => handleSend(q),
    [handleSend]
  );

  return (
    <div className="w-full max-w-2xl h-[calc(100vh-2rem)] sm:h-[88vh] max-h-[860px] flex flex-col rounded-3xl glass-strong shadow-2xl overflow-hidden shadow-cyan-500/5">
      <Header />

      {/* Messages */}
      <div
        ref={scrollRef}
        className="scroll-area flex-1 overflow-y-auto px-3 py-4 sm:px-5 space-y-4"
      >
        {messages.map((m) => (
          <MessageBubble key={m.id} message={m} />
        ))}
        {isTyping && <TypingIndicator />}
      </div>

      {/* Quick replies */}
      {quickReplies.length > 0 && !isTyping && (
        <QuickReplies items={quickReplies} onSelect={handleQuickReply} />
      )}

      {/* Input */}
      <ChatInput
        value={input}
        onChange={setInput}
        onSend={() => handleSend()}
        disabled={isTyping}
      />
    </div>
  );
}
