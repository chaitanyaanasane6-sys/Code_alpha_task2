"use client";

import { useState } from "react";

export default function ChatInput({ value, onChange, onSend, disabled }) {
  const [focused, setFocused] = useState(false);

  const handleKey = (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      onSend();
    }
  };

  return (
    <div className="px-3 py-3 sm:px-4 sm:py-4 border-t border-white/10 bg-white/5">
      <div
        className={`flex items-end gap-2 rounded-2xl glass px-3 py-2 transition-all duration-200 ${
          focused ? "border-glow-cyan/50 shadow-[0_0_0_1px_rgba(34,211,238,0.25)]" : ""
        }`}
      >
        <textarea
          value={value}
          onChange={(e) => onChange(e.target.value)}
          onKeyDown={handleKey}
          onFocus={() => setFocused(true)}
          onBlur={() => setFocused(false)}
          rows={1}
          disabled={disabled}
          placeholder="Ask about admissions, fees, exams, hostel, placements..."
          className="flex-1 bg-transparent resize-none outline-none text-sm text-slate-100 placeholder:text-slate-500 max-h-28 py-1.5 disabled:opacity-50"
          aria-label="Type your question"
        />
        <button
          type="button"
          onClick={onSend}
          disabled={disabled || !value.trim()}
          className="shrink-0 w-9 h-9 sm:w-10 sm:h-10 rounded-xl flex items-center justify-center bg-gradient-to-br from-glow-cyan to-cyan-600 text-navy-900 font-bold disabled:opacity-40 disabled:cursor-not-allowed hover:brightness-110 active:scale-95 transition-all duration-150"
          aria-label="Send message"
        >
          <svg viewBox="0 0 24 24" className="w-5 h-5" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
            <path d="m22 2-7 20-4-9-9-4Z" />
            <path d="M22 2 11 13" />
          </svg>
        </button>
      </div>
      <p className="mt-1.5 text-[10px] sm:text-xs text-slate-500 text-center">
        Powered by Flask &middot; NLTK &middot; TF-IDF + Cosine Similarity
      </p>
    </div>
  );
}
