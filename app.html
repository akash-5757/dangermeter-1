<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Danger Meter AI</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">

  <style>
    :root {
      --bg: #e0e5ec;
      --panel: #f0f2f5;
      --muted: #d1d9e6;
      --text: #2d3436;
      --text-muted: #4a5568;
      --accent: #ff4757;
      --accent-2: #1d9bf0;
      --success: #22c55e;
      --warn: #f59e0b;
      --deep: #a3b1c6;
      --light: #ffffff;
      --dark-panel: #2d3436;
      --dark-panel-2: #24303a;
      --shadow-card: 8px 8px 16px #babecc, -8px -8px 16px #ffffff;
      --shadow-floating: 12px 12px 24px #babecc, -12px -12px 24px #ffffff, inset 1px 1px 0 rgba(255,255,255,0.5);
      --shadow-pressed: inset 6px 6px 12px #babecc, inset -6px -6px 12px #ffffff;
      --shadow-recessed: inset 4px 4px 8px #babecc, inset -4px -4px 8px #ffffff;
      --shadow-glow: 0 0 10px 2px rgba(255, 71, 87, 0.55);
      --radius-sm: 4px;
      --radius-md: 8px;
      --radius-lg: 16px;
      --radius-xl: 24px;
      --radius-2xl: 32px;
      --spacing-1: .25rem;
      --spacing-2: .5rem;
      --spacing-3: .75rem;
      --spacing-4: 1rem;
      --spacing-5: 1.25rem;
      --spacing-6: 1.5rem;
      --spacing-8: 2rem;
      --spacing-10: 2.5rem;
      --spacing-12: 3rem;
      --spacing-16: 4rem;
      --mono: 'JetBrains Mono', monospace;
      --sans: 'Inter', sans-serif;
      --ease: cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }

    * { box-sizing: border-box; }
    html, body {
      margin: 0;
      min-height: 100%;
      background: var(--bg);
      color: var(--text);
      font-family: var(--sans);
    }

    body {
      background-image:
        radial-gradient(circle at 12% 10%, rgba(255,255,255,0.72), transparent 28%),
        radial-gradient(circle at 88% 12%, rgba(255,255,255,0.36), transparent 22%),
        radial-gradient(circle at 50% 100%, rgba(163,177,198,0.16), transparent 30%),
        url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160' viewBox='0 0 160 160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='1.1' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)' opacity='.075'/%3E%3C/svg%3E");
      background-attachment: fixed;
    }

    a { color: inherit; text-decoration: none; }
    button, input { font: inherit; }

    .shell {
      min-height: 100dvh;
      display: grid;
      grid-template-columns: 260px 1fr;
      position: relative;
    }

    .sidebar {
      padding: var(--spacing-6);
      background: rgba(240,242,245,.45);
      box-shadow: inset -1px 0 0 rgba(255,255,255,.65);
      border-right:1px solid rgba(163,177,198,.32);
      backdrop-filter: blur(10px);
      position: sticky;
      top: 0;
      height: 100dvh;
      overflow:auto;
    }

    .brand {
      display:flex;
      align-items:center;
      gap:.9rem;
      margin-bottom:var(--spacing-8);
      padding:var(--spacing-4);
      border-radius:24px;
      background:var(--bg);
      box-shadow:var(--shadow-card);
    }

    .brand-mark {
      width:52px;
      height:52px;
      border-radius:18px;
      background:linear-gradient(145deg,#f5f7fa,#ccd3dd);
      box-shadow:var(--shadow-floating);
      display:grid;
      place-items:center;
      color:var(--accent);
      flex-shrink:0;
    }

    .brand-copy strong {
      display:block;
      font-size:1rem;
      letter-spacing:.06em;
      text-transform:uppercase;
    }

    .brand-copy span {
      display:block;
      font-family:var(--mono);
      color:var(--text-muted);
      font-size:.78rem;
      margin-top:.3rem;
    }

    .nav-group { margin-bottom:var(--spacing-6); }
    .nav-label {
      font-size:.72rem;
      letter-spacing:.12em;
      text-transform:uppercase;
      color:var(--text-muted);
      font-family:var(--mono);
      margin:0 0 .85rem .35rem;
    }

    .nav-list {
      display:flex;
      flex-direction:column;
      gap:.8rem;
    }

    .nav-btn, .utility-chip {
      width:100%;
      border:none;
      border-radius:18px;
      background:var(--bg);
      color:var(--text);
      box-shadow:var(--shadow-card);
      min-height:52px;
      display:flex;
      align-items:center;
      gap:.8rem;
      padding:0 .95rem;
      cursor:pointer;
      transition:transform .25s var(--ease), box-shadow .25s ease, color .2s ease;
      text-align:left;
    }

    .nav-btn.active { color:var(--accent); }

    .nav-btn:hover, .utility-chip:hover {
      transform:translateY(-2px);
      box-shadow:var(--shadow-floating);
    }

    .nav-icon {
      width:36px;
      height:36px;
      border-radius:50%;
      box-shadow:var(--shadow-recessed);
      display:grid;
      place-items:center;
      flex-shrink:0;
    }

    .status-card {
      padding:1rem 1rem 1.1rem;
      border-radius:22px;
      box-shadow:var(--shadow-card);
      background:linear-gradient(145deg,#ebeff5,#d6dde8);
      margin-bottom: var(--spacing-4);
    }

    .led-row {
      display:flex;
      align-items:center;
      gap:.6rem;
      font-family:var(--mono);
      font-size:.78rem;
      text-transform:uppercase;
      color:var(--text-muted);
    }

    .led {
      width:11px;
      height:11px;
      border-radius:50%;
      background:var(--success);
      box-shadow:0 0 12px rgba(34,197,94,.8);
      animation:pulse 2s infinite;
    }

    .main {
      min-width:0;
      padding:var(--spacing-6);
      overflow-x:hidden;
      display:flex;
      flex-direction:column;
      gap:var(--spacing-4);
    }

    .topbar {
      display:flex;
      align-items:center;
      justify-content:space-between;
      gap:1rem;
      margin-bottom:var(--spacing-3);
      padding:1rem 1.15rem;
      border-radius:24px;
      background:rgba(240,242,245,.58);
      box-shadow:var(--shadow-card);
      backdrop-filter:blur(10px);
      position:sticky;
      top:.85rem;
      z-index:10;
    }

    .eyebrow {
      font-family:var(--mono);
      font-size:.78rem;
      letter-spacing:.1em;
      text-transform:uppercase;
      color:var(--text-muted);
    }

    .page-title {
      margin:.18rem 0 0;
      font-size:clamp(1.4rem,2vw,2rem);
      line-height:1.1;
    }

    .topbar-right {
      display:flex;
      align-items:center;
      gap:.8rem;
      flex-wrap:wrap;
    }

    .top-chip {
      min-height:48px;
      border-radius:18px;
      padding:0 .95rem;
      display:flex;
      align-items:center;
      gap:.7rem;
      background:var(--bg);
      box-shadow:var(--shadow-card);
      font-family:var(--mono);
      font-size:.8rem;
    }

    .theme-toggle,
    .primary-btn,
    .ghost-btn {
      min-height:40px;
      border-radius:18px;
      padding:0 .9rem;
      border:none;
      cursor:pointer;
      background:var(--bg);
      box-shadow:var(--shadow-card);
      display:flex;
      align-items:center;
      gap:.35rem;
      font-size:.9rem;
    }

    .primary-btn {
      background:var(--accent);
      color:#fff;
      font-weight:700;
      letter-spacing:.06em;
      text-transform:uppercase;
    }

    .hero-band {
      display:flex;
      align-items:center;
      justify-content:space-between;
      gap:1rem;
      flex-wrap:wrap;
    }

    .floating-badge {
      display:inline-flex;
      align-items:center;
      gap:.55rem;
      min-height:44px;
      border-radius:999px;
      padding:0 .95rem;
      background:rgba(255,255,255,.55);
      box-shadow:var(--shadow-card);
      font-family:var(--mono);
      font-size:.74rem;
      letter-spacing:.08em;
      text-transform:uppercase;
    }

    .dot {
      width:10px;
      height:10px;
      border-radius:50%;
      background:var(--accent);
      box-shadow:var(--shadow-glow);
    }

    .quick-actions {
      display:flex;
      flex-wrap:wrap;
      gap:.8rem;
    }

    .tab-strip {
      margin-top: var(--spacing-4);
      display:flex;
      flex-wrap:wrap;
      justify-content:center;
      gap:.8rem;
    }

    .tab-chip {
      border:none;
      border-radius:999px;
      padding:.4rem 1rem;
      background:rgba(240,242,245,.9);
      box-shadow:var(--shadow-card);
      font-family:var(--mono);
      font-size:.8rem;
      letter-spacing:.06em;
      text-transform:uppercase;
      cursor:pointer;
      display:flex;
      align-items:center;
      gap:.35rem;
      transition:transform .2s var(--ease), box-shadow .2s, background .2s;
    }

    .tab-chip.active {
      background:linear-gradient(135deg,#ff6b6b,#ff4757);
      color:#fff;
      box-shadow:0 12px 22px rgba(248,113,113,.55);
      transform:translateY(-1px);
    }

    .dashboard-grid {
      display:grid;
      grid-template-columns:1.35fr .95fr;
      gap:var(--spacing-6);
      align-items:start;
      margin-top:var(--spacing-4);
    }

    .stack { display:grid; gap:var(--spacing-6); }

    .panel {
      position:relative;
      border-radius:28px;
      background:linear-gradient(145deg,#ecf0f6,#dce3ed);
      box-shadow:var(--shadow-card);
      padding:1.2rem;
    }

    .panel.dark {
      background:linear-gradient(135deg,rgba(45,52,54,.98),rgba(36,48,58,.98));
      color:#eef3f9;
    }

    .panel-head {
      display:flex;
      align-items:flex-start;
      justify-content:space-between;
      gap:1rem;
      margin-bottom:1rem;
    }

    .panel-title {
      margin:0;
      font-size:1rem;
      font-weight:700;
      letter-spacing:.02em;
    }

    .mini-meta {
      margin-top:.35rem;
      font-family:var(--mono);
      font-size:.72rem;
      letter-spacing:.08em;
      text-transform:uppercase;
      color:var(--text-muted);
    }

    .panel.dark .mini-meta { color:#9db0c7; }

    .vents { display:flex; gap:4px; }
    .vent {
      width:4px; height:26px;
      border-radius:999px;
      background:var(--muted);
    }

    .speedometer-wrap {
      display:grid;
      place-items:center;
      padding:.4rem 0 .8rem;
    }

    .speedometer {
      width:min(100%,480px);
      aspect-ratio:1/1;
      position:relative;
      border-radius:50%;
      background:radial-gradient(circle at 32% 28%,#f8fafc 0%,#e9eef5 28%,#d7dee9 60%,#c3ccda 100%);
      box-shadow:20px 20px 36px rgba(163,177,198,.5), -18px -18px 30px rgba(255,255,255,.85), inset 8px 8px 18px rgba(163,177,198,.25), inset -8px -8px 18px rgba(255,255,255,.75);
      border:10px solid rgba(255,255,255,.55);
    }

    .dial-center {
      position:absolute;
      inset:18%;
      border-radius:50%;
      background:radial-gradient(circle at 28% 24%,#f8fafb,#dce3ed 62%,#cad3df 100%);
      box-shadow:inset 8px 8px 14px rgba(163,177,198,.18), inset -8px -8px 14px rgba(255,255,255,.8);
      display:grid;
      place-items:center;
      z-index:3;
      text-align:center;
    }

    .speed-value {
      font-size:clamp(3rem,8vw,5.5rem);
      font-weight:800;
      letter-spacing:-.05em;
      text-shadow:0 1px 0 #fff;
    }

    .speed-unit {
      margin-top:.4rem;
      font-family:var(--mono);
      color:var(--text-muted);
      text-transform:uppercase;
      letter-spacing:.18em;
      font-size:.82rem;
    }

    .center-meta {
      margin-top:1rem;
      display:flex;
      gap:.5rem;
      justify-content:center;
      flex-wrap:wrap;
    }

    .pill {
      border-radius:999px;
      padding:.45rem .7rem;
      background:rgba(255,255,255,.45);
      box-shadow:var(--shadow-card);
      font-family:var(--mono);
      font-size:.72rem;
      text-transform:uppercase;
      letter-spacing:.08em;
    }

    .needle {
      position:absolute;
      left:50%;
      bottom:50%;
      width:8px;
      height:38%;
      transform-origin:center bottom;
      transform:translateX(-50%) rotate(-120deg);
      z-index:5;
      transition:transform .55s var(--ease);
    }

    .needle::before {
      content:"";
      position:absolute;
      inset:0;
      border-radius:999px;
      background:linear-gradient(180deg,var(--accent),#7f1d1d);
      clip-path:polygon(50% 0,100% 88%,50% 100%,0 88%);
    }

    .needle::after {
      content:"";
      position:absolute;
      bottom:-18px;
      left:50%;
      transform:translateX(-50%);
      width:28px;
      height:28px;
      border-radius:50%;
      background:radial-gradient(circle at 35% 35%,#fff,#cfd7e4 60%,#9aa8ba 100%);
      box-shadow:var(--shadow-floating);
    }

    .gauge-footer {
      display:grid;
      grid-template-columns:repeat(3,1fr);
      gap:1rem;
      margin-top:1rem;
    }

    .micro-card {
      border-radius:20px;
      background:rgba(255,255,255,.38);
      box-shadow:var(--shadow-card);
      padding:.95rem;
    }

    .micro-label {
      font-family:var(--mono);
      font-size:.72rem;
      text-transform:uppercase;
      letter-spacing:.08em;
      color:var(--text-muted);
    }

    .micro-value {
      margin-top:.5rem;
      font-size:1.35rem;
      font-weight:700;
    }

    .speed-slider-shell {
      margin:1.2rem 0 0;
      display:grid;
      gap:.4rem;
    }

    .speed-slider-label {
      display:flex;
      justify-content:space-between;
      align-items:baseline;
    }

    #speedSlider {
      -webkit-appearance:none;
      width:100%;
      height:18px;
      border-radius:999px;
      background:linear-gradient(145deg,#d1d9e6,#f0f2f5);
      box-shadow:var(--shadow-recessed);
    }

    #speedSlider::-webkit-slider-runnable-track {
      height:18px;
      border-radius:999px;
      background:linear-gradient(90deg,#22c55e,#f59e0b,#ff4757);
    }

    #speedSlider::-webkit-slider-thumb {
      -webkit-appearance:none;
      width:26px;
      height:26px;
      border-radius:50%;
      background:radial-gradient(circle at 35% 35%,#fff,#cfd7e4 60%,#9aa8ba 100%);
      box-shadow:var(--shadow-floating);
      margin-top:-4px;
      cursor:pointer;
    }

    /* Speed limit control */
    .speed-limit-shell {
      margin-top:1rem;
      display:grid;
      gap:.3rem;
    }

    #speedLimitSlider {
      -webkit-appearance:none;
      width:100%;
      height:14px;
      border-radius:999px;
      background:linear-gradient(90deg,#22c55e,#f59e0b,#ef4444);
      box-shadow:var(--shadow-recessed);
    }

    #speedLimitSlider::-webkit-slider-thumb {
      -webkit-appearance:none;
      width:22px;
      height:22px;
      border-radius:50%;
      background:radial-gradient(circle at 35% 35%,#fff,#cfd7e4 60%,#9aa8ba 100%);
      box-shadow:var(--shadow-floating);
      margin-top:-4px;
      cursor:pointer;
    }

    .two-col {
      display:grid;
      grid-template-columns:repeat(2,minmax(0,1fr));
      gap:var(--spacing-6);
    }

    .kpi-grid {
      display:grid;
      grid-template-columns:repeat(2,minmax(0,1fr));
      gap:1rem;
    }

    .kpi {
      border-radius:22px;
      padding:1rem;
      background:rgba(255,255,255,.05);
      border:1px solid rgba(255,255,255,.08);
    }

    .kpi .micro-label { color:#9db0c7; }
    .kpi .micro-value { color:#fff; font-size:1.5rem; }

    .risk-bars {
      display:grid;
      gap:.9rem;
      margin-top:1rem;
    }

    .risk-row {
      display:grid;
      grid-template-columns:108px 1fr 54px;
      gap:.8rem;
      align-items:center;
      font-family:var(--mono);
      font-size:.78rem;
    }

    .bar-track {
      height:14px;
      border-radius:999px;
      background:rgba(255,255,255,.08);
      overflow:hidden;
      box-shadow:inset 0 2px 6px rgba(0,0,0,.26);
    }

    .bar-fill {
      height:100%;
      border-radius:inherit;
      background:linear-gradient(90deg,#22c55e,#f59e0b,#ff4757);
      width:0;
      transition:width .5s ease;
    }

    .route-strip {
      margin-top:1rem;
      border-radius:22px;
      padding:1rem;
      background:rgba(255,255,255,.06);
    }

    .route-line {
      height:12px;
      border-radius:999px;
      background:rgba(255,255,255,.08);
      position:relative;
      margin:1rem 0 .7rem;
      box-shadow:inset 0 2px 4px rgba(0,0,0,.22);
    }

    .route-node {
      position:absolute;
      top:50%;
      transform:translate(-50%,-50%);
      width:18px;
      height:18px;
      border-radius:50%;
      background:var(--accent);
    }

    .route-node.safe {
      background:#22c55e;
    }

    .info-grid {
      display:grid;
      grid-template-columns:repeat(2,minmax(0,1fr));
      gap:1rem;
      margin-top:1rem;
    }

    .info-card {
      border-radius:20px;
      padding:1rem;
    }

    .assistant-grid {
      display:grid;
      grid-template-columns:1.1fr .9fr;
      gap:var(--spacing-6);
    }

    .chat-shell {
      display:grid;
      grid-template-rows:auto 1fr auto;
      gap:1rem;
      min-height:430px;
    }

    .chat-stream {
      border-radius:22px;
      padding:1rem;
      background:rgba(255,255,255,.38);
      box-shadow:var(--shadow-recessed);
      overflow:auto;
      display:grid;
      gap:.8rem;
    }

    .chat-msg {
      padding:.9rem 1rem;
      border-radius:18px;
      max-width:86%;
      font-size:.95rem;
    }

    .chat-msg.bot {
      background:rgba(255,255,255,.6);
      box-shadow:var(--shadow-card);
    }

    .chat-msg.user {
      margin-left:auto;
      background:rgba(255,71,87,.12);
      border:1px solid rgba(255,71,87,.18);
    }

    .chat-form {
      display:grid;
      grid-template-columns:auto 1fr auto;
      gap:.8rem;
      align-items:center;
    }

    .input-shell {
      min-height:56px;
      border-radius:18px;
      box-shadow:var(--shadow-recessed);
      background:var(--bg);
      display:flex;
      align-items:center;
      padding:.35rem .95rem;
    }

    .input-shell input {
      width:100%;
      border:none;
      outline:none;
      background:transparent;
      font-family:var(--mono);
    }

    .mic-btn {
      border:none;
      border-radius:999px;
      width:44px;
      height:44px;
      display:flex;
      align-items:center;
      justify-content:center;
      background:var(--bg);
      box-shadow:var(--shadow-card);
      cursor:pointer;
      font-size:1.1rem;
    }

    .mic-btn.listening {
      background:#22c55e;
      color:#fff;
      box-shadow:0 0 18px rgba(34,197,94,.7);
    }

    .send-btn {
      min-height:40px;
      border-radius:18px;
      padding:0 .9rem;
      border:none;
      cursor:pointer;
      background:var(--accent);
      color:#fff;
      font-weight:600;
      letter-spacing:.04em;
      text-transform:uppercase;
      font-size:.8rem;
    }

    .drowsy-layout {
      display:grid;
      grid-template-columns: minmax(0,1.2fr) minmax(0,1fr);
      gap:1.2rem;
      align-items:start;
    }

    .cam-shell {
      border-radius:22px;
      padding:.75rem;
      background:rgba(255,255,255,.4);
      box-shadow:var(--shadow-recessed);
      display:grid;
      gap:.5rem;
    }

    .cam-frame {
      position:relative;
      border-radius:20px;
      overflow:hidden;
      background:#000;
      box-shadow:var(--shadow-card);
      aspect-ratio:4/3;
    }

    .mini-cam-window {
      position:fixed;
      right:1.5rem;
      bottom:1.5rem;
      width:220px;
      border-radius:18px;
      background:rgba(15,23,42,0.94);
      box-shadow:0 18px 40px rgba(15,23,42,0.6);
      padding:.45rem .55rem .55rem;
      display:flex;
      flex-direction:column;
      gap:.35rem;
      z-index:50;
      color:#e5e7eb;
      backdrop-filter:blur(12px);
    }

    .mini-cam-header {
      display:flex;
      align-items:center;
      justify-content:space-between;
      font-family:var(--mono);
      font-size:.7rem;
      text-transform:uppercase;
      letter-spacing:.08em;
    }

    .mini-cam-frame {
      position:relative;
      border-radius:14px;
      overflow:hidden;
      background:#000;
      aspect-ratio:4/3;
      box-shadow:var(--shadow-card);
    }

    video#miniVideo {
      width:100%; height:100%; object-fit:cover;
    }

    canvas#miniCanvas {
      position:absolute;
      inset:0;
      width:100%;
      height:100%;
      pointer-events:none;
    }

    .mini-status {
      font-family:var(--mono);
      font-size:.72rem;
      display:flex;
      align-items:center;
      justify-content:space-between;
      gap:.3rem;
    }

    .mini-status-pill {
      border-radius:999px;
      padding:.18rem .55rem;
      font-size:.7rem;
    }

    .mini-status-pill.ok {
      background:rgba(34,197,94,0.18);
      color:#bbf7d0;
    }
    .mini-status-pill.drowsy {
      background:rgba(239,68,68,0.22);
      color:#fecaca;
    }

    .small-btn {
      border:none;
      border-radius:999px;
      padding:.4rem .9rem;
      background:var(--bg);
      box-shadow:var(--shadow-card);
      cursor:pointer;
      font-size:.82rem;
      display:flex;
      align-items:center;
      gap:.3rem;
    }

    .small-btn.danger {
      background:#ef4444;
      color:#fff;
    }

    .status-pill {
      display:inline-flex;
      align-items:center;
      gap:.35rem;
      border-radius:999px;
      padding:.35rem .8rem;
      font-family:var(--mono);
      font-size:.78rem;
      text-transform:uppercase;
      letter-spacing:.06em;
    }

    .status-ok {
      background:rgba(34,197,94,.18);
      color:#166534;
    }

    .status-warn {
      background:rgba(245,158,11,.18);
      color:#92400e;
    }

    .status-danger {
      background:rgba(239,68,68,.18);
      color:#991b1b;
    }

    .footer-note {
      margin-top:var(--spacing-4);
      text-align:center;
      font-family:var(--mono);
      font-size:.78rem;
      color:var(--text-muted);
    }

    .tab-section { display:none; }
    .tab-section.active { display:block; }

    /* Ambient flashing when over limit */
    .ambient-overlay {
      position:fixed;
      inset:0;
      pointer-events:none;
      background:radial-gradient(circle at 50% 10%, rgba(248,113,113,0.18), transparent 55%);
      mix-blend-mode:multiply;
      opacity:0;
      transition:opacity .2s ease-out;
      z-index:5;
    }

    .ambient-overlay.active {
      animation:flashAmbient 0.9s infinite;
    }

    @keyframes flashAmbient {
      0%,100% { opacity:0.08; }
      50% { opacity:0.3; }
    }

    /* Overspeed modal */
    .overspeed-backdrop {
      position:fixed;
      inset:0;
      background:rgba(15,23,42,0.65);
      display:none;
      align-items:center;
      justify-content:center;
      z-index:60;
    }

    .overspeed-backdrop.open {
      display:flex;
    }

    .overspeed-modal {
      width:min(420px, 92vw);
      border-radius:24px;
      background:linear-gradient(145deg,#fee2e2,#fecaca);
      box-shadow:0 28px 80px rgba(127,29,29,.7);
      padding:1.6rem 1.6rem 1.4rem;
      position:relative;
      text-align:center;
    }

    .family-icon {
      width:72px;
      height:72px;
      border-radius:999px;
      background:radial-gradient(circle at 30% 20%,#fff,#fecaca);
      display:flex;
      align-items:center;
      justify-content:center;
      margin:0 auto 1rem;
      box-shadow:0 12px 28px rgba(127,29,29,.45);
      font-size:2.2rem;
    }

    .overspeed-title {
      font-weight:700;
      font-size:1.1rem;
      margin-bottom:.4rem;
      letter-spacing:.06em;
      text-transform:uppercase;
      color:#7f1d1d;
    }

    .overspeed-quote {
      font-size:.95rem;
      line-height:1.7;
      color:#7f1d1d;
      margin-bottom:1.2rem;
    }

    .overspeed-note {
      font-family:var(--mono);
      font-size:.78rem;
      letter-spacing:.06em;
      text-transform:uppercase;
      color:#b91c1c;
      margin-bottom:1.2rem;
    }

    .overspeed-btn {
      border:none;
      border-radius:999px;
      padding:.55rem 1.4rem;
      background:#7f1d1d;
      color:#fee2e2;
      font-size:.86rem;
      font-weight:600;
      letter-spacing:.08em;
      text-transform:uppercase;
      cursor:pointer;
      box-shadow:0 10px 26px rgba(127,29,29,.7);
    }

    .overspeed-speed-info {
      font-family:var(--mono);
      font-size:.8rem;
      margin-bottom:.4rem;
      color:#7f1d1d;
    }

    @keyframes pulse {
      0%,100%{opacity:1; transform:scale(1);}
      50%{opacity:.75; transform:scale(1.08);}
    }

    @media (max-width:1200px){
      .dashboard-grid, .assistant-grid, .drowsy-layout {grid-template-columns:1fr;}
      .mini-cam-window {
        width:180px;
        right:.75rem;
        bottom:.75rem;
      }
    }

    @media (max-width:980px){
      .shell { grid-template-columns:1fr; }
      .sidebar {
        position:relative;
        width:100%;
        height:auto;
        display:flex;
        flex-direction:column;
      }
      .topbar { position:relative; top:0; }
    }
  </style>
</head>

<body>
  <div class="shell">
    <aside class="sidebar" id="sidebar">
      <div class="brand">
        <div class="brand-mark" aria-hidden="true">
          <svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
            <path d="M15 39 29 15l6 15h14L35 49l-6-14H15Z"></path>
            <path d="M24 39h16"></path>
          </svg>
        </div>
        <div class="brand-copy">
          <strong>Danger Meter AI</strong>
          <span>adaptive danger meter ai</span>
        </div>
      </div>

      <div class="nav-group">
        <div class="nav-label">Control modules</div>
        <div class="nav-list">
          <button class="nav-btn active" data-scroll="speed-panel"><span class="nav-icon">⏱</span><span>Speed console</span></button>
          <button class="nav-btn" data-scroll="risk-panel"><span class="nav-icon">🗺</span><span>Road risk</span></button>
          <button class="nav-btn" data-scroll="charging-panel"><span class="nav-icon">⚡</span><span>Charging planner</span></button>
          <button class="nav-btn" data-scroll="assistant-panel"><span class="nav-icon">🤖</span><span>Groq copilot</span></button>
          <button class="nav-btn" data-scroll="drowsy-panel"><span class="nav-icon">😴</span><span>Drowsiness watch</span></button>
        </div>
      </div>

      <div class="sidebar-footer">
        <div class="status-card">
          <div class="led-row">
            <span class="led"></span>
            <span>System operational</span>
          </div>
          <p class="tiny muted" style="margin:.9rem 0 0; line-height:1.6;">
            Single-page EV danger meter with centered gauge, road risk, charging planner, copilot and live drowsiness alert.
          </p>
        </div>

        <button class="utility-chip" id="demoRunBtn">
          <span class="nav-icon">▶</span><span>Run live demo data</span>
        </button>
      </div>
    </aside>

    <main class="main">
      <header class="topbar">
        <div>
          <div class="eyebrow">Adaptive EV danger dashboard</div>
          <h1 class="page-title">Danger Meter AI</h1>
        </div>
        <div class="topbar-right">
          <div class="top-chip">
            <span class="dot"></span>
            <span id="weatherChip">Weather syncing</span>
          </div>
          <button class="theme-toggle" id="themeToggle">◐</button>
          <button class="primary-btn" id="refreshBtn">Refresh AI</button>
        </div>
      </header>

      <section class="hero-band">
        <div class="floating-badge">
          <span class="dot"></span>
          <span>Centered danger meter cockpit</span>
        </div>
        <div class="quick-actions">
          <button class="ghost-btn" data-tab="tab-speed">Speed</button>
          <button class="ghost-btn" data-tab="tab-risk">Road risk</button>
          <button class="ghost-btn" data-tab="tab-charging">Charging</button>
          <button class="ghost-btn" data-tab="tab-copilot">Open AI chat</button>
          <button class="ghost-btn" data-tab="tab-drowsy">Open drowsiness watch</button>
          <button class="ghost-btn" id="simulateBtn">Simulate trip</button>
        </div>
      </section>

      <div class="tab-strip">
        <button class="tab-chip active" data-tab="tab-speed">⏱ Speed</button>
        <button class="tab-chip" data-tab="tab-risk">🗺 Road risk</button>
        <button class="tab-chip" data-tab="tab-charging">⚡ Charging planner</button>
        <button class="tab-chip" data-tab="tab-copilot">🤖 Groq copilot</button>
        <button class="tab-chip" data-tab="tab-drowsy">😴 Drowsiness</button>
      </div>

      <!-- SPEED TAB -->
      <section id="tab-speed" class="tab-section active">
        <div class="dashboard-grid">
          <section class="stack">
            <article class="panel" id="speed-panel">
              <div class="panel-head">
                <div>
                  <h2 class="panel-title">Speed console</h2>
                  <div class="mini-meta">Centered live danger gauge • speed limit awareness</div>
                </div>
                <div class="vents" aria-hidden="true">
                  <span class="vent"></span><span class="vent"></span><span class="vent"></span>
                </div>
              </div>

              <div class="speedometer-wrap">
                <div class="speedometer" id="speedometer">
                  <div class="needle" id="needle"></div>
                  <div class="dial-center">
                    <div>
                      <div class="speed-value" id="speedValue">0</div>
                      <div class="speed-unit">km / h</div>
                      <div class="center-meta">
                        <span class="pill" id="safeSpeedPill">safe 62 km/h</span>
                        <span class="pill" id="speedStatusPill">normal</span>
                      </div>
                    </div>
                  </div>
                </div>
              </div>

              <div class="speed-slider-shell">
                <label class="speed-slider-label" for="speedSlider">
                  <span class="micro-label">Demo speed control</span>
                  <span class="micro-label mono" id="speedSliderValue">0 km/h</span>
                </label>
                <input type="range" id="speedSlider" min="0" max="180" step="2" value="0" />
              </div>

              <!-- Speed limit setter -->
              <div class="speed-limit-shell">
                <div class="speed-slider-label">
                  <span class="micro-label">Set personal speed limit</span>
                  <span class="micro-label mono" id="speedLimitLabel">Limit 80 km/h</span>
                </div>
                <input type="range" id="speedLimitSlider" min="30" max="150" step="5" value="80" />
              </div>

              <div class="gauge-footer">
                <div class="micro-card">
                  <div class="micro-label">Current weather</div>
                  <div class="micro-value" id="weatherNow">Demo clear</div>
                </div>
                <div class="micro-card">
                  <div class="micro-label">Recommended speed</div>
                  <div class="micro-value" id="safeSpeedValue">62 km/h</div>
                </div>
                <div class="micro-card">
                  <div class="micro-label">Driver state</div>
                  <div class="micro-value" id="driverState">Focused</div>
                </div>
              </div>
            </article>
          </section>

          <section class="stack">
            <article class="panel dark" id="risk-panel">
              <div class="panel-head">
                <div>
                  <h2 class="panel-title">Road risk predictor</h2>
                  <div class="mini-meta">Turns • traffic • road class • live speed blend</div>
                </div>
                <div class="vents" aria-hidden="true">
                  <span class="vent"></span><span class="vent"></span><span class="vent"></span>
                </div>
              </div>

              <div class="kpi-grid">
                <div class="kpi">
                  <div class="micro-label">Risk score</div>
                  <div class="micro-value" id="riskScore">38%</div>
                </div>
                <div class="kpi">
                  <div class="micro-label">Traffic load</div>
                  <div class="micro-value" id="trafficLoad">Moderate</div>
                </div>
                <div class="kpi">
                  <div class="micro-label">Turn density</div>
                  <div class="micro-value" id="turnDensity">Low</div>
                </div>
                <div class="kpi">
                  <div class="micro-label">Road type</div>
                  <div class="micro-value" id="roadType">Urban arterial</div>
                </div>
              </div>

              <div class="risk-bars">
                <div class="risk-row">
                  <span>Curves</span>
                  <div class="bar-track"><div class="bar-fill" id="curveBar"></div></div>
                  <span id="curveVal">31</span>
                </div>
                <div class="risk-row">
                  <span>Traffic</span>
                  <div class="bar-track"><div class="bar-fill" id="trafficBar"></div></div>
                  <span id="trafficVal">49</span>
                </div>
                <div class="risk-row">
                  <span>Weather</span>
                  <div class="bar-track"><div class="bar-fill" id="weatherBar"></div></div>
                  <span id="weatherVal">28</span>
                </div>
              </div>
            </article>

            <article class="panel dark" id="charging-panel">
              <div class="panel-head">
                <div>
                  <h2 class="panel-title">Smart charging planner</h2>
                  <div class="mini-meta">Battery • route distance • charger availability</div>
                </div>
                <div class="vents" aria-hidden="true">
                  <span class="vent"></span><span class="vent"></span><span class="vent"></span>
                </div>
              </div>

              <div class="route-strip">
                <div class="micro-label">Best next stop</div>
                <div class="micro-value" id="chargerName" style="color:#fff;">VoltHub Fast DC</div>
                <div class="route-line">
                  <span class="route-node safe" style="left: 8%;"></span>
                  <span class="route-node" style="left: 58%;"></span>
                  <span class="route-node safe" style="left: 88%;"></span>
                </div>
                <div class="tiny subtle" id="chargerMeta">14 km away • 150 kW • predicted arrival 26% battery</div>
              </div>

              <div class="info-grid">
                <div class="info-card" style="background:rgba(255,255,255,.06);">
                  <div class="micro-label" style="color:#9db0c7;">Battery</div>
                  <div class="micro-value" style="color:#fff;" id="batteryValue">54%</div>
                </div>
                <div class="info-card" style="background:rgba(255,255,255,.06);">
                  <div class="micro-label" style="color:#9db0c7;">Predicted use</div>
                  <div class="micro-value" style="color:#fff;" id="consumptionValue">17.4 kWh</div>
                </div>
              </div>
            </article>
          </section>
        </div>
      </section>

      <!-- RISK TAB -->
      <section id="tab-risk" class="tab-section">
        <article class="panel dark">
          <div class="panel-head">
            <div>
              <h2 class="panel-title">Road risk dashboard</h2>
              <div class="mini-meta">Focused view of curves, traffic, weather and route</div>
            </div>
            <div class="vents" aria-hidden="true">
              <span class="vent"></span><span class="vent"></span><span class="vent"></span>
            </div>
          </div>
          <div class="two-col">
            <div>
              <div class="kpi-grid">
                <div class="kpi">
                  <div class="micro-label">Risk score</div>
                  <div class="micro-value" id="riskScore2">38%</div>
                </div>
                <div class="kpi">
                  <div class="micro-label">Traffic load</div>
                  <div class="micro-value" id="trafficLoad2">Moderate</div>
                </div>
                <div class="kpi">
                  <div class="micro-label">Turn density</div>
                  <div class="micro-value" id="turnDensity2">Low</div>
                </div>
                <div class="kpi">
                  <div class="micro-label">Road type</div>
                  <div class="micro-value" id="roadType2">Urban arterial</div>
                </div>
              </div>
              <div class="risk-bars">
                <div class="risk-row">
                  <span>Curves</span>
                  <div class="bar-track"><div class="bar-fill" id="curveBar2"></div></div>
                  <span id="curveVal2">31</span>
                </div>
                <div class="risk-row">
                  <span>Traffic</span>
                  <div class="bar-track"><div class="bar-fill" id="trafficBar2"></div></div>
                  <span id="trafficVal2">49</span>
                </div>
                <div class="risk-row">
                  <span>Weather</span>
                  <div class="bar-track"><div class="bar-fill" id="weatherBar2"></div></div>
                  <span id="weatherVal2">28</span>
                </div>
              </div>
            </div>

            <div class="route-strip">
              <div class="micro-label">Route narrative</div>
              <div class="tiny" id="routeNarrative" style="color:#e5e7eb; margin-top:.5rem;">
                Gentle urban arterial with pockets of moderate traffic and a few sharper bends near mid-route. Maintain smooth speed transitions and avoid late braking.
              </div>
              <div class="route-line" style="margin-top:1.4rem;">
                <span class="route-node safe" style="left: 12%;"></span>
                <span class="route-node" style="left: 40%;"></span>
                <span class="route-node" style="left: 66%; background:#f59e0b;"></span>
                <span class="route-node safe" style="left: 90%;"></span>
              </div>
              <div class="tiny subtle" id="routeMeta" style="color:#9ca3af;">
                Next 10 km: 2 sharper turns • 1 congestion cluster • light drizzle possible.
              </div>
            </div>
          </div>
        </article>
      </section>

      <!-- CHARGING TAB -->
      <section id="tab-charging" class="tab-section">
        <article class="panel dark">
          <div class="panel-head">
            <div>
              <h2 class="panel-title">Charging planner</h2>
              <div class="mini-meta">Battery guard, range prediction and charger selection</div>
            </div>
            <div class="vents" aria-hidden="true">
              <span class="vent"></span><span class="vent"></span><span class="vent"></span>
            </div>
          </div>

          <div class="two-col">
            <div>
              <div class="route-strip">
                <div class="micro-label">Best next stop</div>
                <div class="micro-value" id="chargerName2" style="color:#fff;">VoltHub Fast DC</div>
                <div class="route-line">
                  <span class="route-node safe" style="left: 8%;"></span>
                  <span class="route-node" style="left: 58%;"></span>
                  <span class="route-node safe" style="left: 88%;"></span>
                </div>
                <div class="tiny subtle" id="chargerMeta2">
                  14 km away • 150 kW • arrival 26% • 18 min top-up to 70%.
                </div>
              </div>
              <div class="info-grid">
                <div class="info-card" style="background:rgba(255,255,255,.06);">
                  <div class="micro-label" style="color:#9db0c7;">Battery</div>
                  <div class="micro-value" style="color:#fff;" id="batteryValue2">54%</div>
                </div>
                <div class="info-card" style="background:rgba(255,255,255,.06);">
                  <div class="micro-label" style="color:#9db0c7;">Range left</div>
                  <div class="micro-value" style="color:#fff;" id="rangeLeft">134 km</div>
                </div>
                <div class="info-card" style="background:rgba(255,255,255,.06);">
                  <div class="micro-label" style="color:#9db0c7;">Predicted use</div>
                  <div class="micro-value" style="color:#fff;" id="consumptionValue2">17.4 kWh</div>
                </div>
                <div class="info-card" style="background:rgba(255,255,255,.06);">
                  <div class="micro-label" style="color:#9db0c7;">Charging window</div>
                  <div class="micro-value" style="color:#fff;" id="chargeWindow">Off-peak in 32 min</div>
                </div>
              </div>
            </div>

            <div class="micro-card" style="background:rgba(15,23,42,.85); color:#e5e7eb;">
              <div class="micro-label" style="color:#9ca3af;">Planner tips</div>
              <p style="margin-top:.75rem; font-size:.9rem; line-height:1.6;">
                Avoid arriving below 15% to keep the pack healthy. Target 20–80% band for daily use and use fast DC only when you need quick turnarounds or highway hops.
              </p>
              <p style="margin-top:.4rem; font-size:.9rem; line-height:1.6;">
                The planner blends route elevation, current weather and your recent driving style to predict a safe buffer. Use copilot to ask “Can I skip this charger?” before you pass it.
              </p>
            </div>
          </div>
        </article>
      </section>

      <!-- COPILOT TAB -->
      <section id="tab-copilot" class="tab-section">
        <article class="panel" id="assistant-panel">
          <div class="panel-head">
            <div>
              <h2 class="panel-title">Groq copilot</h2>
              <div class="mini-meta">Trip-aware chatbot for weather, risk and charging decisions</div>
            </div>
            <div class="vents" aria-hidden="true">
              <span class="vent"></span><span class="vent"></span><span class="vent"></span>
            </div>
          </div>

          <div class="chat-shell">
            <div class="chat-stream" id="chatStream">
              <div class="chat-msg bot">
                Copilot is ready. Use the mic, then tap Send to ask about safe speed, danger threshold, best charger, weather impact, or risk ahead.
              </div>
              <div class="chat-msg bot">
                Example: “At 110 km/h in rain, is it dangerous now?”
              </div>
            </div>
            <form class="chat-form" id="chatForm">
              <button type="button" id="micBtn" class="mic-btn" title="Voice input">🎤</button>
              <label class="input-shell" for="chatInput">
                <input id="chatInput" placeholder="Speak or type a question..." />
              </label>
              <button class="send-btn" type="submit">Send</button>
            </form>
          </div>
        </article>
      </section>

      <!-- DROWSY TAB -->
      <section id="tab-drowsy" class="tab-section">
        <article class="panel" id="drowsy-panel">
          <div class="panel-head">
            <div>
              <h2 class="panel-title">Drowsiness watch</h2>
              <div class="mini-meta">Webcam-based eye monitoring and alarm for micro-sleeps</div>
            </div>
            <div class="vents" aria-hidden="true">
              <span class="vent"></span><span class="vent"></span><span class="vent"></span>
            </div>
          </div>

          <div class="drowsy-layout">
            <div class="cam-shell">
              <div class="micro-label">Live camera</div>
              <div class="cam-frame">
                <video id="drowsyVideo" autoplay playsinline muted></video>
                <canvas id="drowsyCanvas"></canvas>
              </div>

              <div class="drowsy-controls" style="display:flex; flex-direction:column; gap:.6rem; margin-top:.6rem;">
                <div style="display:flex; flex-wrap:wrap; gap:.6rem;">
                  <button class="small-btn" id="startCamBtn">Start webcam</button>
                  <button class="small-btn" id="stopCamBtn">Stop</button>
                  <button class="small-btn danger" id="testAlarmBtn">Test alarm</button>
                </div>
                <div>
                  <div class="micro-label" style="margin-bottom:.35rem;">Alert sensitivity</div>
                  <input id="drowsySlider" type="range" min="0.8" max="4" step="0.2" value="2" />
                  <div style="font-family:var(--mono); font-size:.8rem; margin-top:.2rem;">
                    Alarm after eyes closed: <span id="closedThreshold">2.0</span> s
                  </div>
                </div>
              </div>
            </div>

            <div class="micro-card">
              <div class="micro-label">Detection status</div>
              <div style="margin-top:.65rem; display:flex; flex-direction:column; gap:.65rem;">
                <div id="drowsyStatusPill" class="status-pill status-ok">
                  <span class="dot" style="background:#22c55e; box-shadow:0 0 10px rgba(34,197,94,.8);"></span>
                  <span id="drowsyStatusText">awake • eyes open</span>
                </div>
                <div style="font-size:.9rem; line-height:1.6;">
                  Drowsiness watch tracks eye openness over time. If your eyes stay closed
                  beyond a threshold, an audible alarm is triggered and the main danger
                  gauge will also reflect a “drowsy” state.
                </div>
                <div style="font-size:.86rem; line-height:1.6; color:var(--text-muted);">
                  Tip: Keep your face centred and well lit. This demo uses a simple
                  blink-duration heuristic. For production, plug in MediaPipe FaceMesh or
                  a TensorFlow.js EAR model to get robust detection.
                </div>
                <div style="font-family:var(--mono); font-size:.8rem;">
                  Closed duration: <span id="closedSeconds">0.0</span> s
                </div>
              </div>
            </div>
          </div>
        </article>
      </section>

      <div class="footer-note">
        Open this file directly in a modern browser. Allow webcam and microphone access for drowsiness watch and voice input.
      </div>
    </main>

    <!-- MINI CAMERA WINDOW (ALWAYS ON) -->
    <div class="mini-cam-window" id="miniCam">
      <div class="mini-cam-header">
        <span>Driver cam</span>
        <span id="miniCamStatus" style="opacity:.8;">idle</span>
      </div>
      <div class="mini-cam-frame">
        <video id="miniVideo" autoplay playsinline muted></video>
        <canvas id="miniCanvas"></canvas>
      </div>
      <div class="mini-status">
        <span class="mini-status-pill ok" id="miniStatusPill">AWAKE</span>
        <span style="opacity:.85;">⏱ <span id="miniClosedSeconds">0.0</span>s</span>
      </div>
    </div>
  </div>

  <!-- Ambient overlay for overspeed -->
  <div class="ambient-overlay" id="ambientOverlay"></div>

  <!-- Overspeed modal -->
  <div class="overspeed-backdrop" id="overspeedModal">
    <div class="overspeed-modal">
      <div class="family-icon">👨‍👩‍👧‍👦</div>
      <div class="overspeed-title">Slow down for them</div>
      <div class="overspeed-quote" id="overspeedQuote">
        Driving fast saves a minute. Driving safe saves a lifetime of moments with your family.
      </div>
      <div class="overspeed-speed-info" id="overspeedInfo">
        Current: 0 km/h • Limit: 0 km/h
      </div>
      <div class="overspeed-note">
        Your loved ones are waiting at home, not at the hospital.
      </div>
      <button class="overspeed-btn" id="overspeedAckBtn">I understand, continue</button>
    </div>
  </div>

  <audio id="dangerSound">
    <source src="https://actions.google.com/sounds/v1/alarms/alarm_clock.ogg" type="audio/ogg" />
  </audio>

  <script>
    const CONFIG = {
      MAX_SPEED: 180,
      DROWSY_CHECK_INTERVAL_MS: 120
    };

    const state = {
      speed: 0,
      safeSpeed: 62,
      speedLimit: 80,
      drowsy: false,
      drowsyClosedMs: 0,
      drowsyThresholdSec: 2.0,
      webcamStream: null,
      drowsyLoopId: null,
      recognizing: false,
      recognition: null,
      overspeedModalSeen: false,
      overspeedActive: false
    };

    const el = (id) => document.getElementById(id);

    const needle = el('needle');
    const speedValue = el('speedValue');
    const speedSlider = el('speedSlider');
    const speedSliderValue = el('speedSliderValue');
    const safeSpeedValue = el('safeSpeedValue');
    const safeSpeedPill = el('safeSpeedPill');
    const speedStatusPill = el('speedStatusPill');
    const driverState = el('driverState');

    const speedLimitSlider = el('speedLimitSlider');
    const speedLimitLabel = el('speedLimitLabel');

    const riskEls = {
      riskScore: el('riskScore'),
      trafficLoad: el('trafficLoad'),
      turnDensity: el('turnDensity'),
      roadType: el('roadType'),
      curveBar: el('curveBar'),
      trafficBar: el('trafficBar'),
      weatherBar: el('weatherBar'),
      curveVal: el('curveVal'),
      trafficVal: el('trafficVal'),
      weatherVal: el('weatherVal'),

      riskScore2: el('riskScore2'),
      trafficLoad2: el('trafficLoad2'),
      turnDensity2: el('turnDensity2'),
      roadType2: el('roadType2'),
      curveBar2: el('curveBar2'),
      trafficBar2: el('trafficBar2'),
      weatherBar2: el('weatherBar2'),
      curveVal2: el('curveVal2'),
      trafficVal2: el('trafficVal2'),
      weatherVal2: el('weatherVal2')
    };

    const batteryValue = el('batteryValue');
    const consumptionValue = el('consumptionValue');
    const batteryValue2 = el('batteryValue2');
    const consumptionValue2 = el('consumptionValue2');
    const rangeLeft = el('rangeLeft');

    const weatherNow = el('weatherNow');
    const weatherChip = el('weatherChip');

    const drowsyVideo = el('drowsyVideo');
    const drowsyCanvas = el('drowsyCanvas');
    const drowsyStatusPill = el('drowsyStatusPill');
    const drowsyStatusText = el('drowsyStatusText');
    const closedSecondsEl = el('closedSeconds');
    const closedThresholdEl = el('closedThreshold');
    const drowsySlider = el('drowsySlider');

    const miniVideo = el('miniVideo');
    const miniCanvas = el('miniCanvas');
    const miniCamStatus = el('miniCamStatus');
    const miniStatusPill = el('miniStatusPill');
    const miniClosedSeconds = el('miniClosedSeconds');

    const dangerSound = el('dangerSound');

    const ambientOverlay = el('ambientOverlay');
    const overspeedModal = el('overspeedModal');
    const overspeedInfo = el('overspeedInfo');
    const overspeedAckBtn = el('overspeedAckBtn');

    function updateSpeedUI() {
      const speed = state.speed;
      const minAngle = -120;
      const maxAngle = 120;
      const angle = minAngle + (speed / CONFIG.MAX_SPEED) * (maxAngle - minAngle);
      needle.style.transform = `translateX(-50%) rotate(${angle}deg)`;

      const rounded = Math.round(speed);
      speedValue.textContent = rounded;
      speedSliderValue.textContent = `${rounded} km/h`;

      const safeSpeed = state.safeSpeed;
      let status = 'normal';
      if (speed <= safeSpeed) status = 'normal';
      else if (speed <= safeSpeed + 20) status = 'caution';
      else status = 'danger';

      speedStatusPill.textContent = status;
      if (status === 'normal') {
        speedStatusPill.style.background = 'rgba(34,197,94,.18)';
        speedStatusPill.style.color = '#166534';
      } else if (status === 'caution') {
        speedStatusPill.style.background = 'rgba(245,158,11,.18)';
        speedStatusPill.style.color = '#92400e';
      } else {
        speedStatusPill.style.background = 'rgba(239,68,68,.18)';
        speedStatusPill.style.color = '#991b1b';
      }

      safeSpeedValue.textContent = `${safeSpeed} km/h`;
      safeSpeedPill.textContent = `safe ${safeSpeed} km/h`;

      checkSpeedLimit();
    }

    function setSpeedFromSlider(e) {
      state.speed = Number(e.target.value);
      updateSpeedUI();
      syncRiskWithSpeed();
    }

    state.speed = Number(speedSlider.value);
    updateSpeedUI();
    speedSlider.addEventListener('input', setSpeedFromSlider);

    function syncRiskWithSpeed() {
      const baseRisk = 25;
      const speedFactor = state.speed / CONFIG.MAX_SPEED;
      const riskScoreVal = Math.min(95, Math.round(baseRisk + speedFactor * 60));
      const curveVal = Math.round(20 + speedFactor * 40);
      const trafficVal = Math.round(30 + speedFactor * 30);
      const weatherVal = Math.round(15 + speedFactor * 35);

      riskEls.riskScore.textContent = riskScoreVal + '%';
      riskEls.riskScore2.textContent = riskScoreVal + '%';
      riskEls.curveVal.textContent = curveVal;
      riskEls.curveVal2.textContent = curveVal;
      riskEls.trafficVal.textContent = trafficVal;
      riskEls.trafficVal2.textContent = trafficVal;
      riskEls.weatherVal.textContent = weatherVal;
      riskEls.weatherVal2.textContent = weatherVal;

      const pct = (v) => Math.min(100, Math.max(0, v));
      riskEls.curveBar.style.width = pct(curveVal) + '%';
      riskEls.curveBar2.style.width = pct(curveVal) + '%';
      riskEls.trafficBar.style.width = pct(trafficVal) + '%';
      riskEls.trafficBar2.style.width = pct(trafficVal) + '%';
      riskEls.weatherBar.style.width = pct(weatherVal) + '%';
      riskEls.weatherBar2.style.width = pct(weatherVal) + '%';

      if (riskScoreVal < 35) {
        riskEls.trafficLoad.textContent = 'Light';
        riskEls.trafficLoad2.textContent = 'Light';
      } else if (riskScoreVal < 60) {
        riskEls.trafficLoad.textContent = 'Moderate';
        riskEls.trafficLoad2.textContent = 'Moderate';
      } else {
        riskEls.trafficLoad.textContent = 'Heavy';
        riskEls.trafficLoad2.textContent = 'Heavy';
      }
    }

    syncRiskWithSpeed();

    // Speed limit setter
    state.speedLimit = Number(speedLimitSlider.value);
    speedLimitLabel.textContent = `Limit ${state.speedLimit} km/h`;

    speedLimitSlider.addEventListener('input', (e) => {
      state.speedLimit = Number(e.target.value);
      speedLimitLabel.textContent = `Limit ${state.speedLimit} km/h`;
      checkSpeedLimit();
    });

    function checkSpeedLimit() {
      if (state.speed > state.speedLimit) {
        ambientOverlay.classList.add('active');
        state.overspeedActive = true;
        overspeedInfo.textContent = `Current: ${Math.round(state.speed)} km/h • Limit: ${state.speedLimit} km/h`;
        if (!state.overspeedModalSeen) {
          overspeedModal.classList.add('open');
        }
      } else {
        ambientOverlay.classList.remove('active');
        state.overspeedActive = false;
        state.overspeedModalSeen = false; // reset so next overspeed shows modal again
        overspeedModal.classList.remove('open');
      }
    }

    overspeedAckBtn.addEventListener('click', () => {
      state.overspeedModalSeen = true;
      overspeedModal.classList.remove('open');
    });

    function updateChargingDemo() {
      const baseBattery = 54;
      const delta = (Math.random() * 4) - 2;
      const battery = Math.max(20, Math.min(95, baseBattery + delta));
      const range = Math.round(battery * 2.4);
      const use = 17.4 + (Math.random() * 4 - 2);

      batteryValue.textContent = `${battery.toFixed(0)}%`;
      batteryValue2.textContent = `${battery.toFixed(0)}%`;
      rangeLeft.textContent = `${range} km`;
      consumptionValue.textContent = `${use.toFixed(1)} kWh`;
      consumptionValue2.textContent = `${use.toFixed(1)} kWh`;
    }

    updateChargingDemo();

    function randomWeatherDemo() {
      const options = ['Demo clear', 'Light rain', 'Heavy rain', 'Foggy', 'Crosswind'];
      const chosen = options[Math.floor(Math.random() * options.length)];
      weatherNow.textContent = chosen;
      weatherChip.textContent = `Weather: ${chosen.toLowerCase()}`;

      if (chosen === 'Heavy rain' || chosen === 'Foggy') {
        state.safeSpeed = 48;
      } else if (chosen === 'Light rain' || chosen === 'Crosswind') {
        state.safeSpeed = 56;
      } else {
        state.safeSpeed = 62;
      }
      updateSpeedUI();
      syncRiskWithSpeed();
    }

    randomWeatherDemo();

    document.getElementById('demoRunBtn').addEventListener('click', () => {
      randomWeatherDemo();
      updateChargingDemo();
    });

    const tabButtons = document.querySelectorAll('.tab-chip');
    const tabSections = document.querySelectorAll('.tab-section');

    function activateTab(tabId) {
      tabButtons.forEach(btn => btn.classList.toggle('active', btn.dataset.tab === tabId));
      tabSections.forEach(sec => sec.classList.toggle('active', sec.id === tabId));
    }

    tabButtons.forEach(btn => {
      btn.addEventListener('click', () => activateTab(btn.dataset.tab));
    });

    document.querySelectorAll('.ghost-btn[data-tab]').forEach(btn => {
      btn.addEventListener('click', () => activateTab(btn.dataset.tab));
    });

    document.querySelectorAll('.nav-btn[data-scroll]').forEach(btn => {
      btn.addEventListener('click', () => {
        const targetId = btn.getAttribute('data-scroll');
        if (targetId === 'risk-panel') {
          activateTab('tab-risk');
        } else if (targetId === 'charging-panel') {
          activateTab('tab-charging');
        } else if (targetId === 'assistant-panel') {
          activateTab('tab-copilot');
        } else if (targetId === 'drowsy-panel') {
          activateTab('tab-drowsy');
        } else {
          activateTab('tab-speed');
        }
        const section = document.getElementById(targetId);
        if (section) section.scrollIntoView({ behavior: 'smooth', block: 'center' });
        document.querySelectorAll('.nav-btn').forEach(n => n.classList.remove('active'));
        btn.classList.add('active');
      });
    });

    document.getElementById('themeToggle').addEventListener('click', () => {
      const root = document.documentElement;
      const isDark = root.dataset.theme === 'dark';
      root.dataset.theme = isDark ? 'light' : 'dark';
      if (!isDark) {
        document.body.style.filter = 'invert(1) hue-rotate(180deg)';
      } else {
        document.body.style.filter = 'none';
      }
    });

    document.getElementById('simulateBtn').addEventListener('click', () => {
      let t = 0;
      const total = 300;
      const sim = setInterval(() => {
        t += 1;
        const phase = t / total;
        const s = 40 + Math.sin(phase * Math.PI * 2) * 60 + Math.random() * 6;
        state.speed = Math.max(0, Math.min(CONFIG.MAX_SPEED, s));
        updateSpeedUI();
        syncRiskWithSpeed();
        if (t >= total) clearInterval(sim);
      }, 120);
    });

    const chatStream = el('chatStream');
    const chatForm = el('chatForm');
    const chatInput = el('chatInput');
    const micBtn = el('micBtn');

    function addChatMessage(text, from = 'bot') {
      const div = document.createElement('div');
      div.className = `chat-msg ${from}`;
      div.textContent = text;
      chatStream.appendChild(div);
      chatStream.scrollTop = chatStream.scrollHeight;
    }

    chatForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const text = chatInput.value.trim();
      if (!text) return;
      addChatMessage(text, 'user');
      chatInput.value = '';

      setTimeout(() => {
        const reply =
          `I see: “${text}”. Demo copilot would combine your speed (${state.speed.toFixed(0)} km/h), risk score and weather (${weatherNow.textContent}) to advise. For now this is a local mock.`;
        addChatMessage(reply, 'bot');
      }, 450);
    });

    function initSpeechRecognition() {
      const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
      if (!SpeechRecognition) {
        micBtn.disabled = true;
        micBtn.title = 'Voice input not supported in this browser';
        return;
      }
      const recognition = new SpeechRecognition();
      recognition.continuous = false;
      recognition.interimResults = true;
      recognition.lang = navigator.language || 'en-US';

      recognition.onstart = () => {
        state.recognizing = true;
        micBtn.classList.add('listening');
        micBtn.title = 'Listening... click again to stop';
      };

      recognition.onerror = () => {
        state.recognizing = false;
        micBtn.classList.remove('listening');
        micBtn.title = 'Voice error, click to try again';
      };

      recognition.onend = () => {
        state.recognizing = false;
        micBtn.classList.remove('listening');
        micBtn.title = 'Voice input';
      };

      recognition.onresult = (event) => {
        let finalTranscript = '';
        for (let i = event.resultIndex; i < event.results.length; i++) {
          const transcript = event.results[i][0].transcript;
          if (event.results[i].isFinal) {
            finalTranscript += transcript;
          }
        }
        if (finalTranscript) {
          chatInput.value = (chatInput.value ? chatInput.value + ' ' : '') + finalTranscript.trim();
        }
      };

      state.recognition = recognition;
    }

    initSpeechRecognition();

    micBtn.addEventListener('click', () => {
      if (!state.recognition) return;
      if (state.recognizing) {
        state.recognition.stop();
      } else {
        chatInput.focus();
        state.recognition.start();
      }
    });

    closedThresholdEl.textContent = state.drowsyThresholdSec.toFixed(1);
    drowsySlider.value = state.drowsyThresholdSec;
    drowsySlider.addEventListener('input', (e) => {
      state.drowsyThresholdSec = Number(e.target.value);
      closedThresholdEl.textContent = state.drowsyThresholdSec.toFixed(1);
    });

    async function startWebcam() {
      if (state.webcamStream) return;
      try {
        const stream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: "user" }, audio: false });
        drowsyVideo.srcObject = stream;
        miniVideo.srcObject = stream;
        state.webcamStream = stream;
        miniCamStatus.textContent = 'live';
        startDrowsyLoop();
      } catch (err) {
        console.error('webcam error', err);
        drowsyStatusText.textContent = 'camera blocked • enable permissions';
        drowsyStatusPill.className = 'status-pill status-warn';
        miniCamStatus.textContent = 'blocked';
      }
    }

    function stopWebcam() {
      if (state.webcamStream) {
        state.webcamStream.getTracks().forEach(t => t.stop());
        state.webcamStream = null;
      }
      stopDrowsyLoop();
      setAwake();
      miniCamStatus.textContent = 'idle';
      const ctx = miniCanvas.getContext('2d');
      ctx.clearRect(0,0,miniCanvas.width, miniCanvas.height);
    }

    function startDrowsyLoop() {
      if (state.drowsyLoopId) return;
      const ctxBig = drowsyCanvas.getContext('2d');
      const ctxMini = miniCanvas.getContext('2d');

      state.drowsyClosedMs = 0;

      state.drowsyLoopId = setInterval(() => {
        if (!state.webcamStream) return;
        const vw = drowsyVideo.videoWidth;
        const vh = drowsyVideo.videoHeight;
        if (!vw || !vh) return;
        drowsyCanvas.width = vw;
        drowsyCanvas.height = vh;
        ctxBig.drawImage(drowsyVideo, 0, 0, vw, vh);

        const boxW = vw * 0.5;
        const boxH = vh * 0.25;
        const boxX = (vw - boxW)/2;
        const boxY = vh * 0.25;
        ctxBig.strokeStyle = 'rgba(255,71,87,0.85)';
        ctxBig.lineWidth = 3;
        ctxBig.strokeRect(boxX, boxY, boxW, boxH);

        const mvw = miniVideo.videoWidth;
        const mvh = miniVideo.videoHeight;
        if (mvw && mvh) {
          miniCanvas.width = mvw;
          miniCanvas.height = mvh;
          ctxMini.drawImage(miniVideo, 0, 0, mvw, mvh);
          const mboxW = mvw * 0.5;
          const mboxH = mvh * 0.25;
          const mboxX = (mvw - mboxW)/2;
          const mboxY = mvh * 0.25;
          ctxMini.strokeStyle = 'rgba(248,250,252,0.9)';
          ctxMini.lineWidth = 2;
          ctxMini.strokeRect(mboxX, mboxY, mboxW, mboxH);
        }

        const isClosed = mockEyeClosedDetection();
        if (isClosed) {
          state.drowsyClosedMs += CONFIG.DROWSY_CHECK_INTERVAL_MS;
        } else {
          state.drowsyClosedMs = Math.max(0, state.drowsyClosedMs - CONFIG.DROWSY_CHECK_INTERVAL_MS * 1.5);
        }

        const closedSec = state.drowsyClosedMs / 1000;
        closedSecondsEl.textContent = closedSec.toFixed(1);
        miniClosedSeconds.textContent = closedSec.toFixed(1);

        if (closedSec >= state.drowsyThresholdSec) {
          setDrowsy();
        } else {
          setAwake();
        }
      }, CONFIG.DROWSY_CHECK_INTERVAL_MS);
    }

    function stopDrowsyLoop() {
      if (state.drowsyLoopId) {
        clearInterval(state.drowsyLoopId);
        state.drowsyLoopId = null;
      }
    }

    function mockEyeClosedDetection() {
      const r = Math.random();
      if (r < 0.08) return true;
      return false;
    }

    function setDrowsy() {
      if (!state.drowsy) {
        state.drowsy = true;
        try {
          dangerSound.currentTime = 0;
          dangerSound.play();
        } catch (e) {}
      }
      drowsyStatusText.textContent = 'drowsy • eyes likely closed';
      drowsyStatusPill.className = 'status-pill status-danger';
      driverState.textContent = 'Drowsy';

      miniStatusPill.textContent = 'DROWSY';
      miniStatusPill.classList.remove('ok');
      miniStatusPill.classList.add('drowsy');
    }

    function setAwake() {
      if (state.drowsyClosedMs > state.drowsyThresholdSec * 1000 * 0.3) {
        drowsyStatusPill.className = 'status-pill status-warn';
        drowsyStatusText.textContent = 'blinking / recovering';
      } else {
        drowsyStatusPill.className = 'status-pill status-ok';
        drowsyStatusText.textContent = 'awake • eyes open';
      }
      state.drowsy = false;
      driverState.textContent = 'Focused';

      miniStatusPill.textContent = 'AWAKE';
      miniStatusPill.classList.remove('drowsy');
      miniStatusPill.classList.add('ok');
    }

    document.getElementById('startCamBtn').addEventListener('click', startWebcam);
    document.getElementById('stopCamBtn').addEventListener('click', stopWebcam);
    document.getElementById('testAlarmBtn').addEventListener('click', () => {
      dangerSound.currentTime = 0;
      dangerSound.play();
    });

    window.addEventListener('beforeunload', stopWebcam);
  </script>
</body>
</html>
