import streamlit as st
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import io

st.set_page_config(page_title="THE SOUND IS LIVE - 5 Min Video", page_icon="🎛️", layout="wide")

st.markdown("""
<style>
.big {font-size:48px; font-weight:900; text-align:center; line-height:1;}
.sub {font-size:19px; text-align:center; color:#FFD700;}
.scene {background:#0E1117; border-radius:20px; padding:25px; border:2px solid #FFD700;}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="big">🎛️ THE SOUND IS LIVE</div>', unsafe_allow_html=True)
st.markdown('<div class="sub">Master the Principles. Own the Console. Bring Every Room to Life.<br>By Oluyomi Abayomi E.O. (Hz) • Installment 1 • 5-MINUTE YOUTUBE VIDEO</div>', unsafe_allow_html=True)

SCENES = [
    ("THE SOUND IS LIVE", "Master the Principles. Own the Console.\nBy Oluyomi Abayomi E.O. (Hz)", "#FFD700"),
    ("2004 - IJEBU-ODE", "Small console. Bare concrete walls.\nI thought LOUD = GOOD. Physics humbled me.", "#00D4FF"),
    ("A.B.A. FRAMEWORK", "A - Analyst: Diagnose with facts\nB - Business: Serve with excellence\nA - Actuarian: Prevent risk", "#FFD700"),
    ("1.1 WHAT IS SOUND?", "Sound = Moving Air\nCompression + Rarefaction\nSpeed: 343 m/s | 34m hall = 100ms delay", "#00D4FF"),
    ("1.2 FREQUENCY", "Bass = Deep | Mid = Speech | Treble = Crisp\n20 Hz to 20,000 Hz\n40 Hz = 8.57m wave | 4000 Hz = 8.5cm", "#FFD700"),
    ("1.3 dB - HOW LOUD?", "+3 dB = Double Power\n+6 dB = Double Pressure\n+10 dB = Sounds 2x Louder", "#FF6B6B"),
    ("1.4 ECHO & REVERB", "Clear hall RT60 = 0.8 - 1.2 sec\nConcrete hall RT60 = 2.5 - 4.0 sec = MUD\nFix: Aim at people, Mic close, Cut 250 Hz", "#00D4FF"),
    ("1.5 FEEDBACK", "Mic -> Mixer -> Amp -> Speaker -> Mic\nLOOP = EEEEEE!\nFix: Speakers ahead, Don't cup mic, Mute unused", "#FF6B6B"),
    ("1.6 PHASE", "0 deg In-Phase = +6 dB Punch\n180 deg Out-of-Phase = CANCELLATION\n3-to-1 Mic Rule", "#00D4FF"),
    ("1.7 MONO vs STEREO", "Live PA = 85-95% MONO for fairness\nLivestream = STEREO for beauty", "#FFD700"),
    ("1.8 SIGNAL FLOW", "Source -> Mic -> Cable -> Mixer -> Amp -> Speaker -> Ear\nNo Sound? Fix in 60 Sec: Source > PFL > Mute > Master > Amp", "#FFD700"),
    ("THANK YOU - SUBSCRIBE", "THE SOUND IS LIVE - Installment 1\nSubscribe for Installment 2\nBy Hz - Lagos, Nigeria", "#FFD700"),
]

# --- READ THE BOOK ---
st.sidebar.title("📖 Read The Book")
choice = st.sidebar.radio("Choose Chapter:", [s[0] for s in SCENES])
idx = [s[0] for s in SCENES].index(choice)
title, body, color = SCENES[idx]
st.markdown(f'<div class="scene"><h2 style="color:{color}">{title}</h2><p style="font-size:20px; line-height:1.7; white-space:pre-line">{body}</p></div>', unsafe_allow_html=True)

fig, ax = plt.subplots(figsize=(10, 2.5))
x = np.linspace(0, 4*np.pi, 300)
ax.plot(x, np.sin(x), color=color, linewidth=3)
ax.fill_between(x, np.sin(x), alpha=0.3, color=color)
ax.set_facecolor("#0E1117"); fig.patch.set_facecolor("#0E1117"); ax.axis("off")
st.pyplot(fig)

st.divider()

# --- 5 MINUTE VIDEO SECTION ---
st.header("🎬 Download 5-Minute Video For YouTube")
st.success("✅ This version is FIXED to 5 minutes: 12 scenes x 25 seconds = 300 seconds = 5:00")

# Fixed for YouTube - no slider to confuse you
SECONDS_PER_SCENE = 25
FPS = 15  # 15 fps keeps file small but smooth for YouTube
TOTAL_SECONDS = len(SCENES) * SECONDS_PER_SCENE

col1, col2, col3 = st.columns(3)
col1.metric("Scenes", len(SCENES))
col2.metric("Seconds per Scene", SECONDS_PER_SCENE)
col3.metric("Total Length", f"{TOTAL_SECONDS//60}:{TOTAL_SECONDS%60:02d} = 5:00")

quality = st.selectbox("Video Quality", ["720p - Faster to generate", "1080p - YouTube Best"])

if st.button("🎬 GENERATE 5-MINUTE VIDEO NOW", type="primary", use_container_width=True):
    import imageio.v2 as imageio
    width = 1280 if "720" in quality else 1920
    height = 720 if "720" in quality else 1080
    frames_per_scene = FPS * SECONDS_PER_SCENE
    progress = st.progress(0)
    status = st.empty()
    video_path = "THE_SOUND_IS_LIVE_5MIN.mp4"
    writer = imageio.get_writer(video_path, fps=FPS, codec='libx264', quality=8)
    total = len(SCENES) * frames_per_scene
    count = 0
    for s_idx, (t, b, c) in enumerate(SCENES):
        status.write(f"Rendering {s_idx+1}/{len(SCENES)}: {t}... ({s_idx*SECONDS_PER_SCENE} sec done)")
        for f in range(frames_per_scene):
            fig, ax = plt.subplots(figsize=(width/100, height/100), dpi=100)
            fig.patch.set_facecolor('#0E1117')
            ax.set_facecolor('#0E1117')
            ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis('off')
            p = f / frames_per_scene
            ax.plot([0.5, 9.5], [0.7, 0.7], color='#333333', linewidth=10, solid_capstyle='round')
            ax.plot([0.5, 0.5 + 9*p], [0.7, 0.7], color=c, linewidth=10, solid_capstyle='round')
            ax.text(5, 8.8, t, ha='center', va='center', fontsize=28, fontweight='bold', color=c)
            ax.text(5, 7.0, b, ha='center', va='center', fontsize=19, color='white', linespacing=1.9)
            xx = np.linspace(0.5, 9.5, 300)
            yy = 4.3 + 1.1 * np.sin(2*xx + f*0.3)
            ax.plot(xx, yy, color=c, linewidth=4)
            ax.fill_between(xx, 4.3, yy, color=c, alpha=0.2)
            # Time stamp for YouTube - shows 0:00 to 5:00
            elapsed = s_idx*SECONDS_PER_SCENE + f//FPS
            ax.text(5, 1.8, f"{elapsed//60}:{elapsed%60:02d} / 5:00  •  THE SOUND IS LIVE by Hz", ha='center', fontsize=14, color='#AAAAAA')
            ax.text(5, 1.2, "Subscribe  •  Share  •  Comment your biggest sound mistake", ha='center', fontsize=13, color='#AAAAAA')
            buf = io.BytesIO()
            fig.savefig(buf, format='png', facecolor='#0E1117')
            plt.close(fig)
            buf.seek(0)
            frame = imageio.imread(buf)
            writer.append_data(frame)
            count += 1
            if count % 50 == 0:
                progress.progress(count / total)
    writer.close()
    progress.progress(1.0)
    status.success("✅ 5-Minute Video Ready!")
    with open(video_path, "rb") as f:
        video_bytes = f.read()
    st.video(video_bytes)
    st.download_button(
        label="⬇️ DOWNLOAD 5-MINUTE VIDEO MP4 FOR YOUTUBE",
        data=video_bytes,
        file_name="THE_SOUND_IS_LIVE_5MIN.mp4",
        mime="video/mp4",
        type="primary",
        use_container_width=True
    )
    st.info("Upload this file to youtube.com/upload. Title: THE SOUND IS LIVE | Installment 1 (5-Minute Animated Book)")

st.caption("© Oluyomi Abayomi E.O. (Hz) • A.B.A. Live Sound Series • Installment 1 • 5:00 Video")
