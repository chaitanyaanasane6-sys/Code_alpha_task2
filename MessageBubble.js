export default function MessageBubble({ message }) {
  const isUser = message.role === "user";
  const isFallback = message.isFallback;

  // Format confidence as a percentage for the badge.
  const confPct =
    typeof message.confidence === "number"
      ? Math.round(message.confidence * 100)
      : null;

  return (
    <div
      className={`flex items-start gap-2.5 sm:gap-3 animate-slide-up ${
        isUser ? "flex-row-reverse" : "flex-row"
      }`}
    >
      {/* Avatar */}
      <div
        className={`shrink-0 w-8 h-8 sm:w-9 sm:h-9 rounded-xl flex items-center justify-center text-xs font-semibold ${
          isUser
            ? "bg-gradient-to-br from-glow-cyan/40 to-glow-cyan/10 text-glow-cyan border border-glow-cyan/30"
            : "glass text-slate-300"
        }`}
      >
        {isUser ? "You" : (
          <svg viewBox="0 0 24 24" className="w-4.5 h-4.5 text-glow-cyan" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
            <path d="M22 10 12 5 2 10l10 5 10-5Z" />
            <path d="M6 12v5c0 1 2.7 2.5 6 2.5s6-1.5 6-2.5v-5" />
          </svg>
        )}
      </div>

      {/* Bubble */}
      <div className={`max-w-[82%] sm:max-w-[75%] ${isUser ? "items-end" : "items-start"} flex flex-col gap-1.5`}>
        {message.category && !isFallback && (
          <span className="text-[10px] sm:text-xs uppercase tracking-wider text-glow-cyan/80 font-medium">
            {message.category}
          </span>
        )}
        <div
          className={`px-3.5 py-2.5 sm:px-4 sm:py-3 rounded-2xl text-sm leading-relaxed whitespace-pre-wrap break-words ${
            isUser
              ? "glass-user text-white rounded-tr-sm"
              : isFallback
                ? "glass border-amber-400/25 text-amber-50 rounded-tl-sm"
                : "glass text-slate-100 rounded-tl-sm"
          }`}
        >
          {message.text}
        </div>

        {/* Confidence / fallback tag */}
        {!isUser && !message.isGreeting && (
          <div className="flex items-center gap-2 text-[10px] sm:text-xs text-slate-500">
            {isFallback ? (
              <span className="px-2 py-0.5 rounded-full bg-amber-400/10 text-amber-300/90 border border-amber-400/20">
                Low confidence &middot; fallback
              </span>
            ) : (
              confPct !== null && (
                <span className="px-2 py-0.5 rounded-full bg-glow-cyan/10 text-glow-cyan/90 border border-glow-cyan/20">
                  Match confidence {confPct}%
                </span>
              )
            )}
            {message.question && (
              <span className="truncate max-w-[180px] sm:max-w-[260px] italic">
                matched: &ldquo;{message.question}&rdquo;
              </span>
            )}
          </div>
        )}
      </div>
    </div>
  );
}
