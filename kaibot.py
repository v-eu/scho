# -*- coding: utf-8 -*-
from flask import Flask, request, render_template_string
import uuid, random, os

app = Flask(__name__)
os.makedirs("messages", exist_ok=True)

NEW_YEAR_MESSAGES = [
    "سنة جديدة، أمل جديد 💖",
    "ابتسم، القادم أجمل ✨",
    "2026 سنة الأمل 🌟 نتمنى لك راحة وفرح",
    "كل عام وأنت بخير 🎉",
    "كل يوم فرصة جديدة للتألق 🌸",
    "احتفل بالحياة واستمتع بكل لحظة 🎊"
]

LAYOUT_HTML = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Kay Gift 2026 🎁</title>
<script src="https://cdn.jsdelivr.net/npm/canvas-confetti@1.5.1/dist/confetti.browser.min.js"></script>
<style>
:root { --pink:#ff69b4; --dark:#0a0a0a; --purple:#1a001a; }
body { margin:0; font-family:'Segoe UI', Tahoma, sans-serif;
background: radial-gradient(circle, var(--purple), var(--dark));
color:white; min-height:100vh; display:flex; align-items:center; justify-content:center; }
.container { max-width:400px; width:90%; padding:25px; background:rgba(20,20,20,0.9);
border-radius:30px; box-shadow: 0 0 30px rgba(255,105,180,0.3); text-align:center;
border:1px solid rgba(255,105,180,0.2); position:relative; }
h1 { color:var(--pink); text-shadow:0 0 10px var(--pink); }
textarea { width:100%; height:100px; border-radius:15px; border:none; padding:15px; font-size:15px;
margin-bottom:15px; box-sizing: border-box; background:#fff; color:#333; }
button { width:100%; padding:14px; border:none; border-radius:15px; background:var(--pink);
color:white; font-weight:bold; cursor:pointer; transition:0.3s; margin-top:10px; }
button:hover { transform:scale(1.02); background:#ff4da6; }
.link-box { margin-top:20px; padding:15px; background: rgba(0,255,204,0.1);
border:1px dashed #00ffcc; border-radius:15px; word-break:break-all; font-size:13px; }
.gift-icon { font-size:80px; cursor:pointer; display:block; margin:20px auto;
animation:pulse 1.5s infinite; transition:0.3s; }
@keyframes pulse { 0%{transform:scale(1);} 50%{transform:scale(1.1);} 100%{transform:scale(1);} }
.hidden-msg { display:none; font-size:22px; line-height:1.6; animation:fadeIn 1s; }
@keyframes fadeIn { from{opacity:0;} to{opacity:1;} }
.sticker { position:fixed; font-size:50px; z-index:-1; animation: float 6s ease-in-out infinite; }
@keyframes float { 0%,100%{transform:translateY(0) rotate(0);} 50%{transform:translateY(-20px) rotate(10deg);} }
</style>
</head>
<body>

<div class="sticker" style="top:10%; left:5%;">🎀</div>
<div class="sticker" style="bottom:10%; right:5%;">✨</div>

<div class="container">
<h1>Kay Gift 🎁</h1>

{% if gift_content %}
<div id="gift-section">
<p>لديك هدية سرية! اضغط لفتحها 👇</p>
<span class="gift-icon" onclick="openGift()">🎁</span>
</div>
<div id="message-section" class="hidden-msg">
<p>{{ gift_content }}</p>
<a href="/" style="text-decoration:none;"><button>أرسل هدية جديدة 💌</button></a>
</div>
{% else %}
<form method="post">
<textarea name="message" placeholder="اكتب أمنيتك هنا...">{{ input_val }}</textarea>
<button name="action" value="create">🔗 إنشاء رابط الهداية</button>
<button name="action" value="random" style="background:transparent; border:1px solid var(--pink); color:var(--pink);">🎲 رسالة عشوائية</button>
</form>
{% if share_link %}
<div class="link-box"><code>{{ share_link }}</code></div>
{% endif %}
{% endif %}
</div>

<script>
function openGift() {
document.getElementById('gift-section').style.display='none';
document.getElementById('message-section').style.display='block';
confetti({particleCount:150, spread:70, origin:{y:0.6}, colors:['#ff69b4','#ffffff','#ffd700']});
}
</script>
</body>
</html>
"""

@app.route("/", methods=["GET","POST"])
def home():
    share_link,input_val,gift_content=None,"",None
    mid=request.args.get("id")
    if mid:
        path=f"messages/{mid}.txt"
        if os.path.exists(path):
            with open(path,"r",encoding="utf-8") as f: gift_content=f.read()
    if request.method=="POST":
        action=request.form.get("action")
        msg=random.choice(NEW_YEAR_MESSAGES) if action=="random" else request.form.get("message","").strip()
        if msg:
            new_id=str(uuid.uuid4())[:8]
            with open(f"messages/{new_id}.txt","w",encoding="utf-8") as f: f.write(msg)
            share_link=f"{request.host_url}?id={new_id}"
            input_val=msg
    return render_template_string(LAYOUT_HTML, share_link=share_link, input_val=input_val, gift_content=gift_content)

if __name__=="__main__":
    app.run(debug=True)