import os, sys, tempfile
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import streamlit as st
from core import scorer, from_image, from_media

st.set_page_config(page_title="SusOrNah", page_icon="👀")
st.markdown("""<style>
.stApp {background: linear-gradient(160deg,#14082b,#2b0b45 55%,#05233b);}
.stApp p, .stApp label, .stApp h1, .stButton button p {color:#fff;}
.stApp textarea {background:#fff; color:#111;}
.stButton button {width:100%; border:0; border-radius:30px;
  background:linear-gradient(90deg,#ff3d8b,#7b5cff);}
</style>""", unsafe_allow_html=True)
st.title("SusOrNah 👀")
st.write("**Got a sus forward? Check it before you send it.** 🇮🇳")

t1, t2, t3 = st.tabs(["📩 Forward", "📸 Screenshot", "📺 TV clip"])
typed = t1.text_area("Paste the message", height=150)
image = t2.file_uploader("Upload a screenshot", type=["png", "jpg", "jpeg"])
clip = t3.file_uploader("Upload a short clip", type=["mp3", "wav", "m4a", "mp4"])

if st.button("Vibe check 🚨"):
    with st.spinner("Checking the vibes..."):
        text = typed
        if image:
            text = from_image(image)
        elif clip:
            with tempfile.NamedTemporaryFile(suffix=os.path.splitext(clip.name)[1]) as f:
                f.write(clip.getvalue())
                f.flush()
                text = from_media(f.name)
        text = " ".join(text.split()[:60])
        if len(text) < 15:
            st.warning("Bestie, give me a bit more text.")
        else:
            p = float(scorer()(text))
            show = st.error if p > 0.75 else st.warning if p > 0.35 else st.success
            show("🚩 Major sus" if p > 0.75 else "🤔 Hmm, unsure" if p > 0.35 else "✅ No big red flags")
            st.progress(p, text=f"Sus meter: {p:.0%}")
            st.write("What we read:", text)
st.caption("We judge writing patterns, not truth. Check a trusted source.")
