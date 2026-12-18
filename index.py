
import uuid
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from guardrail_chatbot import GuardrailChatbot

app = FastAPI(title="Anees AI Assistant")
sessions = {}

class ChatRequest(BaseModel):
    message: str
    session_id: str | None = None

@app.get("/", response_class=HTMLResponse)
def home():
    return HTML

@app.get("/health")
def health():
    return {"status": "online", "assistant": "Anees AI"}

@app.post("/api/chat")
def chat(request: ChatRequest):
    session_id = request.session_id or str(uuid.uuid4())

    if len(request.message) > 10000:
        raise HTTPException(400, "Message is too long.")

    if session_id not in sessions:
        if len(sessions) >= 500:
            raise HTTPException(503, "Please try again later.")
        sessions[session_id] = GuardrailChatbot()

    try:
        answer = sessions[session_id].ask(request.message)
        return {"session_id": session_id, "reply": answer}
    except Exception:
        raise HTTPException(500, "Something went wrong. Please try again.")

HTML = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="theme-color" content="#080d19">
<title>Anees AI — Your Intelligent Assistant</title>
<style>
*{box-sizing:border-box}
body{margin:0;background:#080d19;color:#e8edf7;font-family:Inter,Arial,sans-serif;height:100vh;display:flex;overflow:hidden}
.sidebar{width:260px;background:#0c1322;border-right:1px solid #1d2a40;padding:22px 16px;display:flex;flex-direction:column}
.brand{display:flex;align-items:center;gap:12px;font-size:21px;font-weight:750;margin-bottom:35px}
.logo{width:39px;height:39px;border-radius:13px;background:linear-gradient(135deg,#1685ff,#7049ff);display:grid;place-items:center;font-weight:bold;color:white}
.newchat{border:1px solid #263752;background:#142238;color:#fff;padding:13px;border-radius:10px;text-align:left;cursor:pointer;font-size:14px}
.newchat:hover{background:#1b3150}
.sidebottom{margin-top:auto;color:#7d8ca6;font-size:12px;line-height:1.7}
.main{flex:1;display:flex;flex-direction:column;min-width:0}
.topbar{height:70px;border-bottom:1px solid #1b2940;display:flex;align-items:center;justify-content:space-between;padding:0 28px}
.topbar strong{font-size:15px}
.online{color:#55d99a;font-size:12px}
.content{flex:1;overflow-y:auto;padding:35px 20px}
.welcome{max-width:760px;margin:10vh auto 0;text-align:center}
.welcome h1{font-size:36px;margin-bottom:12px}
.welcome h1 span{background:linear-gradient(90deg,#49a7ff,#9b7bff);background-clip:text;-webkit-background-clip:text;color:transparent}
.welcome p{color:#91a1bb;font-size:15px}
.suggestions{display:grid;grid-template-columns:repeat(2,1fr);gap:12px;margin-top:35px;text-align:left}
.suggestion{background:#101b2d;border:1px solid #263752;color:#dce6f5;padding:17px;border-radius:12px;cursor:pointer}
.suggestion:hover{border-color:#438cff;background:#15243a}
.suggestion small{display:block;color:#8b9bb5;margin-top:7px}
.messages{max-width:800px;margin:auto;display:flex;flex-direction:column;gap:22px}
.message{display:flex;gap:12px;align-items:flex-start;line-height:1.7;white-space:pre-wrap;overflow-wrap:anywhere}
.avatar{width:34px;height:34px;flex-shrink:0;border-radius:11px;display:grid;place-items:center;background:#172c49;color:#69adff;font-size:12px;font-weight:bold}
.user .avatar{background:#26374e;color:#fff}
.bubble{padding:5px 0;flex:1;font-size:15px}
.user .bubble{color:#cbd8eb}
.composer-area{padding:15px 20px 25px}
.composer{max-width:800px;margin:auto;border:1px solid #2a3c57;background:#111c2e;border-radius:17px;padding:10px;display:flex;align-items:flex-end;gap:10px}
.composer textarea{flex:1;resize:none;max-height:150px;min-height:42px;border:0;outline:0;background:transparent;color:white;padding:12px;font:15px Arial}
.composer button{width:43px;height:43px;border:0;border-radius:12px;background:#287eff;color:white;cursor:pointer;font-size:19px}
.composer button:disabled{opacity:.5;cursor:not-allowed}
.note{text-align:center;color:#64748b;font-size:11px;margin-top:12px}
.typing{color:#8ca4c7;font-size:13px}
@media(max-width:650px){.sidebar{display:none}.topbar{padding:0 17px}.welcome h1{font-size:29px}.suggestions{grid-template-columns:1fr}.content{padding:20px 14px}.composer-area{padding:10px 12px 18px}}
</style>
</head>
<body>
<aside class="sidebar">
  <div class="brand"><div class="logo">A</div>Anees AI</div>
  <button class="newchat" onclick="newChat()">＋ &nbsp; New conversation</button>
  <div class="sidebottom">Anees AI Assistant<br>Powered by Anthropic<br><br>Three-layer AI guardrails</div>
</aside>
<main class="main">
  <header class="topbar">
    <strong>Anees AI <span style="color:#7588a5;font-weight:400">/ Assistant</span></strong>
    <span class="online">● Online</span>
  </header>
  <section class="content" id="content">
    <div class="welcome" id="welcome">
      <div class="logo" style="margin:auto;width:58px;height:58px;font-size:22px">A</div>
      <h1>Welcome to <span>Anees AI</span></h1>
      <p>Your intelligent assistant. Ask questions, explore ideas and get things done.</p>
      <div class="suggestions">
        <button class="suggestion" onclick="ask('What can you help me with?')">✦ Explore possibilities<small>What can you help me with?</small></button>
        <button class="suggestion" onclick="ask('What time is it in London?')">◷ World time<small>Check the current time in London</small></button>
        <button class="suggestion" onclick="ask('Calculate 125 × 24')">⌗ Calculator<small>Calculate 125 × 24</small></button>
        <button class="suggestion" onclick="ask('Explain artificial intelligence simply')">✧ Learn something<small>Explain artificial intelligence</small></button>
      </div>
    </div>
    <div class="messages" id="messages"></div>
  </section>
  <footer class="composer-area">
    <div class="composer">
      <textarea id="input" rows="1" placeholder="Message Anees AI..." onkeydown="handleKey(event)" oninput="resizeInput()"></textarea>
      <button id="send" onclick="sendMessage()" title="Send message">↑</button>
    </div>
    <div class="note">Anees AI can make mistakes. Verify important information.</div>
  </footer>
</main>
<script>
let sessionId = crypto.randomUUID();
let busy = false;

const input = document.getElementById('input');
const messages = document.getElementById('messages');
const welcome = document.getElementById('welcome');
const send = document.getElementById('send');
const content = document.getElementById('content');

function resizeInput(){
 input.style.height='auto';
 input.style.height=Math.min(input.scrollHeight,150)+'px';
}
function handleKey(e){
 if(e.key==='Enter'&&!e.shiftKey){
  e.preventDefault();
  sendMessage();
 }
}
function newChat(){
 sessionId=crypto.randomUUID();
 messages.innerHTML='';
 welcome.style.display='block';
 input.focus();
}
function addMessage(text,type){
 welcome.style.display='none';
 const row=document.createElement('div');
 row.className='message '+type;
 const avatar=document.createElement('div');
 avatar.className='avatar';
 avatar.textContent=type==='user'?'YOU':'AI';
 const bubble=document.createElement('div');
 bubble.className='bubble';
 bubble.textContent=text;
 row.append(avatar,bubble);
 messages.appendChild(row);
 content.scrollTop=content.scrollHeight;
 return bubble;
}
function ask(text){
 input.value=text;
 sendMessage();
}
async function sendMessage(){
 const message=input.value.trim();
 if(!message||busy)return;
 busy=true;
 send.disabled=true;
 input.value='';
 resizeInput();
 addMessage(message,'user');
 const loading=addMessage('Anees AI is thinking...','assistant');
 loading.className='bubble typing';
 try{
  const response=await fetch('/api/chat',{
   method:'POST',
   headers:{'Content-Type':'application/json'},
   body:JSON.stringify({message:message,session_id:sessionId})
  });
  const data=await response.json();
  if(!response.ok)throw new Error(data.detail||'Request failed');
  sessionId=data.session_id||sessionId;
  loading.className='bubble';
  loading.textContent=data.reply||'No response received.';
 }catch(error){
  loading.className='bubble';
  loading.textContent='Sorry, an error occurred: '+error.message;
 }
 finally{
  busy=false;
  send.disabled=false;
  input.focus();
  content.scrollTop=content.scrollHeight;
 }
}
</script>
</body>
</html>
"""
