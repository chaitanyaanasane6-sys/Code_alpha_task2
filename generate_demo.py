
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
FAQ_PATH = ROOT / "backend" / "faqs.json"
OUT = ROOT / "demo.html"

with open(FAQ_PATH, "r", encoding="utf-8") as f:
    data = json.load(f)

faqs_json = json.dumps(data["faqs"], ensure_ascii=False)
quick = []
seen = set()
for f in data["faqs"]:
    if f["category"] not in seen:
        seen.add(f["category"])
        quick.append(f["question"])
quick_json = json.dumps(quick, ensure_ascii=False)
categories_json = json.dumps(data.get("categories", []), ensure_ascii=False)

HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sant Gadge Baba University FAQ Chatbot — Demo</title>
<style>
  :root {{
    color-scheme: dark;
    --cyan: #22d3ee;
    --navy-900: #070b1e;
    --navy-800: #0a0e27;
  }}
  * {{ box-sizing: border-box; }}
  html, body {{
    height: 100%; margin: 0; padding: 0;
    font-family: Inter, system-ui, -apple-system, "Segoe UI", sans-serif;
    color: #e2e8f0;
    background-color: #050817;
    background-image:
      radial-gradient(ellipse 80% 60% at 50% -10%, rgba(34,211,238,0.14), transparent 60%),
      radial-gradient(ellipse 70% 60% at 85% 110%, rgba(168,85,247,0.12), transparent 60%),
      linear-gradient(180deg, #0a0e27 0%, #050817 100%);
    background-attachment: fixed;
  }}
  main {{
    min-height: 100vh; display: flex; align-items: center; justify-content: center;
    padding: 1rem;
  }}
  .chat {{
    width: 100%; max-width: 720px; height: calc(100vh - 2rem); max-height: 860px;
    display: flex; flex-direction: column; border-radius: 24px; overflow: hidden;
    background: rgba(255,255,255,0.06); backdrop-filter: blur(22px); -webkit-backdrop-filter: blur(22px);
    border: 1px solid rgba(255,255,255,0.12);
    box-shadow: 0 25px 60px rgba(0,0,0,0.45);
  }}
  header.bar {{
    display: flex; align-items: center; gap: 12px; padding: 16px 20px;
    border-bottom: 1px solid rgba(255,255,255,0.10); background: rgba(255,255,255,0.05);
  }}
  .logo {{
    position: relative; flex-shrink: 0; width: 44px; height: 44px; border-radius: 14px;
    display: flex; align-items: center; justify-content: center;
    background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.10);
  }}
  .logo svg {{ width: 24px; height: 24px; color: var(--cyan); }}
  .status-dot {{
    position: absolute; bottom: -2px; right: -2px; width: 14px; height: 14px;
    border-radius: 50%; background: #34d399; border: 2px solid var(--navy-800);
  }}
  .titles {{ flex: 1; min-width: 0; }}
  .titles h1 {{ margin: 0; font-size: 1.05rem; color: #fff; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
  .titles p  {{ margin: 2px 0 0; font-size: 0.8rem; color: #94a3b8; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
  .online {{
    display: none; align-items: center; gap: 6px; font-size: 0.72rem; color: #34d399;
    background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.10);
    padding: 4px 10px; border-radius: 999px;
  }}
  .online span.dot {{ width: 6px; height: 6px; border-radius: 50%; background: #34d399; }}
  @media (min-width: 640px) {{ .online {{ display: inline-flex; }} }}
  .messages {{
    flex: 1; overflow-y: auto; padding: 16px; display: flex; flex-direction: column; gap: 16px;
    scrollbar-width: thin; scrollbar-color: rgba(34,211,238,0.35) transparent;
  }}
  .messages::-webkit-scrollbar {{ width: 6px; }}
  .messages::-webkit-scrollbar-thumb {{ background: rgba(34,211,238,0.35); border-radius: 8px; }}
  .row {{ display: flex; gap: 10px; animation: slideUp .35s ease-out; }}
  .row.user {{ flex-direction: row-reverse; }}
  .avatar {{
    flex-shrink: 0; width: 34px; height: 34px; border-radius: 12px;
    display: flex; align-items: center; justify-content: center; font-size: 0.7rem; font-weight: 600;
  }}
  .avatar.bot {{ background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.10); color: #cbd5e1; }}
  .avatar.bot svg {{ width: 18px; height: 18px; color: var(--cyan); }}
  .avatar.user {{ background: linear-gradient(135deg, rgba(34,211,238,0.4), rgba(34,211,238,0.1)); color: var(--cyan); border: 1px solid rgba(34,211,238,0.3); }}
  .bubble-wrap {{ max-width: 80%; display: flex; flex-direction: column; gap: 5px; }}
  .row.user .bubble-wrap {{ align-items: flex-end; }}
  .cat {{ font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.06em; color: rgba(34,211,238,0.85); font-weight: 500; padding-left: 4px; }}
  .bubble {{
    padding: 10px 14px; border-radius: 16px; font-size: 0.9rem; line-height: 1.55;
    white-space: pre-wrap; word-break: break-word;
    background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.10);
    border-top-left-radius: 4px;
  }}
  .row.user .bubble {{
    background: linear-gradient(135deg, rgba(34,211,238,0.22), rgba(34,211,238,0.10));
    border: 1px solid rgba(34,211,238,0.35); color: #fff; border-radius: 16px; border-top-right-radius: 4px; border-top-left-radius: 16px;
  }}
  .bubble.fallback {{ border-color: rgba(251,191,36,0.25); color: #fff8e6; }}
  .meta {{ display: flex; align-items: center; gap: 8px; font-size: 0.68rem; color: #64748b; padding-left: 4px; flex-wrap: wrap; }}
  .badge {{ padding: 2px 8px; border-radius: 999px; }}
  .badge.conf {{ background: rgba(34,211,238,0.10); color: rgba(34,211,238,0.95); border: 1px solid rgba(34,211,238,0.20); }}
  .badge.fall {{ background: rgba(251,191,36,0.10); color: #fcd34d; border: 1px solid rgba(251,191,36,0.20); }}
  .meta .match {{ font-style: italic; max-width: 240px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }}
  .typing .bubble {{ display: flex; gap: 6px; align-items: center; padding: 14px 16px; }}
  .typing span {{ width: 8px; height: 8px; border-radius: 50%; background: var(--cyan); animation: bounceDot 1.4s infinite ease-in-out both; }}
  .typing span:nth-child(2) {{ animation-delay: 0.2s; }}
  .typing span:nth-child(3) {{ animation-delay: 0.4s; }}
  .quick {{
    padding: 8px 16px 4px; display: flex; gap: 8px; overflow-x: auto; scrollbar-width: none;
  }}
  .quick::-webkit-scrollbar {{ display: none; }}
  .quick button {{
    flex-shrink: 0; max-width: 260px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
    font-size: 0.8rem; padding: 6px 12px; border-radius: 999px; cursor: pointer;
    background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.10); color: #e2e8f0;
    transition: all 0.2s;
  }}
  .quick button:hover {{ color: var(--cyan); border-color: rgba(34,211,238,0.4); }}
  .input-bar {{
    padding: 12px 16px; border-top: 1px solid rgba(255,255,255,0.10); background: rgba(255,255,255,0.05);
  }}
  .input-row {{
    display: flex; align-items: flex-end; gap: 8px; border-radius: 16px; padding: 8px 12px;
    background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.10);
  }}
  .input-row:focus-within {{ border-color: rgba(34,211,238,0.5); box-shadow: 0 0 0 1px rgba(34,211,238,0.25); }}
  textarea {{
    flex: 1; background: transparent; border: none; outline: none; resize: none;
    color: #e2e8f0; font-size: 0.9rem; font-family: inherit; max-height: 112px; padding: 6px 0;
  }}
  textarea::placeholder {{ color: #64748b; }}
  .send {{
    flex-shrink: 0; width: 40px; height: 40px; border-radius: 12px; border: none; cursor: pointer;
    background: linear-gradient(135deg, var(--cyan), #0891b2); color: var(--navy-900);
    display: flex; align-items: center; justify-content: center; transition: all 0.15s;
  }}
  .send:disabled {{ opacity: 0.4; cursor: not-allowed; }}
  .send:not(:disabled):hover {{ filter: brightness(1.1); }}
  .send:not(:disabled):active {{ transform: scale(0.95); }}
  .send svg {{ width: 20px; height: 20px; }}
  .footer {{ margin-top: 6px; font-size: 0.68rem; color: #64748b; text-align: center; }}
  @keyframes slideUp {{ from {{ opacity: 0; transform: translateY(10px); }} to {{ opacity: 1; transform: translateY(0); }} }}
  @keyframes bounceDot {{ 0%, 80%, 100% {{ transform: scale(0); opacity: 0.3; }} 40% {{ transform: scale(1); opacity: 1; }} }}
  @keyframes fadeIn {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
  .fade-in {{ animation: fadeIn 0.3s ease-out; }}
</style>
</head>
<body>
<main>
  <div class="chat">
    <header class="bar">
      <div class="logo">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M22 10 12 5 2 10l10 5 10-5Z"/><path d="M6 12v5c0 1 2.7 2.5 6 2.5s6-1.5 6-2.5v-5"/><path d="M22 10v6"/></svg>
        <span class="status-dot"></span>
      </div>
      <div class="titles">
        <h1>Sant Gadge Baba University</h1>
        <p>FAQ Helpdesk Assistant &middot; AI &amp; NLP powered</p>
      </div>
      <div class="online"><span class="dot"></span>Online</div>
    </header>

    <div class="messages" id="messages"></div>

    <div class="quick" id="quick"></div>

    <div class="input-bar">
      <div class="input-row">
        <textarea id="input" rows="1" placeholder="Ask about admissions, fees, exams, hostel, placements..."></textarea>
        <button class="send" id="send" aria-label="Send message">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="m22 2-7 20-4-9-9-4Z"/><path d="M22 2 11 13"/></svg>
        </button>
      </div>
      <div class="footer">In-browser demo &middot; TF-IDF + Cosine Similarity (mirrors the Flask backend)</div>
    </div>
  </div>
</main>

<script>
// ===== FAQ dataset (same JSON the Flask backend uses) =====
const FAQS = {faqs_json};
const QUICK_REPLIES = {quick_json};
const CATEGORIES = {categories_json};

// ===== Task 2 step 2: text preprocessing (NLTK-equivalent in JS) =====
const STOPWORDS = new Set(("a an the and or but if while with to of in on at for from by as is are was were be been being this that these those it its i you he she they we me my your his her our their what how when where why who which do does did can could would should will shall may might must about into over under more most has have had not no").split(" "));

const SYNONYMS = {{
  "examination": "exam", "examinations": "exam", "exams": "exam",
  "tuitions": "tuition", "scholarships": "scholarship",
  "accommodation": "hostel", "accommodations": "hostel"
}};

// Light noun lemmatizer (mirrors NLTK WordNetLemmatizer noun mode).
function lemmatize(w) {{
  if (w.length <= 3) return w;
  if (w.endsWith("ies") && w.length > 4) return w.slice(0, -3) + "y"; // companies -> company
  if (w.endsWith("ses") && w.length > 4) return w.slice(0, -1);       // courses -> course
  if (w.endsWith("s") && !w.endsWith("ss") && w.length > 3) return w.slice(0, -1); // books -> book
  return w;
}}

function preprocess(text) {{
  const tokens = (text.toLowerCase().match(/[a-z0-9]+/g) || [])
    .filter(t => t.length > 1 && !STOPWORDS.has(t))
    .map(lemmatize)
    .map(t => SYNONYMS[t] || t);
  const bigrams = [];
  for (let i = 0; i < tokens.length - 1; i++) bigrams.push(tokens[i] + "_" + tokens[i + 1]);
  return tokens.concat(bigrams);
}}

// ===== Task 2 step 3: TF-IDF + cosine similarity =====
const docs = FAQS.map(f => preprocess(f.question));
const N = docs.length;
const df = {{}};
docs.forEach(d => {{
  const seen = new Set(d);
  seen.forEach(t => {{ df[t] = (df[t] || 0) + 1; }});
}});
const idf = {{}};
Object.keys(df).forEach(t => {{ idf[t] = Math.log((N + 1) / (df[t] + 1)) + 1; }});

function vectorize(tokens) {{
  const tf = {{}};
  tokens.forEach(t => {{ tf[t] = (tf[t] || 0) + 1; }});
  const vec = {{}};
  Object.keys(tf).forEach(t => {{
    if (idf[t] !== undefined) vec[t] = (1 + Math.log(tf[t])) * idf[t]; // sublinear tf
  }});
  return vec;
}}
function norm(v) {{ return Math.sqrt(Object.values(v).reduce((s, x) => s + x * x, 0)); }}
function cosine(a, b) {{
  let dot = 0;
  for (const t in a) if (b[t] !== undefined) dot += a[t] * b[t];
  const an = norm(a), bn = norm(b);
  return (an === 0 || bn === 0) ? 0 : dot / (an * bn);
}}

const docVecs = docs.map(vectorize);
const THRESHOLD = 0.20;

function match(query, topK = 3) {{
  const qv = vectorize(preprocess(query));
  const scores = docVecs.map((v, i) => ({{ i, score: cosine(v, qv) }}));
  scores.sort((a, b) => b.score - a.score);
  const top = scores.slice(0, topK).map(s => ({{
    id: FAQS[s.i].id, category: FAQS[s.i].category,
    question: FAQS[s.i].question, answer: FAQS[s.i].answer,
    confidence: Math.round(s.score * 10000) / 10000
  }}));
  const best = top[0];
  if (!best || best.confidence < THRESHOLD) {{
    return {{
      matched: false, answer: "I'm sorry, I couldn't find a confident answer to that. Could you rephrase your question, or try one of the suggested topics below. You can also contact the helpdesk directly at helpdesk@santgadgebabauniversity.edu or +91-XXXX-XXX-XXX.",
      confidence: best ? best.confidence : 0, suggestions: QUICK_REPLIES, top
    }};
  }}
  return {{
    matched: true, answer: best.answer, question: best.question,
    category: best.category, confidence: best.confidence,
    suggestions: top.filter(r => r.id !== best.id).slice(0, 4).map(r => r.question), top
  }};
}}

// ===== UI =====
const messagesEl = document.getElementById("messages");
const quickEl = document.getElementById("quick");
const inputEl = document.getElementById("input");
const sendBtn = document.getElementById("send");

const CAP_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 10 12 5 2 10l10 5 10-5Z"/><path d="M6 12v5c0 1 2.7 2.5 6 2.5s6-1.5 6-2.5v-5"/></svg>';
let typing = false;

function scrollBottom() {{
  messagesEl.scrollTop = messagesEl.scrollHeight;
}}
function escapeHtml(s) {{
  return s.replace(/[&<>"]/g, c => ({{ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }}[c]));
}}

function addMessage(m) {{
  const row = document.createElement("div");
  row.className = "row" + (m.role === "user" ? " user" : "") + " fade-in";
  const avatarClass = m.role === "user" ? "user" : "bot";
  const avatarContent = m.role === "user" ? "You" : CAP_SVG;
  const fallback = m.isFallback;
  const cat = (m.category && !fallback) ? `<div class="cat">${{escapeHtml(m.category)}}</div>` : "";
  const meta = m.role === "bot" && !m.isGreeting ? (() => {{
    if (fallback) return `<div class="meta"><span class="badge fall">Low confidence &middot; fallback</span></div>`;
    const pct = Math.round((m.confidence || 0) * 100);
    const mq = m.question ? `<span class="match">matched: &ldquo;${{escapeHtml(m.question)}}&rdquo;</span>` : "";
    return `<div class="meta"><span class="badge conf">Match confidence ${{pct}}%</span>${{mq}}</div>`;
  }})() : "";
  row.innerHTML = `
    <div class="avatar ${{avatarClass}}">${{avatarContent}}</div>
    <div class="bubble-wrap">
      ${{cat}}
      <div class="bubble${{fallback ? " fallback" : ""}}">${{escapeHtml(m.text)}}</div>
      ${{meta}}
    </div>`;
  messagesEl.appendChild(row);
  scrollBottom();
}}

function showTyping() {{
  const row = document.createElement("div");
  row.className = "row fade-in typing";
  row.id = "typing-row";
  row.innerHTML = `
    <div class="avatar bot">${{CAP_SVG}}</div>
    <div class="bubble-wrap"><div class="bubble"><span></span><span></span><span></span></div></div>`;
  messagesEl.appendChild(row);
  scrollBottom();
}}
function hideTyping() {{
  const t = document.getElementById("typing-row");
  if (t) t.remove();
}}

function renderQuick(items) {{
  quickEl.innerHTML = "";
  if (!items || !items.length) return;
  items.slice(0, 6).forEach(q => {{
    const b = document.createElement("button");
    b.textContent = q;
    b.title = q;
    b.onclick = () => handleSend(q);
    quickEl.appendChild(b);
  }});
}}

async function handleSend(forced) {{
  const text = (forced !== undefined ? forced : inputEl.value).trim();
  if (!text || typing) return;
  addMessage({{ role: "user", text }});
  inputEl.value = "";
  typing = true;
  renderQuick([]);
  showTyping();
  await new Promise(r => setTimeout(r, 600));
  hideTyping();
  const res = match(text);
  addMessage({{
    role: "bot", text: res.answer, question: res.question, category: res.category,
    confidence: res.confidence, isFallback: !res.matched
  }});
  renderQuick(res.suggestions && res.suggestions.length ? res.suggestions : QUICK_REPLIES);
  typing = false;
}}

function init() {{
  addMessage({{
    role: "bot",
    text: "Hi! I'm the Sant Gadge Baba University helpdesk assistant. Ask me anything about admissions, courses, fees, exams, hostel, library, or placements — or tap a topic below to get started.",
    isGreeting: true
  }});
  renderQuick(QUICK_REPLIES);
}}
sendBtn.onclick = () => handleSend();
inputEl.addEventListener("keydown", e => {{
  if (e.key === "Enter" && !e.shiftKey) {{ e.preventDefault(); handleSend(); }}
}});
inputEl.addEventListener("input", () => {{
  sendBtn.disabled = !inputEl.value.trim();
}});
init();
</script>
</body>
</html>
"""

OUT.write_text(HTML, encoding="utf-8")
print(f"Wrote {OUT} ({OUT.stat().st_size} bytes)")
