import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import io

st.set_page_config(page_title="THE SOUND IS LIVE", layout="centered")
st.title("🎛️ THE SOUND IS LIVE")
st.subheader("By Oluyomi Abayomi E.O. (Hz) • Installment 1")
st.write("AI reads it. Images follow the reading. You control it.")

# --- SCRIPT + IMAGES MATCHED ---
# Each scene = What AI says + What image shows
scenes = [
    {
        "title": "INTRO - THE SOUND IS LIVE",
        "script": "Welcome to The Sound Is Live. Master the principles. Own the console. I am Oluyomi Abayomi E O, Hz.",
        "emoji": "🎛️",
        "color": "#FFD700",
        "tip": "This is your stage. Own it."
    },
    {
        "title": "1. GAIN",
        "script": "Gain is not volume. Gain sets how strong your signal enters the mixer. Too low, it is noisy. Too high, it clips and distorts. Set it strong, but clean.",
        "emoji": "🎚️",
        "color": "#00D1FF",
        "tip": "Try it: Gain 60 to 70 is sweet spot."
    },
    {
        "title": "2. EQ",
        "script": "EQ shapes the sound. Cut the mud, boost the clarity. For vocals, cut the low rumble. Do not boost what you can cut.",
        "emoji": "🎶",
        "color": "#00FF88",
        "tip": "Cut first. Boost small."
    },
    {
        "title": "3. COMPRESSION",
        "script": "Compression controls dynamics. It makes loud and soft more even. Smooth, not squashed. Keep the life in the sound.",
        "emoji": "📈",
        "color": "#FFAA00",
        "tip": "Gentle compression wins."
    },
    {
        "title": "4. FADERS & MIX",
        "script": "Faders are balance. Lead vocal on top. Band supports. Mix with your ears, not your eyes. If it sounds good, it IS good.",
        "emoji": "🎤",
        "color": "#FF5C8A",
        "tip": "Vocal up. Band under."
    },
    {
        "title": "5. FEEDBACK",
        "script": "Feedback kills a service. That loud squeal. Move mic away from speaker. Cut, don't boost. Ring out the room before service starts.",
        "emoji": "⚠️",
        "color": "#FF3B30",
        "tip": "Mic away from speaker!"
    },
    {
        "title": "OUTRO - SUBSCRIBE",
        "script": "Thank you for watching The Sound Is Live, Installment One. Subscribe for Installment Two. By Oluyomi Abayomi E O, Hz, Lagos, Nigeria.",
        "emoji": "❤️",
        "color": "#FFD700",
        "tip": "Subscribe for Installment 2"
    },
]

# --- CONTROLS ---
if "scene" not in st.session_state:
    st.session_state.scene = 0

col1, col2, col3 = st.columns(3)
with col1:
    if st.button("⬅️ Back"):
        st.session_state.scene = max(0, st.session_state.scene - 1)
with col2:
    if st.button("▶️ Next"):
        st.session_state.scene = min(len(scenes)-1, st.session_state.scene + 1)
with col3:
    auto = st.toggle("Auto Play All", value=False)

scene = scenes[st.session_state.scene]

# --- IMAGE THAT MATCHES THE READING ---
st.markdown(f"### {scene['title']}")
fig, ax = plt.subplots(figsize=(10, 5))
ax.set_facecolor("#111111")
fig.patch.set_facecolor("#111111")
ax.set_xlim(0, 10)
ax.set_ylim(0, 5)
ax.axis("off")
ax.text(5, 3.8, scene["emoji"], ha="center", va="center", fontsize=60)
ax.text(5, 2.5, scene["title"], ha="center", va="center", fontsize=18, weight="bold", color=scene["color"])
ax.text(5, 1.4, scene["tip"], ha="center", va="center", fontsize=12, color="white")
ax.text(5, 0.4, f"Scene {st.session_state.scene+1} of {len(scenes)} • THE SOUND IS LIVE", ha="center", va="center", fontsize=9, color="#AAAAAA")
st.pyplot(fig)
plt.close(fig)

# --- SCRIPT TEXT ---
st.info(f"📖 AI IS READING:\n\n{scene['script']}")

# --- AI VOICE - Uses browser TTS, no extra file needed ---
# This makes Streamlit speak in the browser
tts_html = f"""
<script>
function speak() {{
  var msg = new SpeechSynthesisUtterance(`{scene['script']}`);
  msg.rate = 0.95;
  window.speechSynthesis.cancel();
  window.speechSynthesis.speak(msg);
}}
speak();
</script>
<button onclick="speak()" style="background:#FFD700;padding:12px 20px;border:none;border-radius:10px;font-size:16px;font-weight:bold;cursor:pointer;">🔊 CLICK TO HEAR AI READ THIS SCENE</button>
"""
st.components.v1.html(tts_html, height=80)

# --- INTERACTIVE: TEST YOURSELF ---
st.markdown("### 🎯 INTERACTIVE - TEST YOURSELF")
if st.session_state.scene == 1:
    q = st.radio("Gain is...", ["Volume", "How strong signal enters mixer", "Echo"])
    if st.button("Check Answer"):
        if q == "How strong signal enters mixer":
            st.success("✅ Correct! You got it!")
        else:
            st.error("❌ Try again - Listen to scene again")
elif st.session_state.scene == 4:
    q = st.radio("Where should lead vocal be?", ["At bottom", "On top", "Muted"])
    if st.button("Check Answer"):
        if q == "On top":
            st.success("✅ Correct! Vocal on top!")
        else:
            st.error("❌ Try again")

# --- PROGRESS ---
st.progress((st.session_state.scene+1)/len(scenes))
st.write(f"Scene {st.session_state.scene+1} / {len(scenes)}")

st.markdown("---")
st.write("By Oluyomi Abayomi E.O. (Hz) - Lagos, Nigeria | Subscribe for Installment 2")
