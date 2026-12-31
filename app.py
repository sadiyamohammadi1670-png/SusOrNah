import gradio as gr

from core import analyse, from_image, from_media

ABOUT = """
### Got a sus forward? Check it before you send it. 👀
📩 Drop the forward · 📸 Screenshot it · 📺 Upload a TV clip

We catch sus vibes, not absolute truth. Always check a trusted source, bestie.
"""


def check(text, image, media):
    if image:
        text = from_image(image)
    elif media:
        text = from_media(media)
    if not text or not text.strip():
        return "", "Bestie, add some text, a screenshot or a clip."
    words = text.split()
    chunks = [" ".join(words[i:i + 60]) for i in range(0, len(words), 60)]
    result = "\n\n---\n\n".join(analyse(c) for c in chunks[:5])
    if len(chunks) > 5:
        result += "\n\nOnly the first 300 words were checked."
    return text, result


gr.Interface(
    fn=check,
    inputs=[gr.Textbox(label="📩 Drop the forward", lines=5),
            gr.Image(type="filepath", label="📸 Screenshot"),
            gr.File(type="filepath", label="📺 TV clip (audio or video)")],
    outputs=[gr.Textbox(label="What we read"), gr.Textbox(label="🚨 Sus meter")],
    title="SusOrNah 🇮🇳",
    description=ABOUT,
).launch()
