import gradio as gr
from detector import DeepFakeDetector

detector = DeepFakeDetector()

# ── CSS ──────────────────────────────────────────────────────────────────────
CUSTOM_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=DM+Sans:wght@300;400;500;600&display=swap');

/* ── Reset & Root ── */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

:root {
    --rose:        #F43F5E;
    --rose-light:  #FFE4E9;
    --peach:       #FB923C;
    --peach-light: #FFF0E6;
    --gold:        #F59E0B;
    --teal:        #14B8A6;
    --teal-light:  #CCFBF1;
    --ink:         #1E1B2E;
    --muted:       #6B7280;
    --border:      #F1E8F5;
    --surface:     #FFFFFF;
    --bg:          #FDF8FF;
    --card-shadow: 0 4px 24px rgba(244,63,94,.08), 0 1px 4px rgba(0,0,0,.06);
    --hover-shadow:0 12px 40px rgba(244,63,94,.18), 0 2px 8px rgba(0,0,0,.08);
}

/* ── Page ── */
body, .gradio-container {
    background: var(--bg) !important;
    font-family: 'DM Sans', sans-serif !important;
    color: var(--ink) !important;
}

/* gradient mesh background */
.gradio-container::before {
    content: '';
    position: fixed;
    inset: 0;
    background:
        radial-gradient(ellipse 700px 500px at 10% 20%, rgba(244,63,94,.07) 0%, transparent 60%),
        radial-gradient(ellipse 600px 600px at 90% 80%, rgba(251,146,60,.07) 0%, transparent 60%),
        radial-gradient(ellipse 500px 400px at 50% 50%, rgba(20,184,166,.04) 0%, transparent 70%);
    pointer-events: none;
    z-index: 0;
}

/* ── Wrapper ── */
.dfd-wrapper {
    max-width: 960px;
    margin: 0 auto;
    padding: 40px 20px 60px;
    position: relative;
    z-index: 1;
}

/* ── Header ── */
.dfd-header {
    text-align: center;
    margin-bottom: 40px;
    animation: fadeDown .6s ease both;
}

.dfd-logo-ring {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 72px; height: 72px;
    border-radius: 22px;
    background: linear-gradient(135deg, var(--rose), var(--peach));
    box-shadow: 0 8px 24px rgba(244,63,94,.35);
    font-size: 32px;
    margin-bottom: 18px;
    animation: pop .5s cubic-bezier(.34,1.56,.64,1) .2s both;
}

.dfd-title {
    font-family: 'Playfair Display', serif !important;
    font-size: clamp(28px, 5vw, 44px) !important;
    font-weight: 700 !important;
    background: linear-gradient(135deg, var(--rose) 0%, var(--peach) 50%, var(--gold) 100%);
    -webkit-background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
    background-clip: text !important;
    line-height: 1.15 !important;
    margin-bottom: 10px !important;
}

.dfd-subtitle {
    font-size: 15px !important;
    color: var(--muted) !important;
    font-weight: 400 !important;
    letter-spacing: .01em;
}

/* ── Story Pills ── */
.dfd-pills {
    display: flex;
    justify-content: center;
    gap: 10px;
    margin-bottom: 36px;
    flex-wrap: wrap;
    animation: fadeUp .5s ease .3s both;
}

.dfd-pill {
    display: flex; align-items: center; gap: 6px;
    padding: 6px 14px;
    border-radius: 999px;
    font-size: 12px;
    font-weight: 500;
    letter-spacing: .02em;
    border: 1.5px solid var(--border);
    background: white;
    color: var(--muted);
}

.dfd-pill .dot {
    width: 7px; height: 7px;
    border-radius: 50%;
}

/* ── Card ── */
.dfd-card {
    background: var(--surface);
    border-radius: 24px;
    border: 1.5px solid var(--border);
    box-shadow: var(--card-shadow);
    overflow: hidden;
    transition: box-shadow .3s ease;
    animation: fadeUp .5s ease .4s both;
}

.dfd-card:hover {
    box-shadow: var(--hover-shadow);
}

/* ── Card Header (like an IG post top bar) ── */
.dfd-card-header {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 16px 20px;
    border-bottom: 1.5px solid var(--border);
    background: white;
}

.dfd-avatar {
    width: 38px; height: 38px;
    border-radius: 50%;
    background: linear-gradient(135deg, var(--rose), var(--peach));
    display: flex; align-items: center; justify-content: center;
    font-size: 18px;
    box-shadow: 0 0 0 2.5px white, 0 0 0 4px var(--rose);
}

.dfd-card-meta { flex: 1; }
.dfd-card-meta .name { font-weight: 600; font-size: 14px; color: var(--ink); }
.dfd-card-meta .handle { font-size: 12px; color: var(--muted); }

.dfd-status-badge {
    font-size: 11px;
    font-weight: 600;
    padding: 4px 10px;
    border-radius: 999px;
    background: var(--teal-light);
    color: var(--teal);
    letter-spacing: .04em;
    text-transform: uppercase;
}

/* ── Two-column body ── */
.dfd-body {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 0;
}

@media (max-width: 640px) {
    .dfd-body { grid-template-columns: 1fr; }
}

/* ── Upload Panel ── */
.dfd-upload-panel {
    padding: 28px 24px 24px;
    border-right: 1.5px solid var(--border);
}

.dfd-panel-label {
    font-size: 11px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: .08em;
    color: var(--muted);
    margin-bottom: 14px;
}

/* Gradio image upload override */
.dfd-upload-panel .upload-container,
.dfd-upload-panel .image-container {
    border-radius: 18px !important;
    border: 2px dashed #EDD5F5 !important;
    background: linear-gradient(135deg, #FFF5F7 0%, #FFF8F0 100%) !important;
    transition: border-color .25s, background .25s !important;
    overflow: hidden !important;
    min-height: 240px !important;
}

.dfd-upload-panel .upload-container:hover {
    border-color: var(--rose) !important;
    background: linear-gradient(135deg, #FFEEF2 0%, #FFF3EA 100%) !important;
}

.dfd-upload-panel .upload-container svg { color: var(--rose) !important; }
.dfd-upload-panel .upload-container .upload-text { color: var(--muted) !important; font-size: 13px !important; }

/* ── Results Panel ── */
.dfd-results-panel {
    padding: 28px 24px 24px;
    display: flex;
    flex-direction: column;
    gap: 22px;
}

/* Result badge */
.dfd-result-badge-wrap {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    min-height: 100px;
    gap: 8px;
}

.dfd-result-icon {
    font-size: 52px;
    line-height: 1;
    animation: pop .4s cubic-bezier(.34,1.56,.64,1);
}

.dfd-result-label {
    font-family: 'Playfair Display', serif;
    font-size: 36px;
    font-weight: 700;
    letter-spacing: -.01em;
    line-height: 1;
}

.dfd-result-label.real  { color: var(--teal);  }
.dfd-result-label.fake  { color: var(--rose);  }
.dfd-result-label.empty { color: #D1C4E9; font-size: 22px; font-family: 'DM Sans', sans-serif; font-weight: 400; }

/* Confidence meter */
.dfd-conf-wrap { width: 100%; }

.dfd-conf-header {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin-bottom: 8px;
}

.dfd-conf-title {
    font-size: 11px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: .08em;
    color: var(--muted);
}

.dfd-conf-value {
    font-family: 'Playfair Display', serif;
    font-size: 22px;
    font-weight: 700;
    color: var(--ink);
}

.dfd-bar-track {
    height: 10px;
    background: #F3EBF8;
    border-radius: 999px;
    overflow: hidden;
}

.dfd-bar-fill {
    height: 100%;
    border-radius: 999px;
    transition: width .6s cubic-bezier(.4,0,.2,1);
    background: linear-gradient(90deg, var(--rose), var(--peach));
}

.dfd-bar-fill.real { background: linear-gradient(90deg, var(--teal), #34D399); }

/* Stats row */
.dfd-stats {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
}

.dfd-stat-card {
    padding: 14px;
    background: var(--bg);
    border-radius: 14px;
    border: 1.5px solid var(--border);
}

.dfd-stat-card .stat-val {
    font-family: 'Playfair Display', serif;
    font-size: 20px;
    font-weight: 700;
    color: var(--ink);
}

.dfd-stat-card .stat-lbl {
    font-size: 11px;
    color: var(--muted);
    font-weight: 500;
    margin-top: 2px;
}

/* ── Analyze Button ── */
.dfd-footer {
    padding: 18px 24px 24px;
    border-top: 1.5px solid var(--border);
    display: flex;
    align-items: center;
    gap: 14px;
}

.dfd-btn button {
    background: linear-gradient(135deg, var(--rose) 0%, var(--peach) 100%) !important;
    color: white !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 600 !important;
    font-size: 14px !important;
    border: none !important;
    border-radius: 14px !important;
    padding: 13px 28px !important;
    cursor: pointer !important;
    letter-spacing: .02em !important;
    box-shadow: 0 4px 16px rgba(244,63,94,.3) !important;
    transition: transform .2s, box-shadow .2s !important;
}

.dfd-btn button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 28px rgba(244,63,94,.4) !important;
}

.dfd-btn button:active {
    transform: translateY(0) !important;
}

.dfd-hint {
    font-size: 12px;
    color: var(--muted);
    line-height: 1.5;
}

/* ── Footer watermark ── */
.dfd-watermark {
    text-align: center;
    margin-top: 30px;
    font-size: 12px;
    color: #C4B5D8;
    animation: fadeUp .5s ease .6s both;
}

/* ── Animations ── */
@keyframes fadeDown {
    from { opacity: 0; transform: translateY(-20px); }
    to   { opacity: 1; transform: translateY(0); }
}

@keyframes fadeUp {
    from { opacity: 0; transform: translateY(16px); }
    to   { opacity: 1; transform: translateY(0); }
}

@keyframes pop {
    from { opacity: 0; transform: scale(.6); }
    to   { opacity: 1; transform: scale(1); }
}

/* ── Hide Gradio chrome ── */
footer { display: none !important; }
.gradio-container > .main > .wrap { gap: 0 !important; }
"""

# ── Result HTML builder ─────────────────────────────────────────────────────
def build_result_html(label: str, confidence: float) -> str:
    pct       = round(confidence * 100, 1)
    is_real   = label.upper() == "REAL"
    icon      = "✅" if is_real else "🚫"
    cls       = "real" if is_real else "fake"
    bar_cls   = "real" if is_real else ""
    verdict   = "Authentic" if is_real else "Manipulated"
    risk      = "Low" if is_real else "High"
    risk_col  = "#14B8A6" if is_real else "#F43F5E"

    return f"""
    <div class="dfd-result-badge-wrap">
        <div class="dfd-result-icon" style="animation: pop .4s cubic-bezier(.34,1.56,.64,1)">{icon}</div>
        <div class="dfd-result-label {cls}">{label.upper()}</div>
    </div>

    <div class="dfd-conf-wrap">
        <div class="dfd-conf-header">
            <span class="dfd-conf-title">Confidence</span>
            <span class="dfd-conf-value">{pct}%</span>
        </div>
        <div class="dfd-bar-track">
            <div class="dfd-bar-fill {bar_cls}" style="width:{pct}%"></div>
        </div>
    </div>

    <div class="dfd-stats">
        <div class="dfd-stat-card">
            <div class="stat-val">{verdict}</div>
            <div class="stat-lbl">Verdict</div>
        </div>
        <div class="dfd-stat-card">
            <div class="stat-val" style="color:{risk_col}">{risk}</div>
            <div class="stat-lbl">Risk Level</div>
        </div>
    </div>
    """


def empty_result_html() -> str:
    return """
    <div class="dfd-result-badge-wrap" style="min-height:200px">
        <div style="font-size:52px; opacity:.25">🔍</div>
        <div class="dfd-result-label empty">Upload an image<br>to get started</div>
    </div>
    """


# ── Prediction wrapper ────────────────────────────────────────────────────────
def analyze(image):
    if image is None:
        return empty_result_html()
    label, confidence, *_ = detector.predict(image)
    return build_result_html(label, confidence)


# ── Gradio Blocks UI ──────────────────────────────────────────────────────────
with gr.Blocks(css=CUSTOM_CSS, title="Deep Fake Detective") as demo:

    # ── Outer wrapper ──
    with gr.Column(elem_classes=["dfd-wrapper"]):

        # ── Header ──
        gr.HTML("""
        <div class="dfd-header">
            <div class="dfd-logo-ring">🕵️</div>
            <h1 class="dfd-title">Deep Fake Detective</h1>
            <p class="dfd-subtitle">AI-powered image authenticity analysis · Instant results</p>
        </div>

        <div class="dfd-pills">
            <span class="dfd-pill"><span class="dot" style="background:#14B8A6"></span>Real-time Analysis</span>
            <span class="dfd-pill"><span class="dot" style="background:#F43F5E"></span>Deep Learning Model</span>
            <span class="dfd-pill"><span class="dot" style="background:#F59E0B"></span>Confidence Score</span>
        </div>
        """)

        # ── Card ──
        with gr.Column(elem_classes=["dfd-card"]):

            # Card top bar
            gr.HTML("""
            <div class="dfd-card-header">
                <div class="dfd-avatar">🕵️</div>
                <div class="dfd-card-meta">
                    <div class="name">Deep Fake Detective</div>
                    <div class="handle">@deepfake.detective</div>
                </div>
                <span class="dfd-status-badge">● Live</span>
            </div>
            """)

            # Two-column body
            with gr.Row(elem_classes=["dfd-body"]):

                # Left – upload
                with gr.Column(elem_classes=["dfd-upload-panel"]):
                    gr.HTML('<div class="dfd-panel-label">📸 Upload Image</div>')
                    image_input = gr.Image(
                        type="pil",
                        label="",
                        show_label=False,
                        height=270,
                        sources=["upload", "clipboard"],
                    )

                # Right – results
                with gr.Column(elem_classes=["dfd-results-panel"]):
                    gr.HTML('<div class="dfd-panel-label">🔎 Analysis Result</div>')
                    result_html = gr.HTML(value=empty_result_html())

            # Footer bar with button
            with gr.Row(elem_classes=["dfd-footer"]):
                analyze_btn = gr.Button(
                    "✦  Analyze Image",
                    elem_classes=["dfd-btn"],
                    variant="primary",
                )
                gr.HTML("""
                <div class="dfd-hint">
                    Supports JPG, PNG, WEBP<br>
                    Results in under a second
                </div>
                """)

        # ── Watermark ──
        gr.HTML('<div class="dfd-watermark">Deep Fake Detective · Powered by AI</div>')

    # ── Events ──
    analyze_btn.click(fn=analyze, inputs=[image_input], outputs=[result_html])
    image_input.change(fn=analyze, inputs=[image_input], outputs=[result_html])


if __name__ == "__main__":
    demo.launch()