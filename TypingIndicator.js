export default function TypingIndicator() {
  return (
    <div className="flex items-start gap-2.5 sm:gap-3 animate-fade-in">
      <div className="shrink-0 w-8 h-8 sm:w-9 sm:h-9 rounded-xl glass flex items-center justify-center">
        <svg viewBox="0 0 24 24" className="w-4.5 h-4.5 text-glow-cyan" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
          <path d="M22 10 12 5 2 10l10 5 10-5Z" />
          <path d="M6 12v5c0 1 2.7 2.5 6 2.5s6-1.5 6-2.5v-5" />
        </svg>
      </div>
      <div className="glass rounded-2xl rounded-tl-sm px-4 py-3.5 flex items-center gap-1.5">
        <span className="w-2 h-2 rounded-full bg-glow-cyan animate-bounce-dot" />
        <span className="w-2 h-2 rounded-full bg-glow-cyan animate-bounce-dot" style={{ animationDelay: "0.2s" }} />
        <span className="w-2 h-2 rounded-full bg-glow-cyan animate-bounce-dot" style={{ animationDelay: "0.4s" }} />
      </div>
    </div>
  );
}
