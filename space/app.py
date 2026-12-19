import gradio as gr

from model import generate, load_model, stoi

model = load_model()


def run(start_text, temperature, length):
    kept = "".join(c for c in start_text if c in stoi)
    dropped = sorted(set(c for c in start_text if c not in stoi))
    note = ""
    if dropped:
        note = "Ignored characters not in BardGPT's vocabulary: " + " ".join(repr(c) for c in dropped)
    text = generate(model, kept, max_new_tokens=int(length), temperature=float(temperature))
    return text, note


with gr.Blocks(title="BardGPT") as demo:
    gr.Markdown(
        "# BardGPT\n"
        "A tiny character-level GPT (1.8M parameters) trained from scratch on Tiny Shakespeare. "
        "Give it a start, and it writes the rest, one character at a time."
    )
    with gr.Row():
        with gr.Column():
            start = gr.Textbox(label="Start text", value="ROMEO:", lines=3)
            temperature = gr.Slider(0.2, 1.5, value=0.8, step=0.05, label="Temperature")
            length = gr.Slider(100, 1000, value=400, step=50, label="Length (characters)")
            button = gr.Button("Generate", variant="primary")
        with gr.Column():
            output = gr.Textbox(label="BardGPT writes", lines=20)
            note = gr.Markdown()
    button.click(run, inputs=[start, temperature, length], outputs=[output, note])

if __name__ == "__main__":
    demo.launch()
