export default function QuickReplies({ items, onSelect }) {
  if (!items || !items.length) return null;
  return (
    <div className="px-3 pt-2 pb-1 sm:px-4">
      <div className="flex gap-2 overflow-x-auto scroll-area pb-2 -mx-1 px-1">
        {items.map((q, i) => (
          <button
            key={i}
            type="button"
            onClick={() => onSelect(q)}
            className="shrink-0 max-w-[260px] truncate text-xs sm:text-sm px-3 py-1.5 rounded-full glass text-slate-200 hover:text-glow-cyan hover:border-glow-cyan/40 transition-colors duration-200 whitespace-nowrap"
            title={q}
          >
            {q}
          </button>
        ))}
      </div>
    </div>
  );
}
