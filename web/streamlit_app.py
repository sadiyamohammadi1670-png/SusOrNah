import os, sys, tempfile
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import streamlit as st
from core import scorer, from_image, from_media

st.set_page_config(page_title="SusOrNah", page_icon="👀")
st.title("SusOrNah 👀")
st.subheader("Ruko. Forward karne se pehle check karo. ✋")
st.write("""We've all seen it. The family group pings at 6 AM:
**"URGENT!! Share with 10 people!!"** 😩

One tap, and a rumour reaches fifty more phones. It can scare people,
cost them money or hurt someone. SusOrNah is your pause button.""")

t1, t2, t3 = st.tabs(["📩 That forward", "📸 That screenshot", "📺 That TV clip"])
typed = t1.text_area("Spill it. What did the group send?", height=150,
                     placeholder="Paste the message here (English works best)")
image = t2.file_uploader("Drop the screenshot", type=["png", "jpg", "jpeg"])
clip = t3.file_uploader("Drop a short clip", type=["mp3", "wav", "m4a", "mp4"])

if st.button("Sus hai ya nah? 🕵️", use_container_width=True):
    with st.spinner("Putting on detective glasses... 🤓"):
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
            st.info("Arre, that's too short. Give me the full gossip. 👂")
        else:
            p = float(scorer()(text))
            if p > 0.75:
                st.error("🚩 Bro... this is SUS. Don't forward it yet.")
            elif p > 0.35:
                st.warning("🤔 Hmm. Something's iffy. Check before you share.")
            else:
                st.success("😌 No big red flags. Still, peek at a trusted source.")
            st.progress(p, text=f"Sus meter: {p:.0%}")
            st.write("**What we read:**", text)

st.divider()
st.write("""**Before you hit forward, ask:**
1. Who said it first?
2. Is a trusted news site reporting it?
3. Is it trying to make you panic?""")
st.caption("I spot writing patterns, not the truth. You make the final call. 💜")
