"""Point d'entrée de SIMBO — interface web Python avec NiceGUI."""
from nicegui import app, ui
from app.config import settings
from app.llm.provider import build_provider

provider = build_provider()

@app.get("/health")
def health():
    return {"status": "ok", "app": "SIMBO", "provider": settings.ai_provider}

ui.add_head_html("""
<meta name="theme-color" content="#090b0d">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root { --bg:#090b0d; --panel:#111619; --line:rgba(222,190,126,.16); --gold:#d8ad67; --muted:#87908e; --cyan:#69d9d0; }
body { background:radial-gradient(ellipse at 50% 25%,#17201f 0%,#090b0d 62%); color:#f3eee4; font-family:'DM Sans',sans-serif; }
.q-page { background:transparent!important; }
.simbo-shell { max-width:1420px; margin:auto; min-height:100vh; padding:24px clamp(16px,4vw,58px); }
.topbar { display:flex; align-items:center; justify-content:space-between; border-bottom:1px solid var(--line); padding:4px 0 20px; }
.brand { font:700 22px 'Space Grotesk'; letter-spacing:.24em; color:#f4e8d1; }
.brand span { color:var(--gold); }
.eyebrow { color:var(--muted); font-size:10px; letter-spacing:.2em; text-transform:uppercase; }
.status { color:#9fe0bb; font-size:11px; border:1px solid #315a48; padding:7px 12px; border-radius:30px; }
.content { display:grid; grid-template-columns:minmax(280px,.85fr) minmax(360px,1.15fr); gap:clamp(24px,5vw,76px); align-items:center; padding-top:34px; }
.hero { text-align:center; min-height:610px; display:flex; flex-direction:column; align-items:center; justify-content:center; }
.bust-stage { width:min(100%,420px); height:440px; position:relative; display:grid; place-items:center; }
.aura { position:absolute; width:330px;height:330px;border-radius:50%;background:radial-gradient(circle,rgba(74,204,190,.18),rgba(213,164,85,.09) 42%,transparent 70%);filter:blur(12px); }
.ring { position:absolute;width:310px;height:310px;border:1px solid rgba(216,173,103,.26);border-radius:50%;box-shadow:0 0 42px rgba(90,208,196,.08),inset 0 0 36px rgba(216,173,103,.05); }
.ring:before,.ring:after { content:'';position:absolute;inset:15px;border:1px dashed rgba(105,217,208,.25);border-radius:50%; }
.ring:after { inset:-13px;border-color:rgba(216,173,103,.12); }
.bust { position:relative;width:220px;height:330px;filter:drop-shadow(0 0 24px rgba(75,206,194,.22)); }
.shoulders { position:absolute;bottom:0;left:8px;width:204px;height:122px;border-radius:100px 100px 22px 22px;background:linear-gradient(115deg,#171b1b,#4c3826 45%,#15191a 80%);border:1px solid rgba(218,173,99,.5); }
.neck { position:absolute;bottom:88px;left:82px;width:56px;height:80px;background:linear-gradient(90deg,#181b1a,#8a603c 48%,#211b16);border-radius:18px; }
.head { position:absolute;top:15px;left:49px;width:122px;height:177px;border-radius:48% 48% 43% 43%;background:radial-gradient(ellipse at 40% 27%,#9a7047 0%,#5a3d2c 35%,#211d1a 72%,#101516 100%);border:1px solid rgba(236,190,112,.7);box-shadow:inset 8px 0 22px rgba(245,191,112,.13),inset -10px -8px 25px #090d0d; }
.head:before { content:'';position:absolute;left:20px;right:20px;top:58px;height:2px;background:linear-gradient(90deg,transparent,#e9bd72,transparent);box-shadow:0 0 10px #e9bd72; }
.eyes { position:absolute;top:83px;left:17px;width:88px;display:flex;justify-content:space-between; }
.eyes i { width:27px;height:7px;border-radius:50%;background:#79eee0;box-shadow:0 0 10px #65e9db,0 0 24px #65e9db;transform:rotate(-5deg); }
.nose { position:absolute;top:91px;left:57px;width:12px;height:36px;border-right:1px solid rgba(238,188,113,.65);border-radius:50%; }
.mouth { position:absolute;top:139px;left:45px;width:32px;height:7px;border-bottom:2px solid #d5a56b;border-radius:50%; }
.ornament { position:absolute;top:35px;left:8px;width:104px;height:25px;border-top:2px solid #d7ad69;border-bottom:1px solid rgba(105,217,208,.65);transform:rotate(-5deg);opacity:.85; }
.mark { position:absolute;top:109px;left:59px;width:4px;height:4px;border-radius:50%;background:#e8bc73;box-shadow:0 0 10px #e8bc73; }
.bust-caption { margin-top:4px;color:#d8ad67;font:600 11px 'Space Grotesk';letter-spacing:.28em; }
.chat-panel { background:linear-gradient(145deg,rgba(22,29,30,.94),rgba(12,16,17,.94));border:1px solid var(--line);border-radius:24px;padding:24px;min-height:570px;display:flex;flex-direction:column;box-shadow:0 28px 80px rgba(0,0,0,.24); }
.panel-head { display:flex;justify-content:space-between;align-items:center;padding-bottom:18px;border-bottom:1px solid var(--line); }
.messages { flex:1;display:flex;flex-direction:column;gap:14px;padding:20px 2px;max-height:390px;overflow:auto; }
.msg { max-width:88%;padding:13px 15px;border-radius:15px;font-size:13px;line-height:1.6;white-space:pre-wrap; }
.bot { background:#1b2525;border:1px solid rgba(105,217,208,.14);align-self:flex-start; }
.user { background:#392e20;border:1px solid rgba(216,173,103,.25);align-self:flex-end; }
.composer { border-top:1px solid var(--line);padding-top:16px; }
.composer .q-field__control { background:#0b1011!important;border:1px solid rgba(216,173,103,.22);border-radius:14px!important; }
.q-btn { text-transform:none!important;letter-spacing:.02em; }
.gold-btn { background:linear-gradient(135deg,#d9b36f,#a8793e)!important;color:#111!important;border-radius:13px!important;font-weight:700; }
.quick { display:flex;gap:8px;flex-wrap:wrap;margin-top:12px; }
.quick span { font-size:10px;color:#aab4af;border:1px solid var(--line);padding:7px 10px;border-radius:30px; }
.footer { display:flex;justify-content:space-between;color:#697573;font-size:10px;letter-spacing:.12em;margin-top:24px; }
@media(max-width:850px){.content{grid-template-columns:1fr;gap:8px}.hero{min-height:420px}.bust-stage{height:340px;transform:scale(.82)}.chat-panel{min-height:520px}.simbo-shell{padding:16px}}
</style>
""")

with ui.element("div").classes("simbo-shell"):
    with ui.element("header").classes("topbar"):
        with ui.column().classes("gap-0"):
            ui.label("SIMBO").classes("brand")
            ui.label("AFRICAN INTELLIGENCE COMPANION").classes("eyebrow")
        ui.label("●  SYSTÈME EN LIGNE").classes("status")

    with ui.element("main").classes("content"):
        with ui.element("section").classes("hero"):
            ui.label("UNE PRÉSENCE. UNE INTELLIGENCE.").classes("eyebrow")
            ui.html("""
            <div class="bust-stage" aria-label="Buste lumineux Simbo">
              <div class="aura"></div><div class="ring"></div>
              <div class="bust">
                <div class="shoulders"></div><div class="neck"></div>
                <div class="head"><div class="ornament"></div><div class="eyes"><i></i><i></i></div><div class="nose"></div><div class="mouth"></div><div class="mark"></div></div>
              </div>
            </div>
            """)
            ui.label("SIMBO").classes("bust-caption")
            ui.label("L'intelligence prend forme.").style("color:#87908e;font-size:12px")

        with ui.element("section").classes("chat-panel"):
            with ui.element("div").classes("panel-head"):
                with ui.column().classes("gap-0"):
                    ui.label("Conversation").style("font:600 18px 'Space Grotesk'")
                    ui.label("Votre espace de réflexion").classes("eyebrow")
                ui.label(settings.ai_provider.upper()).style("color:#d8ad67;font-size:10px;letter-spacing:.15em")
            messages = ui.column().classes("messages w-full")
            with messages:
                ui.html('<div class="msg bot">Bonjour, je suis <b>Simbo</b>. Je peux réfléchir avec vous, analyser vos idées et vous aider à construire vos projets. Que souhaitez-vous accomplir aujourd’hui ?</div>')
            with ui.element("div").classes("composer"):
                prompt = ui.input(placeholder="Écrivez votre message à Simbo…").props("outlined dense").classes("w-full")
                async def send_message():
                    text = (prompt.value or "").strip()
                    if not text:
                        return
                    prompt.value = ""
                    with messages:
                        ui.label(text).classes("msg user")
                        waiting = ui.label("Simbo réfléchit…").classes("msg bot")
                    try:
                        answer = await provider.complete(text)
                        waiting.set_text(answer)
                    except Exception as exc:
                        waiting.set_text(f"Je rencontre un problème avec le moteur IA : {exc}")
                    messages.scroll_to(percent=1.0)
                prompt.on("keydown.enter", lambda: send_message())
                ui.button("Envoyer  ↗", on_click=send_message).classes("gold-btn w-full mt-3")
                with ui.row().classes("quick"):
                    ui.label("EXPLORER").classes("eyebrow")
                    ui.html("<span>Développement</span><span>Idées créatives</span><span>Analyse</span>")
    with ui.element("footer").classes("footer"):
        ui.label("SIMBO · VERSION 0.1.0")
        ui.label("CONÇU POUR AUGMENTER LE POTENTIEL HUMAIN")

ui.run(title="SIMBO — African Intelligence Companion", dark=True, reload=False, port=8080)
