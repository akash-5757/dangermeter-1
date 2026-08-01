import math
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components
from groq import Groq

st.set_page_config(page_title="Dangerometer", page_icon="⚠️", layout="wide")

API_KEY = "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"
MODEL = "llama-3.1-8b-instant"

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(145deg, #eef2f6, #dde5ee);
        color: #1f2933;
        font-family: Inter, sans-serif;
    }
    .block-container {
        max-width: 1400px;
        padding-top: 1rem;
        padding-bottom: 1rem;
    }
    .panel, .card {
        background: linear-gradient(145deg, #f7f9fb, #ebf0f6);
        border: 1px solid rgba(255,255,255,.8);
        border-radius: 26px;
        box-shadow: 10px 10px 24px rgba(169, 184, 201, 0.35), -8px -8px 18px rgba(255,255,255,0.95);
    }
    .topbar {
        padding: 1rem 1.2rem;
        margin-bottom: 1rem;
    }
    .brand-title {
        font-size: 2rem;
        font-weight: 900;
        letter-spacing: -0.04em;
        margin: 0;
    }
    .eyebrow {
        text-transform: uppercase;
        letter-spacing: 0.18em;
        font-size: 0.74rem;
        color: #627083;
        font-weight: 700;
    }
    .status-row {
        display: flex;
        gap: .75rem;
        flex-wrap: wrap;
        justify-content: flex-end;
    }
    .chip {
        display: inline-flex;
        align-items: center;
        gap: .55rem;
        min-height: 44px;
        padding: 0 .95rem;
        border-radius: 999px;
        background: linear-gradient(145deg, #f8fbff, #e2eaf2);
        box-shadow: 5px 5px 12px rgba(169,184,201,.28), -5px -5px 12px rgba(255,255,255,.95);
        text-transform: uppercase;
        letter-spacing: 0.08em;
        font-size: .8rem;
        font-weight: 800;
    }
    .led {
        width: 11px;
        height: 11px;
        border-radius: 50%;
        display: inline-block;
    }
    .danger-sign {
        width: 92px;
        height: 84px;
        clip-path: polygon(50% 5%, 95% 84%, 5% 84%);
        margin: 0 auto 1rem;
        display: grid;
        place-items: center;
        color: white;
        font-size: 2rem;
        font-weight: 900;
        background: linear-gradient(180deg, #ff5d69, #d91a30);
        box-shadow: 0 12px 28px rgba(217,26,48,.22);
    }
    .danger-blink {
        animation: blink .7s infinite;
    }
    @keyframes blink {
        0%,100% { filter: brightness(1); box-shadow: 0 0 0 rgba(255,45,63,0), 0 0 18px rgba(255,45,63,.25); }
        50% { filter: brightness(1.15); box-shadow: 0 0 24px rgba(255,45,63,.75), 0 0 36px rgba(255,45,63,.35); }
    }
    .gauge-wrap {
        text-align: center;
        padding: 1.2rem;
        min-height: 100%;
    }
    .stats-grid {
        display: grid;
        grid-template-columns: repeat(4, minmax(0,1fr));
        gap: .8rem;
        margin-top: 1rem;
    }
    .metric {
        padding: 1rem;
        text-align: center;
    }
    .metric .label {
        color: #627083;
        text-transform: uppercase;
        letter-spacing: .12em;
        font-size: .74rem;
        font-weight: 700;
    }
    .metric .value {
        font-size: 1.7rem;
        font-weight: 900;
        margin-top: .2rem;
    }
    .metric .sub {
        color: #627083;
        font-size: .9rem;
        margin-top: .25rem;
    }
    .subtle {
        color: #627083;
    }
    .chat-box {
        height: 320px;
        overflow: auto;
        padding: .4rem .1rem;
        margin-bottom: .8rem;
    }
    .bubble {
        padding: .85rem 1rem;
        border-radius: 18px;
        margin-bottom: .65rem;
        box-shadow: 5px 5px 12px rgba(169,184,201,.25), -4px -4px 10px rgba(255,255,255,.9);
        background: linear-gradient(145deg, #f9fbfd, #e1e9f2);
    }
    .bubble.user {
        background: linear-gradient(145deg, #ff4257, #ff7d8a);
        color: white;
        margin-left: 2rem;
    }
    .sound-note {
        font-size: .82rem;
        color: #627083;
        margin-top: .35rem;
    }
    @media (max-width: 900px) {
        .stats-grid { grid-template-columns: repeat(2, minmax(0,1fr)); }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        {"role": "assistant", "content": "Dangerometer copilot is ready. Ask about safe speed, road risk, charging, or drowsiness."}
    ]
if "danger_beep_count" not in st.session_state:
    st.session_state.danger_beep_count = 0

client = Groq(api_key=API_KEY)

def compute_safe_speed(speed_limit, weather, drive_mode, battery):
    weather_penalty = {"Clear": 0, "Rain": 12, "Fog": 18, "Wind": 8, "Storm": 24}[weather]
    mode_adjustment = {"Eco": 2, "Normal": 0, "Sport": -4}[drive_mode]
    battery_penalty = 4 if battery < 25 else 0
    return max(25, round(speed_limit - weather_penalty - battery_penalty + mode_adjustment))

def compute_risk(speed, safe_speed, weather, drive_mode, battery):
    weather_risk = {"Clear": 8, "Rain": 24, "Fog": 30, "Wind": 18, "Storm": 38}[weather]
    speed_risk = max(0, speed - safe_speed) * 1.9
    mode_risk = {"Eco": 5, "Normal": 10, "Sport": 18}[drive_mode]
    battery_risk = 10 if battery < 20 else 3
    score = min(100, round(weather_risk + speed_risk + mode_risk + battery_risk))
    label = "Low" if score < 35 else "Medium" if score < 65 else "High"
    distance = "1.4 km" if score < 35 else "0.8 km" if score < 65 else "0.3 km"
    return score, label, distance

def compute_range(battery, drive_mode, weather):
    mode_factor = {"Eco": 3.45, "Normal": 3.02, "Sport": 2.52}[drive_mode]
    weather_factor = {"Clear": 1, "Rain": .92, "Fog": .88, "Wind": .9, "Storm": .8}[weather]
    return round(battery * mode_factor * weather_factor)

def compute_charger(battery, drive_mode, weather):
    urgency = 4 if battery < 15 else 2 if battery < 30 else 0
    weather_delay = {"Clear": 0, "Rain": 2, "Fog": 3, "Wind": 3, "Storm": 5}[weather]
    eta = 12 + urgency * 3 + weather_delay + (4 if drive_mode == "Sport" else 0)
    name = "Priority DC Station" if battery < 20 else "Shelter Charge Bay" if weather == "Storm" else "FastCharge Hub"
    return f"{eta} min", name

def danger_audio_html(token: int):
    svg = """
    <svg xmlns='http://www.w3.org/2000/svg' width='80' height='20'>
      <polyline points='0,10 10,2 20,18 30,2 40,18 50,2 60,18 70,2 80,10' fill='none' stroke='white' stroke-width='2'/>
    </svg>
    """.strip().replace("\n", "")
    return f"""
    <div id="danger-audio-{token}">
      <audio autoplay>
        <source src="data:audio/wav;base64,UklGRlQAAABXQVZFZm10IBAAAAABAAEAgD4AAAB9AAACABAAZGF0YTAAAAA=" type="audio/wav">
      </audio>
      <script>
      (() => {{
        const AudioContextRef = window.AudioContext || window.webkitAudioContext;
        if (!AudioContextRef) return;
        const ctx = new AudioContextRef();
        const now = ctx.currentTime;
        const master = ctx.createGain();
        master.gain.value = 0.05;
        master.connect(ctx.destination);
        [0, 0.14, 0.28].forEach((offset) => {{
          const osc = ctx.createOscillator();
          const gain = ctx.createGain();
          osc.type = 'square';
          osc.frequency.setValueAtTime(880, now + offset);
          gain.gain.setValueAtTime(0.0001, now + offset);
          gain.gain.exponentialRampToValueAtTime(0.16, now + offset + 0.01);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + offset + 0.11);
          osc.connect(gain);
          gain.connect(master);
          osc.start(now + offset);
          osc.stop(now + offset + 0.12);
        }});
      })();
      </script>
    </div>
    """

def draw_gauge(speed, speed_limit, safe_speed):
    max_speed = 180
    start_angle = -135
    sweep = 270
    ticks = []
    labels = []
    for i in range(19):
        angle = start_angle + i * (sweep / 18)
        radius_outer = 220
        radius_inner = 193 if i % 2 == 0 else 202
        x1 = 250 + radius_inner * math.cos(math.radians(angle))
        y1 = 250 + radius_inner * math.sin(math.radians(angle))
        x2 = 250 + radius_outer * math.cos(math.radians(angle))
        y2 = 250 + radius_outer * math.sin(math.radians(angle))
        color = "#ff4257" if i >= 14 else "#334155"
        width = 5 if i % 2 == 0 else 3
        ticks.append(f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{x2:.1f}' y2='{y2:.1f}' stroke='{color}' stroke-width='{width}' stroke-linecap='round' opacity='0.9'/>")
        if i < 18:
            label_radius = 170
            lx = 250 + label_radius * math.cos(math.radians(angle))
            ly = 250 + label_radius * math.sin(math.radians(angle))
            if i == 0:
                ly += 10
            if i == 9:
                ly -= 10
            labels.append(f"<text x='{lx:.1f}' y='{ly:.1f}' text-anchor='middle' dominant-baseline='middle' font-size='18' font-weight='800' fill='#627083' font-family='Inter, sans-serif'>{i*10}</text>")
    needle_angle = start_angle + (min(speed, max_speed) / max_speed) * sweep
    nx = 250 + 155 * math.cos(math.radians(needle_angle))
    ny = 250 + 155 * math.sin(math.radians(needle_angle))
    over = speed > speed_limit
    glow = "#ff2d3f" if over else "#ff4257"
    safe_color = "#ff2d3f" if over else "#1ea971" if speed <= safe_speed else "#ffb020"
    return f"""
    <svg viewBox="0 0 500 500" width="100%" style="max-width:620px; margin:auto; display:block;">
      <defs>
        <linearGradient id="bgDial" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stop-color="#ffffff"/>
          <stop offset="100%" stop-color="#dfe7ef"/>
        </linearGradient>
        <linearGradient id="needleGrad" x1="0" y1="1" x2="0" y2="0">
          <stop offset="0%" stop-color="#ff2d3f"/>
          <stop offset="100%" stop-color="#ffe1e4"/>
        </linearGradient>
        <filter id="glow"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
      </defs>
      <circle cx="250" cy="250" r="235" fill="url(#bgDial)"/>
      <circle cx="250" cy="250" r="206" fill="none" stroke="#dfe7ef" stroke-width="28"/>
      <path d="M85 415 A210 210 0 0 1 415 415" fill="none" stroke="#1ea971" stroke-width="24" stroke-linecap="round"/>
      <path d="M160 344 A125 125 0 0 1 340 344" fill="none" stroke="#ffb020" stroke-width="24" stroke-linecap="round"/>
      <path d="M220 312 A62 62 0 0 1 280 312" fill="none" stroke="#ff4257" stroke-width="24" stroke-linecap="round"/>
      {''.join(ticks)}
      {''.join(labels)}
      <line x1="250" y1="250" x2="{nx:.1f}" y2="{ny:.1f}" stroke="url(#needleGrad)" stroke-width="10" stroke-linecap="round" filter="url(#glow)"/>
      <circle cx="250" cy="250" r="34" fill="#ffffff" stroke="#d9e2eb" stroke-width="8"/>
      <circle cx="250" cy="250" r="14" fill="{glow}"/>
      <text x="250" y="248" text-anchor="middle" font-size="82" font-weight="900" fill="#1f2933" font-family="Inter, sans-serif">{speed}</text>
      <text x="250" y="284" text-anchor="middle" font-size="16" letter-spacing="4" font-weight="800" fill="#627083" font-family="Inter, sans-serif">KM/H</text>
      <rect x="150" y="318" rx="20" ry="20" width="200" height="42" fill="#f5f8fb" stroke="#e0e6ed"/>
      <circle cx="174" cy="339" r="8" fill="{safe_color}"/>
      <text x="250" y="344" text-anchor="middle" font-size="15" font-weight="800" fill="#1f2933" font-family="Inter, sans-serif">AI SAFE SPEED {safe_speed} KM/H</text>
    </svg>
    """

def ask_groq(question, speed, speed_limit, safe_speed, battery, weather, drive_mode, risk_label, risk_score, charger_name, charger_eta, drowsiness):
    prompt = f"""
You are the AI copilot inside a project called Dangerometer.
Reply with short presentation-friendly bullet points.
Current speed: {speed} km/h
Speed limit: {speed_limit} km/h
AI safe speed: {safe_speed} km/h
Battery: {battery}%
Weather: {weather}
Drive mode: {drive_mode}
Road risk: {risk_label} ({risk_score}/100)
Best charger: {charger_name} ({charger_eta})
Drowsiness: {drowsiness}%
User question: {question}
""".strip()
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a concise EV safety dashboard assistant."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.4,
        max_tokens=220,
    )
    return response.choices[0].message.content.strip()

col1, col2 = st.columns([1.65, 1], gap="large")

with st.container():
    left, right = st.columns([1.3, 1])
    with left:
        st.markdown("<div class='panel topbar'> <div class='eyebrow'>EV vehicle monitor</div><p class='brand-title'>Dangerometer</p></div>", unsafe_allow_html=True)
    with right:
        st.markdown("<div class='panel topbar'><div class='status-row'><div class='chip'><span class='led' style='background:#1ea971; box-shadow:0 0 12px rgba(30,169,113,.6)'></span>System active</div><div class='chip'>Groq copilot online</div></div></div>", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### Controls")
    speed = st.slider("Current speed", 0, 180, 72)
    speed_limit = st.slider("Speed limit", 30, 140, 80)
    battery = st.slider("Battery", 5, 100, 82)
    drive_mode = st.selectbox("Drive mode", ["Eco", "Normal", "Sport"], index=1)
    weather = st.selectbox("Weather", ["Clear", "Rain", "Fog", "Wind", "Storm"], index=0)
    drowsiness = st.slider("Drowsiness", 0, 100, 14)

safe_speed = compute_safe_speed(speed_limit, weather, drive_mode, battery)
risk_score, risk_label, risk_distance = compute_risk(speed, safe_speed, weather, drive_mode, battery)
rng = compute_range(battery, drive_mode, weather)
charger_eta, charger_name = compute_charger(battery, drive_mode, weather)
over_limit = speed > speed_limit

with col1:
    danger_class = "danger-sign danger-blink" if over_limit else "danger-sign"
    sign_style = "opacity:1;" if over_limit else "opacity:.18;"
    st.markdown(f"<div class='panel gauge-wrap'><div class='{danger_class}' style='{sign_style}'>!</div>{draw_gauge(speed, speed_limit, safe_speed)}</div>", unsafe_allow_html=True)
    if over_limit:
        st.warning("Danger: speed limit exceeded.")
        st.session_state.danger_beep_count += 1
        components.html(danger_audio_html(st.session_state.danger_beep_count), height=0)
    else:
        st.success("Speed is within the monitored limit.")
    st.markdown(
        f"""
        <div class='stats-grid'>
            <div class='card metric'><div class='label'>Battery</div><div class='value'>{battery}%</div><div class='sub'>Range {rng} km</div></div>
            <div class='card metric'><div class='label'>Road risk</div><div class='value'>{risk_label}</div><div class='sub'>Ahead {risk_distance}</div></div>
            <div class='card metric'><div class='label'>Charging</div><div class='value'>{charger_eta}</div><div class='sub'>{charger_name}</div></div>
            <div class='card metric'><div class='label'>Drowsiness</div><div class='value'>{drowsiness}%</div><div class='sub'>{'High' if drowsiness >= 65 else 'Medium' if drowsiness >= 35 else 'Low'}</div></div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.caption("Overspeed sound alert plays when the current speed goes above the selected speed limit.")

with col2:
    st.markdown("<div class='panel' style='padding:1rem 1rem 0.6rem 1rem;'>", unsafe_allow_html=True)
    st.markdown("<div class='eyebrow'>Groq AI</div><p class='brand-title' style='font-size:1.45rem;'>Dangerometer copilot</p>", unsafe_allow_html=True)
    chat_placeholder = st.container()
    with chat_placeholder:
        st.markdown("<div class='chat-box'>", unsafe_allow_html=True)
        for message in st.session_state.chat_history:
            role_class = "user" if message["role"] == "user" else ""
            st.markdown(f"<div class='bubble {role_class}'>{message['content']}</div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    user_question = st.text_input("Ask the chatbot", placeholder="Ask about safe speed, charging, or road risk")
    if st.button("Send", use_container_width=True):
        if user_question.strip():
            st.session_state.chat_history.append({"role": "user", "content": user_question.strip()})
            with st.spinner("Thinking..."):
                try:
                    answer = ask_groq(user_question.strip(), speed, speed_limit, safe_speed, battery, weather, drive_mode, risk_label, risk_score, charger_name, charger_eta, drowsiness)
                except Exception as e:
                    answer = f"Chatbot error: {e}"
            st.session_state.chat_history.append({"role": "assistant", "content": answer})
            st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("---")
st.markdown("**requirements.txt**")
st.code("streamlit\ngroq")
