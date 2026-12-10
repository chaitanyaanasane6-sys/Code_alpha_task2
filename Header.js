export default function Header() {
  return (
    <header className="flex items-center gap-3 px-4 py-4 sm:px-6 border-b border-white/10 bg-white/5">
      {/* Logo / avatar */}
      <div className="relative shrink-0">
        <div className="w-11 h-11 rounded-2xl glass flex items-center justify-center">
          <svg
            viewBox="0 0 24 24"
            className="w-6 h-6 text-glow-cyan"
            fill="none"
            stroke="currentColor"
            strokeWidth="1.8"
            strokeLinecap="round"
            strokeLinejoin="round"
            aria-hidden="true"
          >
            {/* Graduation cap */}
            <path d="M22 10 12 5 2 10l10 5 10-5Z" />
            <path d="M6 12v5c0 1 2.7 2.5 6 2.5s6-1.5 6-2.5v-5" />
            <path d="M22 10v6" />
          </svg>
        </div>
        {/* status dot */}
        <span className="absolute -bottom-0.5 -right-0.5 flex w-3.5 h-3.5">
          <span className="absolute inline-flex w-full h-full rounded-full bg-emerald-400/70 animate-pulse-ring" />
          <span className="relative inline-flex w-3.5 h-3.5 rounded-full bg-emerald-400 border-2 border-navy-900" />
        </span>
      </div>

      <div className="min-w-0 flex-1">
        <h1 className="text-base sm:text-lg font-semibold leading-tight text-white truncate">
          Sant Gadge Baba University
        </h1>
        <p className="text-xs sm:text-sm text-slate-400 truncate">
          FAQ Helpdesk Assistant &middot; AI &amp; NLP powered
        </p>
      </div>

      <div className="hidden sm:flex items-center gap-1.5 text-xs text-emerald-400/90 glass px-2.5 py-1 rounded-full">
        <span className="w-1.5 h-1.5 rounded-full bg-emerald-400" />
        Online
      </div>
    </header>
  );
}
