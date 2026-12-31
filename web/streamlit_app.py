import os, sys, tempfile
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import streamlit as st
from core import scorer, from_image, from_media

st.set_page_config(page_title="SusOrNah", page_icon="👀")
st.markdown("""<style>
.stApp {background:linear-gradient(135deg,#ff9a9e,#fad0c4,#fbc2eb,#a6c1ee,#84fab0);
  background-size:400% 400%; animation:move 12s ease infinite;}
@keyframes move {0%,100%{background-position:0% 50%} 50%{background-position:100% 50%}}
.stApp p, .stApp label, .stApp small {color:#2b0b45; font-weight:600;}
.stApp textarea {background:#fff; color:#111;}
[data-testid="stFileUploaderDropzone"] {background:#fff;}
.stButton button {background:#2b0b45; border:0; border-radius:40px; padding:14px;}
.stButton button p {color:#fff; font-size:22px;}
.big {text-align:center; font-size:64px; font-weight:900; color:#2b0b45;}
.card {background:#fff; border-radius:24px; padding:24px; text-align:center;
  font-size:30px; font-weight:900; color:#2b0b45; box-shadow:8px 8px 0 #2b0b45;}
</style>
<div class="big">👀 SusOrNah</div>""", unsafe_allow_html=True)

t1, t2, t3 = st.tabs(["💬 Text", "📸 Pic", "📺 Clip"])
typed = t1.text_area("Spill the tea ☕", height=130)
image = t2.file_uploader("Drop it 📸", type=["png", "jpg", "jpeg"])
clip = t3.file_uploader("Play it 🎬", type=["mp3", "wav", "m4a", "mp4"])

if st.button("SUS? 🕵️", use_container_width=True):
    with st.spinner("👀"):
        text = typed
        if image:
            text = from_image(image)
        elif clip:
            with tempfile.NamedTemporaryFile(suffix=os.path.splitext(clip.name)[1]) as f:
                f.write(clip.getvalue())
                f.flush()
                text = from_media(f.name)
        text = " ".join(text.split()[:60])
    if len(text.split()) < 6:
        st.markdown('<div class="card">Please paste a full sentence</div>', unsafe_allow_html=True)
    else:
        p = float(scorer()(text))
        msg = "🚩 SUS!" if p > 0.75 else "🤨 Hmm..." if p > 0.35 else "ℹ️ No fake-style pattern found (not fact-checked)"
        st.markdown(f'<div class="card">{msg}<br>{p:.0%} sus</div>', unsafe_allow_html=True)
        if p <= 0.35:
            pass
        st.write("Still check a trusted source 💜")
