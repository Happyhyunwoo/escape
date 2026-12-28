"""BRICK RAIL MUSEUM — original child-friendly 3D quiz escape game.
Run: streamlit run brick_rail_museum.py
Requires Streamlit and an internet connection for the Three.js CDN.
All models, UI and sound effects are generated in the browser.
"""
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="브릭 철도 박물관 | 퀴즈 탐험", page_icon="🚆", layout="wide", initial_sidebar_state="collapsed")
st.markdown("""<style>.stApp{background:#e8f1f6}[data-testid="stHeader"]{background:transparent}.block-container{max-width:1200px;padding-top:.8rem;padding-bottom:1rem}</style>""", unsafe_allow_html=True)

GAME_HTML = r'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><title>브릭 철도 박물관</title>
<style>
*{box-sizing:border-box}html,body{margin:0;font-family:system-ui,-apple-system,"Apple SD Gothic Neo",sans-serif;background:#e8f1f6;color:#183449}button{font:inherit;cursor:pointer;touch-action:manipulation}button:focus-visible{outline:3px solid #ef9d13;outline-offset:2px}button:disabled{opacity:.45;cursor:default}
.shell{max-width:1160px;margin:auto;padding:8px}.top{display:flex;justify-content:space-between;align-items:center;gap:8px;margin:0 0 9px}.brand{font:950 clamp(21px,4vw,30px)/1.1 system-ui;color:#193f5d;letter-spacing:-1.5px}.brand small{display:block;font-size:10px;font-weight:800;color:#496d88;letter-spacing:2px;margin-top:5px}.topButtons{display:flex;gap:5px}.btn{background:#fff;color:#24465f;border:1px solid #a5bdce;border-bottom:3px solid #87a6be;border-radius:8px;padding:8px 10px;font-size:12px;font-weight:800;white-space:nowrap}
#stage{height:clamp(440px,65vw,650px);position:relative;background:#c1e5f7;border:3px solid #284c66;border-radius:13px;overflow:hidden;touch-action:none;isolation:isolate}#view{position:absolute;inset:0;touch-action:none}#view canvas{display:block;width:100%;height:100%;outline:none}#hud{position:absolute;inset:0;pointer-events:none}.stats{display:flex;gap:6px;align-items:center;margin:10px}.badge{background:#fffef4f2;color:#203f56;border:1px solid #c1d7df;box-shadow:0 2px 0 #8ab0c0;border-radius:7px;padding:8px 12px;font-size:12px;font-weight:800}.badge strong{font-size:16px;color:#b37520}.keys{display:flex;gap:3px;align-items:center}.keyIcon{filter:grayscale(1);opacity:.4;font-size:18px}.keyIcon.got{filter:none;opacity:1}.spacer{flex:1}#minimap{position:absolute;right:10px;top:59px;width:126px;height:111px;background:#fffef5;border:2px solid #557a95;border-radius:6px;box-shadow:0 2px #587789}#hint{position:absolute;top:53px;left:12px;max-width:calc(100% - 154px);padding:8px 10px;border-radius:7px;background:#fdfbf2ed;color:#254860;font-weight:800;font-size:12px;line-height:1.45}#cross{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);color:white;font-size:22px;text-shadow:0 1px 3px #142d3d}#toast{position:absolute;left:50%;bottom:20px;transform:translateX(-50%);max-width:90%;width:max-content;background:#213e58ee;color:#fff;padding:10px 15px;border-radius:9px;font-size:13px;font-weight:700;text-align:center}#toast[hidden]{display:none}
.overlay{position:absolute;inset:0;z-index:10;background:linear-gradient(120deg,#d4e9f3f7,#dbeaf2ab);display:flex;justify-content:center;align-items:center;padding:14px;overflow:auto}.overlay[hidden]{display:none}.panel{width:min(490px,100%);background:#fffdf3;border:3px solid #c9dce3;border-radius:16px;box-shadow:5px 6px #8ba7b2aa;padding:22px;text-align:center}.eyebrow{font-size:11px;font-weight:900;letter-spacing:1.4px;color:#507a96}.panel h1{font-size:clamp(24px,5vw,39px);line-height:1.13;color:#173d58;margin:9px 0}.panel p{font-size:14px;line-height:1.6;color:#496274;margin:8px 0 15px}.trainTags{display:flex;flex-wrap:wrap;justify-content:center;gap:5px;margin:10px 0 15px}.tag{font-size:11px;font-weight:800;padding:5px 8px;border-radius:4px;background:#e5eef4;color:#2a4a65}.primary{padding:12px 17px;width:100%;border:1px solid #ffdf87;border-bottom:4px solid #ba8a26;border-radius:8px;background:#ffd160;color:#1c3b50;font-weight:950;font-size:16px}.primary:active{transform:translateY(2px)}.plain{border:0;background:none;text-decoration:underline;color:#43697f;font-size:12px;padding:8px 4px}.quizPanel{width:min(520px,100%);text-align:left;padding:20px}.quizPanel h2{font-size:clamp(20px,4vw,29px);line-height:1.35;margin:8px 0 15px;word-break:keep-all}.answers{display:grid;grid-template-columns:1fr 1fr;gap:8px}.answer{display:flex;align-items:center;justify-content:center;min-height:52px;text-align:center;font-weight:850;font-size:17px;padding:10px 6px;background:#e6f1f7;border:2px solid #b5d0dc;border-bottom:4px solid #8db1c5;border-radius:9px;color:#1f435c}.answer.good{background:#cef0d4;border-color:#69ae77}.answer.wrong{background:#ffebc4;border-color:#dfa44c}.answer:disabled{opacity:1;cursor:default}.feedback{min-height:37px;font-size:13px;line-height:1.5;margin:12px 0;color:#305974;font-weight:700}.row{display:flex;gap:8px;align-items:center}.controls{display:flex;justify-content:space-between;gap:8px;align-items:center;margin-top:9px;background:#f9fcfd;border:1px solid #a9c4d5;border-radius:12px;padding:9px;touch-action:none}.dpad{display:grid;grid-template-columns:repeat(3,44px);grid-template-rows:repeat(2,37px);gap:4px}.control{border:1px solid #a8c3d4;border-bottom:3px solid #88abba;color:#1d4861;background:#e6f1f7;border-radius:7px;font-size:18px;font-weight:900;touch-action:none;user-select:none;-webkit-user-select:none}.control.active{background:#fbd05b;border-color:#d6a437}.actionRow{display:flex;align-items:center;gap:6px}.actionRow .btn{padding:12px 10px}.actionRow .interact{background:#ffcf5b;border-color:#d2a342;font-size:14px}.actionRow .ready{background:#8bdba3;border-color:#519b6a}.instructions{font-size:11px;color:#557184;margin:7px 3px;line-height:1.5}.controls small{display:block;color:#557184;font-size:10px}.error{font-size:12px;color:#a5522c;margin:6px 0;line-height:1.5}.celebration{font-size:37px;margin:0;letter-spacing:4px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0)}
.shell:fullscreen{background:#e8f1f6;max-width:none;width:100%;overflow:auto}.shell:fullscreen #stage{height:calc(100vh - 155px);min-height:280px;max-height:none}
@media(max-width:540px){.shell{padding:4px}.top{margin-bottom:6px}.brand{font-size:19px}.brand small{font-size:8px;letter-spacing:1px}.btn{font-size:10px;padding:6px}.topButtons{gap:3px}#stage{height:390px;border-width:2px}.panel{padding:13px;border-width:2px}.panel h1{font-size:25px}.panel p{font-size:12px;margin:7px 0}.tag{font-size:10px}.primary{padding:10px}.stats{margin:5px;gap:4px}.badge{padding:5px 6px;font-size:10px}.badge strong{font-size:13px}.keyIcon{font-size:14px}#minimap{width:93px;height:82px;top:44px;right:6px}#hint{top:44px;left:6px;max-width:calc(100% - 109px);font-size:11px;padding:6px}#toast{font-size:11px;bottom:8px;padding:7px}.controls{padding:5px;gap:3px}.dpad{grid-template-columns:repeat(3,36px);grid-template-rows:repeat(2,34px);gap:3px}.actionRow{gap:3px}.actionRow .btn{font-size:11px;padding:8px 6px}.actionRow .interact{font-size:12px}.quizPanel h2{font-size:20px;margin:5px 0 8px}.answer{min-height:43px;font-size:14px}.feedback{min-height:26px;font-size:12px;margin:8px 0}.quizPanel .eyebrow{font-size:10px}}
</style></head><body>
<main class="shell"><header class="top"><div class="brand">브릭 철도 박물관<small>BRICK RAIL MUSEUM · QUIZ QUEST</small></div><div class="topButtons"><button id="soundBtn" class="btn" aria-pressed="true">♪ 소리</button><button id="pauseBtn" class="btn" disabled>Ⅱ 정지</button><button id="resetBtn" class="btn" disabled>↻ 처음</button></div></header>
<div id="stage"><div id="view"></div><div id="hud" hidden><div class="stats"><div class="badge">열쇠 <strong id="count">0/5</strong></div><div class="badge keys" id="keyIcons" aria-label="수집한 열쇠"></div><div class="spacer"></div><div class="badge">탐험 <span id="time">00:00</span></div></div><p id="hint">전시관의 퀴즈 단말기로 가 보세요.</p><canvas id="minimap" width="200" height="176" aria-label="박물관 지도"></canvas><div id="cross">+</div><div id="toast" hidden role="status"></div></div>
<div id="intro" class="overlay"><div class="panel"><div class="eyebrow">다섯 열쇠를 찾아라!</div><h1>기차들의 비밀<br>브릭 철도 박물관</h1><p>다섯 전시관을 둘러보고 퀴즈를 풀어요.<br>열쇠 5개를 모아 황금 출입문을 열면 성공!</p><div class="trainTags"><span class="tag">🚄 KTX-산천</span><span class="tag">🚄 KTX-청룡</span><span class="tag">🚆 ITX-새마을</span><span class="tag">🚃 무궁화호</span><span class="tag">🚇 2호선</span></div><p>상식 · 수학 · 넌센스 · 과학<br>틀려도 괜찮아요. 힌트를 보고 다시 풀 수 있어요.</p><button class="primary" id="startBtn">탐험 시작!</button><div id="loadMsg" class="error" role="status"></div><button id="guideBtn" class="plain">조작 방법 보기</button><p id="guideText" hidden>W/A/S/D로 이동, 마우스 드래그나 ←/→로 시점 회전, E로 조사해요. 휴대폰에서는 아래 버튼과 화면 드래그를 사용하세요.</p></div></div>
<div id="quiz" class="overlay" hidden><section class="panel quizPanel" role="dialog" aria-label="퀴즈"><div class="eyebrow" id="quizCategory"></div><h2 id="question"></h2><div id="answers" class="answers"></div><div id="feedback" class="feedback" aria-live="polite"></div><button id="continueBtn" class="primary" hidden>열쇠 받기!</button><button id="closeQuiz" class="plain">나중에 다시 풀기</button></section></div>
<div id="paused" class="overlay" hidden><div class="panel"><h1>잠깐 쉬어요!</h1><p>탐험 시간도 잠시 멈췄어요.</p><button id="resumeBtn" class="primary">계속 탐험</button></div></div>
<div id="won" class="overlay" hidden><div class="panel"><p class="celebration">🏅 🚆 🔑</p><h1>박물관 탈출 성공!</h1><p id="winText"></p><button id="againBtn" class="primary">새로운 퀴즈로 다시 탐험</button></div></div>
</div>
<section class="controls" aria-label="조작 버튼"><div class="dpad"><span></span><button data-hold="forward" class="control" aria-label="앞으로">▲</button><span></span><button data-hold="left" class="control" aria-label="왼쪽 이동">◀</button><button data-hold="back" class="control" aria-label="뒤로">▼</button><button data-hold="right" class="control" aria-label="오른쪽 이동">▶</button></div><div class="actionRow"><button data-hold="turnLeft" class="control btn" aria-label="왼쪽 보기">↶</button><button data-hold="turnRight" class="control btn" aria-label="오른쪽 보기">↷</button><button id="interactBtn" class="btn interact" disabled>조사 · E</button><button id="fullBtn" class="btn" aria-label="전체화면">⛶</button></div></section>
<p class="instructions">W/A/S/D 또는 방향 버튼 · 화면 드래그 / ← → 시점 · E 조사 · P 일시 정지 · F 전체화면</p><div class="sr" aria-live="polite" id="announce"></div></main>
<script>
'use strict';
const $=id=>document.getElementById(id);
const WORLD={minX:-15.5,maxX:15.5,minZ:-14.5,maxZ:14.5};
const EXHIBITS=[
 {name:'KTX-산천',short:'산천',category:'수학',x:-8.6,z:-9.2,side:-1,body:0xeff4f5,stripe:0x235fba,accent:0x98b5c8,shape:'sancheon'},
 {name:'KTX-청룡',short:'청룡',category:'과학',x:8.6,z:-9.2,side:1,body:0xddebf1,stripe:0x087ad1,accent:0x33b5df,shape:'cheongryong'},
 {name:'ITX-새마을',short:'새마을',category:'상식',x:-8.6,z:-1.2,side:-1,body:0xe8e9e7,stripe:0xd64b48,accent:0x426079,shape:'itx'},
 {name:'무궁화호',short:'무궁화',category:'넌센스',x:8.6,z:-1.2,side:1,body:0xf0e3c6,stripe:0xda6250,accent:0x2e62a0,shape:'mugunghwa'},
 {name:'서울 지하철 2호선',short:'2호선',category:'수학',x:-8.6,z:6.8,side:-1,body:0xe0e7ea,stripe:0x21a563,accent:0x197b53,shape:'metro'}
];
const BANK={
 '수학':[
 ['3 + 2는 얼마일까요?',['4','5','6','7'],1,'3에서 두 번 더 세어 보세요.','3 + 2 = 5예요.'],
 ['8 - 3은 얼마일까요?',['5','4','6','3'],0,'8에서 3개를 빼 보세요.','8 - 3 = 5예요.'],
 ['7보다 1 큰 수는?',['6','7','8','9'],2,'7 다음 수를 생각해 봐요.','7 다음은 8이에요.'],
 ['기차가 4칸, 2칸 더 연결하면 몇 칸?',['5칸','7칸','8칸','6칸'],3,'4와 2를 더해요.','4 + 2 = 6칸!'],
 ['어느 수가 가장 클까요?',['2','9','5','6'],1,'수를 차례대로 세어 보세요.','9가 가장 커요.'],
 ['10에서 4를 빼면?',['4','5','6','7'],2,'10개 중 4개를 치워 보세요.','10 - 4 = 6이에요.'],
 ['세모의 꼭짓점은 몇 개일까요?',['3개','2개','4개','5개'],0,'세모의 뾰족한 곳을 세어 봐요.','세모의 꼭짓점은 3개예요.'],
 ['2, 4, 6, 다음에 올 수는?',['7','9','10','8'],3,'2씩 커지고 있어요.','6 + 2 = 8이에요.'],
 ['5 + 5는?',['8','9','10','11'],2,'손가락 다섯 개를 두 번 세어 봐요.','5와 5를 더하면 10!'],
 ['사과 6개 중 1개를 먹으면?',['7개','5개','4개','6개'],1,'6에서 하나를 빼요.','6 - 1 = 5개예요.']
 ],
 '과학':[
 ['물은 얼면 무엇이 될까요?',['구름','모래','얼음','나무'],2,'냉동실에서 물이 변하는 모습을 생각해요.','물이 얼면 얼음이 돼요.'],
 ['식물이 자라는 데 필요한 것은?',['햇빛과 물','사탕','휴대전화','장난감'],0,'화분에 무엇을 주는지 생각해 봐요.','식물은 햇빛과 물이 필요해요.'],
 ['낮에 지구를 밝게 비추는 것은?',['달','태양','별똥별','손전등'],1,'하늘에서 가장 밝은 것을 떠올려요.','태양이 낮을 밝게 비춰요.'],
 ['물고기는 어디에서 살까요?',['책상','나무 위','불 속','물속'],3,'물고기가 헤엄치는 곳이에요.','물고기는 물속에서 살아요.'],
 ['우리가 숨 쉴 때 필요한 기체는?',['산소','모래','소금','얼음'],0,'공기 속에 들어 있어요.','사람은 숨 쉴 때 산소가 필요해요.'],
 ['비가 오면 땅은 어떻게 될까요?',['뜨거워져요','젖어요','항상 얼어요','사라져요'],1,'물이 땅에 닿아요.','비가 오면 땅이 젖어요.'],
 ['자석에 잘 붙는 것은?',['종이','나무','철 클립','유리'],2,'철로 만든 물건을 골라요.','철 클립은 자석에 잘 붙어요.'],
 ['우리 몸에서 소리를 듣는 곳은?',['코','손','눈','귀'],3,'양쪽 얼굴에 붙어 있어요.','귀로 소리를 들어요.']
 ],
 '상식':[
 ['횡단보도 신호등이 빨간색이면?',['뛰어가요','멈춰요','뒤로 걸어요','눈을 감아요'],1,'빨간 신호는 멈추라는 뜻이에요.','빨간불에는 멈춰 기다려요.'],
 ['기차를 기다리는 곳은?',['수영장','운동장','승강장','주방'],2,'역에서 기차가 오는 곳이에요.','승강장에서 안전하게 기다려요.'],
 ['일주일은 며칠일까요?',['7일','5일','6일','8일'],0,'월요일부터 일요일까지 세어 봐요.','일주일은 7일이에요.'],
 ['우리나라 국기 이름은?',['별기','무지개기','태양기','태극기'],3,'가운데 빨간색과 파란색 태극이 있어요.','우리나라 국기는 태극기예요.'],
 ['밥을 먹기 전 무엇을 할까요?',['신발을 신어요','손을 씻어요','불을 꺼요','창문을 닫아요'],1,'손을 깨끗하게 하면 좋아요.','손을 씻고 밥을 먹어요.'],
 ['책을 빌릴 수 있는 곳은?',['도서관','세탁소','역무실','수영장'],0,'책이 많이 모여 있는 곳이에요.','도서관에서 책을 빌릴 수 있어요.'],
 ['신발은 몸의 어디에 신나요?',['머리','손','발','허리'],2,'걸을 때 사용하는 곳이에요.','신발은 발에 신어요.'],
 ['겨울에 따뜻하게 입는 것은?',['수영복','슬리퍼','반팔','두꺼운 외투'],3,'찬 바람을 막아 주는 옷이에요.','두꺼운 외투를 입어요.']
 ],
 '넌센스':[
 ['세상에서 가장 뜨거운 과일은?',['수박','사과','천도복숭아','바나나'],2,'아주 높은 온도인 천 도를 떠올려요.','천 도! 천도복숭아라는 말장난이에요.'],
 ['왕이 넘어지면 뭐라고 할까요?',['킹콩','왕자','코끼리','강아지'],0,'왕은 영어로 킹! 넘어질 때 콩!','킹 + 콩 = 킹콩!'],
 ['아무리 많이 먹어도 배가 부르지 않는 것은?',['빵','나이','밥','사과'],1,'생일이 지나면 한 살씩 먹어요.','나이를 먹어도 배가 부르지 않아요!'],
 ['어떤 문에는 들어갈 수 없을까요?',['현관문','방문','기차문','신문'],3,'종이에 인쇄한 글을 읽는 것이에요.','신문은 들어가는 문이 아니에요!'],
 ['다리가 네 개 있지만 걷지 못하는 것은?',['고양이','강아지','책상','말'],2,'교실에서 공부할 때 써요.','책상은 다리가 네 개 있어도 걷지 못해요!'],
 ['차가 가장 많이 있는 나무는?',['소나무','차나무','사과나무','감나무'],1,'마시는 차를 만드는 나무예요.','차나무! 자동차와 차를 이용한 말장난이에요.'],
 ['자동차처럼 생기지 않았지만 마실 수 있는 차는?',['버스','기차','택시','녹차'],3,'찻잎을 물에 우려요.','녹차는 마실 수 있는 차예요!'],
 ['가장 말이 많은 동물은?',['말','토끼','거북이','고양이'],0,'동물 이름 자체가 말이에요.','말! 이름에 이미 말이 들어 있어요.']
 ]};
const shuffle=arr=>{const a=[...arr];for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a};
let T,scene,camera,renderer,loading=null,state='intro',last=performance.now(),elapsed=0,toastUntil=0,sound=true,audio=null;
let p={x:0,z:12,yaw:0,pitch:0},obstacles=[],stations=[],exitDoor,exitLight,keys=new Set(),assigned=[],current=-1,feedbackLocked=false,quizSolved=false,usedQuestionAttempts=0,wrongCount=0;
const input=new Map(),keymap={KeyW:'forward',KeyS:'back',KeyA:'left',KeyD:'right',ArrowUp:'forward',ArrowDown:'back',ArrowLeft:'turnLeft',ArrowRight:'turnRight'};
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
function loadThree(){
 if(window.THREE)return Promise.resolve(window.THREE);if(loading)return loading;
 loading=new Promise((resolve,reject)=>{const urls=['https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.min.js','https://unpkg.com/three@0.160.0/build/three.min.js'];function attempt(i){if(i>=urls.length){loading=null;reject(new Error('3D 그래픽을 불러오지 못했어요. 인터넷 연결을 확인하고 다시 시도해 주세요.'));return}const s=document.createElement('script');let done=false;const next=()=>{if(done)return;done=true;clearTimeout(timer);s.remove();attempt(i+1)};const timer=setTimeout(next,12000);s.onload=()=>{if(done)return;if(!window.THREE){next();return}done=true;clearTimeout(timer);resolve(window.THREE)};s.onerror=next;s.src=urls[i];document.head.appendChild(s)}attempt(0)});return loading
}
const materials=new Map(),geometries=new Map();
function mat(c){if(!materials.has(c))materials.set(c,new T.MeshLambertMaterial({color:c}));return materials.get(c)}
function geom(w,h,d){const k=[w,h,d].join(':');if(!geometries.has(k))geometries.set(k,new T.BoxGeometry(w,h,d));return geometries.get(k)}
function box(w,h,d,c,x,y,z,parent=scene){const m=new T.Mesh(geom(w,h,d),mat(c));m.position.set(x,y,z);parent.add(m);return m}
function cylinder(r1,r2,h,c,x,y,z,parent=scene,n=12){const k=['c',r1,r2,h,n].join(':');if(!geometries.has(k))geometries.set(k,new T.CylinderGeometry(r1,r2,h,n));const m=new T.Mesh(geometries.get(k),mat(c));m.position.set(x,y,z);parent.add(m);return m}
function stud(x,y,z,c,parent){return cylinder(.17,.17,.10,c,x,y,z,parent,12)}
function brick(w,h,d,c,x,y,z,parent=scene,studs=true){const m=box(w,h,d,c,x,y,z,parent);if(studs){const nx=Math.max(1,Math.floor(w/.5)),nz=Math.max(1,Math.floor(d/.5));for(let i=0;i<nx;i++)for(let j=0;j<nz;j++)stud(x+(i-(nx-1)/2)*.5,y+h/2+.05,z+(j-(nz-1)/2)*.5,c,parent)}return m}
function sign(text,bg,fg,w,h,parent=scene){const cv=document.createElement('canvas');cv.width=768;cv.height=192;const c=cv.getContext('2d');c.fillStyle=bg;c.fillRect(0,0,768,192);c.fillStyle=fg;c.textAlign='center';c.textBaseline='middle';c.font='bold 76px sans-serif';c.fillText(text,384,96,730);const tx=new T.CanvasTexture(cv);tx.colorSpace=T.SRGBColorSpace;const obj=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:tx,side:T.DoubleSide}));parent.add(obj);return obj}
function panel(text,x,y,z,w=3.2,h=.68,bg='#173f60',parent=scene){const s=sign(text,bg,'#fffdf0',w,h,parent);s.position.set(x,y,z);return s}
function addObstacle(x,z,w,d){obstacles.push({x,z,w,d})}
function free(x,z){const r=.27;return x>WORLD.minX+r&&x<WORLD.maxX-r&&z>WORLD.minZ+r&&z<WORLD.maxZ-r&&!obstacles.some(o=>Math.abs(x-o.x)<o.w/2+r&&Math.abs(z-o.z)<o.d/2+r)}
function move(dx,dz){if(free(p.x+dx,p.z))p.x+=dx;if(free(p.x,p.z+dz))p.z+=dz}
function wheel(x,z,parent){let w=cylinder(.28,.28,.14,0x233c4e,x,.52,z,parent,14);w.rotation.x=Math.PI/2;let hub=cylinder(.13,.13,.15,0x9cb1bc,x,.52,z+.01,parent,12);hub.rotation.x=Math.PI/2}
function slope(w,d,c,x,y,z,parent){const sh=new T.Shape();sh.moveTo(-w/2,0);sh.lineTo(w/2,0);sh.lineTo(w/2,.66);sh.lineTo(-w/2+.18,.12);sh.closePath();let geo=new T.ExtrudeGeometry(sh,{depth:d,bevelEnabled:false});geo.translate(0,0,-d/2);let m=new T.Mesh(geo,mat(c));m.position.set(x,y,z);parent.add(m);return m}
function train(ex){
 const root=new T.Group();root.position.set(ex.x,.25,ex.z);scene.add(root);
 // Three stylized block vehicles per miniature display. Original bodies, no logos.
 const N=3,len=2.47;
 for(let i=0;i<N;i++){
   const cx=(i-1)*2.64,lead=i===0;
   box(len,.18,1.22,0x394c60,cx,.35,0,root);
   for(let z of [-.63,.63])for(let x of [cx-.7,cx+.7])wheel(x,z,root);
   if(lead&&(ex.shape==='sancheon'||ex.shape==='cheongryong')){
     box(1.52,.98,1.12,ex.body,cx+.45,1.02,0,root);
     slope(.93,1.12,ex.body,cx-.78,.56,0,root);
     box(.43,.20,1.04,0x305574,cx-.55,1.23,0,root);
     box(2.28,.18,1.15,ex.stripe,cx+.01,.77,0,root);
     box(.85,.10,1.1,ex.accent,cx+.42,1.55,0,root);
   }else{
     brick(len,.99,1.12,lead&&ex.shape==='mugunghwa'?ex.accent:ex.body,cx,1.03,0,root,false);
     box(len+.01,.18,1.16,ex.stripe,cx,.76,0,root);
     box(len-.1,.12,1.05,ex.accent,cx,1.58,0,root);
     if(lead){box(.06,.46,.91,ex.shape==='metro'?ex.stripe:0x203e5e,cx-len/2-.015,1.2,0,root);box(.07,.26,.65,0x78b7d2,cx-len/2-.05,1.22,0,root);for(const z of [-.36,.36])box(.08,.11,.16,0xffeb8e,cx-len/2-.06,.79,z,root)}
   }
   for(let z of [-.568,.568])for(let j=-2;j<=2;j++){
     if(lead&&j<0&&(ex.shape==='sancheon'||ex.shape==='cheongryong'))continue;
     box(.29,.28,.024,0x244c69,cx+j*.4,1.23,z,root);box(.25,.045,.028,0xa6d9e8,cx+j*.4,1.34,z,root)
   }
   if(ex.shape==='metro')for(let z of [-.585,.585])for(let j of [-.7,.7])box(.04,.74,.025,0x6d9b91,cx+j,1.0,z,root);
   if(i!==2)box(.17,.12,.35,0x243b4d,cx+len/2+.09,.37,0,root);
   for(let x of [cx-.8,cx,cx+.8]){if(lead&&x<cx&&ex.shape.includes('ryong'))continue;stud(x,1.65,.32,ex.body,root);stud(x,1.65,-.32,ex.body,root)}
 }
 return root
}
function makeKey(parent){const g=new T.Group();parent.add(g);let ring=new T.Mesh(new T.TorusGeometry(.22,.08,8,16),mat(0xf5c34d));g.add(ring);box(.13,.60,.13,0xf5c34d,0,-.47,0,g);box(.27,.11,.13,0xffdf7f,.12,-.65,0,g);box(.20,.11,.13,0xffdf7f,.08,-.47,0,g);return g}
function buildScene(){
 T=window.THREE;scene=new T.Scene();scene.background=new T.Color(0xd9edf6);scene.fog=new T.Fog(0xd9edf6,23,64);camera=new T.PerspectiveCamera(73,1,.06,80);camera.rotation.order='YXZ';
 renderer=new T.WebGLRenderer({antialias:true,powerPreference:'high-performance'});renderer.setPixelRatio(Math.min(1.45,window.devicePixelRatio||1));renderer.outputColorSpace=T.SRGBColorSpace;renderer.domElement.tabIndex=0;$('view').appendChild(renderer.domElement);
 scene.add(new T.HemisphereLight(0xf7fcff,0x9aac9a,2.0));const sun=new T.DirectionalLight(0xffefd0,2.1);sun.position.set(-8,18,10);scene.add(sun);
 // Welcome hall and colored rail exhibit bays. Bright, completely enclosed collision space.
 box(32,.25,30,0xc8dbe1,0,-.17,0);for(let i=-8;i<8;i++)for(let j=-7;j<8;j++)box(1.96,.045,1.96,(i+j)%2===0?0xdce9e7:0xc8dbdc,i*2+1,-.025,j*2,scene);
 box(32,.04,6,0x9cc6d9,0,.01,11);box(4.8,.04,29.8,0xe7ddc2,0,.019,0);
 for(let side of [-1,1])for(let j=-14;j<=14;j+=2.8){
   box(.32,4.4,2.78,0xf5f0dd,side*15.85,2.2,j);
   box(.38,.65,2.77,0x69a9cd,side*15.83,.325,j);
   if(Math.round(j/2.8)%2===0){box(.44,1.65,2.2,0x79bcd8,side*15.8,2.55,j);box(.48,.08,2.3,0xf6fcfc,side*15.78,2.55,j)}
 }
 box(32,4.4,.34,0xf5efdf,0,2.2,15);box(32,4.4,.34,0xf5efdf,0,2.2,-15);
 box(32,.55,.4,0x568cb4,0,.275,15);box(32,.55,.4,0x568cb4,0,.275,-15);
 // Colorful interlocking-brick pillars and roof beams.
 for(let sx of [-1,1])for(let z of [-12,-5,3,11]){for(let j=0;j<5;j++)brick(.67,.78,.75,[0x3293cc,0xf2bf41,0xe76c55,0x66b982,0x3390c8][j],sx*14.7,.39+j*.78,z,scene,false)}
 for(let z of [-11,-4,4,11]){box(31,.24,.42,0x4b7895,0,4.55,z);box(4,.10,.75,0xffffff,0,4.35,z)}
 panel('BRICK RAIL MUSEUM',0,3.2,14.79,7.8,.95,'#224e70');
 panel('출구 · 열쇠 5개',0,3.45,-14.72,4.2,.67,'#9b712b');
 exitDoor=new T.Group();exitDoor.position.set(0,0,-14.66);scene.add(exitDoor);
 box(3.7,3.06,.2,0x9f7834,0,1.52,0,exitDoor);box(3.43,2.9,.24,0xf9ce60,0,1.45,.13,exitDoor);box(.07,2.9,.07,0xa47d39,0,1.45,.29,exitDoor);
 for(let x of [-.27,.27])box(.12,.38,.12,0x53667a,x,1.42,.33,exitDoor);
 exitLight=cylinder(.19,.19,.09,0xdc5e4d,0,3.07,-14.40,scene);exitLight.rotation.x=Math.PI/2;
 for(let i=0;i<EXHIBITS.length;i++){
   const e=EXHIBITS[i];
   brick(10.25,.28,3.6,0x6a94aa,e.x,.14,e.z,scene,false);box(10.1,.06,3.42,0xb9c9c9,e.x,.31,e.z);
   for(let j=0;j<17;j++)box(.14,.07,1.72,0x8e7b65,e.x-4.6+j*.56,.39,e.z);
   for(let dz of [-.62,.62])box(9.7,.08,.07,0x586879,e.x,.45,e.z+dz);
   train(e);addObstacle(e.x,e.z,10.25,3.6);
   // Large labeled exhibit sign at the rear of each model.
   const signGroup=new T.Group();signGroup.position.set(e.x+e.side*1.5,0,e.z-1.48);scene.add(signGroup);
   box(.12,2.9,.12,0x6d8a9a,-1.5,1.45,0,signGroup);box(.12,2.9,.12,0x6d8a9a,1.5,1.45,0,signGroup);
   box(3.6,.70,.12,e.stripe,0,3.13,0,signGroup);
   const label=sign(e.name,'#244b65','#ffffff',3.45,.61,signGroup);label.position.set(0,3.13,.067);
   // Quiz podium along the center avenue: reachable from either side.
   const sx=e.side*2.85,sz=e.z+.1,pod=new T.Group();pod.position.set(sx,0,sz);scene.add(pod);
   brick(.86,.21,.8,0x527b94,0,.105,0,pod,false);brick(.52,.95,.50,0xf4c34a,0,.68,0,pod,false);
   box(.88,.55,.23,0x244c69,0,1.36,0,pod);const lab=sign(e.category,'#fdf6cf','#214b66',.78,.42,pod);lab.position.set(0,1.36,.12);
   // Face central aisle, depending on display side.
   pod.rotation.y=e.side===-1?Math.PI/2:-Math.PI/2;addObstacle(sx,sz,.86,.86);
   const key=makeKey(pod);key.position.set(0,2.24,0);
   const plate=box(.8,.08,.6,0xf2c54f,0,1.68,0,pod);
   stations.push({x:sx,z:sz,name:e.name,category:e.category,pod,key,plate});
 }
 // Welcome area: little block-built rail signal and benches outside movement avenue.
 const signal=new T.Group();signal.position.set(8,0,7);scene.add(signal);brick(1.3,.25,1,0x315e78,0,.125,0,signal,false);box(.24,2.3,.24,0x577f92,0,1.25,0,signal);box(.72,1.2,.38,0x294a60,0,2.45,0,signal);
 for(let i=0;i<3;i++){const lamp=cylinder(.19,.19,.1,[0xe85e49,0xf8cb4c,0x65c97a][i],0,2.77-i*.36,.24,signal);lamp.rotation.x=Math.PI/2}
 addObstacle(8,7,1.3,1.0);panel('환영합니다!',8,3.3,6.8,3,.64,'#4f9275');
 for(let x of [7,11]){brick(2.3,.18,.70,0xe8aa4b,x,.55,10.0,scene,false);box(.17,.5,.6,0x547b94,x-.9,.25,10);box(.17,.5,.6,0x547b94,x+.9,.25,10);addObstacle(x,10,2.3,.7)}
 batchStatic();resize();window.addEventListener('resize',resize);if(window.ResizeObserver)new ResizeObserver(resize).observe($('stage'));setupLook(renderer.domElement);
}
function batchStatic(){
 if(!T.InstancedMesh)return;
 const keep=new Set([exitLight]);exitDoor.traverse(n=>keep.add(n));
 for(const st of stations){st.key.traverse(n=>keep.add(n));keep.add(st.plate)}
 scene.updateMatrixWorld(true);const groups=new Map();
 scene.traverse(n=>{if(!n.isMesh||keep.has(n)||Array.isArray(n.material)||n.material.map)return;const id=n.geometry.uuid+':'+n.material.uuid;if(!groups.has(id))groups.set(id,[]);groups.get(id).push(n)});
 for(const items of groups.values()){if(items.length<4)continue;
   const batch=new T.InstancedMesh(items[0].geometry,items[0].material,items.length);
   items.forEach((m,i)=>{batch.setMatrixAt(i,m.matrixWorld);m.parent.remove(m)});
   batch.instanceMatrix.needsUpdate=true;batch.computeBoundingSphere();scene.add(batch);
 }
}
function resize(){if(!renderer)return;const r=$('stage').getBoundingClientRect();renderer.setSize(Math.max(1,r.width),Math.max(1,r.height));camera.aspect=Math.max(1,r.width)/Math.max(1,r.height);camera.updateProjectionMatrix()}
function unlockSound(){if(!sound)return;try{if(!audio)audio=new (window.AudioContext||window.webkitAudioContext)();if(audio.state==='suspended')audio.resume().catch(()=>{})}catch(e){}}
function beep(f,end=f,d=.13){if(!sound||!audio)return;try{const t=audio.currentTime,o=audio.createOscillator(),gain=audio.createGain();o.type='sine';o.frequency.setValueAtTime(f,t);o.frequency.exponentialRampToValueAtTime(end,t+d);gain.gain.setValueAtTime(.05,t);gain.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(gain).connect(audio.destination);o.start(t);o.stop(t+d+.02)}catch(e){}}
function clearInput(){input.clear();document.querySelectorAll('[data-hold]').forEach(b=>b.classList.remove('active'))}
function has(k){return [...input.values()].includes(k)}
function overlays(which){for(let id of ['intro','quiz','paused','won'])$(id).hidden=id!==which;$('hud').hidden=which==='intro';$('pauseBtn').disabled=state==='intro'||state==='won'||state==='quiz';$('resetBtn').disabled=state==='intro';$('interactBtn').disabled=state!=='play';if(state!=='play')clearInput()}
function toast(s){$('toast').textContent=s;$('toast').hidden=false;toastUntil=performance.now()+3500;$('announce').textContent=s}
function timeText(){const sec=Math.floor(elapsed);return String(Math.floor(sec/60)).padStart(2,'0')+':'+String(sec%60).padStart(2,'0')}
function updateHUD(){
 $('count').textContent=keys.size+'/5';$('time').textContent=timeText();
 $('keyIcons').innerHTML=EXHIBITS.map((e,i)=>'<span class="keyIcon'+(keys.has(i)?' got':'')+'" title="'+e.name+'">🔑</span>').join('');
 $('keyIcons').setAttribute('aria-label','열쇠 '+keys.size+'개 수집');
 if(exitLight)exitLight.material=mat(keys.size===5?0x45bf75:0xdc5e4d)
}
function assignQuestions(){
 const pools={};for(const c of Object.keys(BANK))pools[c]=shuffle(BANK[c]);
 assigned=EXHIBITS.map(e=>{const q=pools[e.category].pop();return {text:q[0],options:shuffle(q[1].map((text,i)=>({text,right:i===q[2]}))),hint:q[3],explain:q[4]}})
}
function reset(){
 p={x:0,z:12,yaw:0,pitch:0};elapsed=0;keys=new Set();wrongCount=0;current=-1;feedbackLocked=false;quizSolved=false;usedQuestionAttempts=0;assignQuestions();
 for(const st of stations){st.key.visible=true;st.plate.material=mat(0xf2c54f)}
 if(exitDoor)exitDoor.position.x=0;state='play';overlays(null);$('toast').hidden=true;updateHUD();if(renderer)renderer.domElement.focus({preventScroll:true});toast('반가워요! 지도에서 가까운 전시관으로 가 보세요.')
}
async function start(){
 if($('startBtn').disabled)return;$('startBtn').disabled=true;$('loadMsg').textContent='3D 박물관을 준비하고 있어요…';unlockSound();
 try{await loadThree();if(!renderer)buildScene();reset();$('loadMsg').textContent=''}catch(e){$('loadMsg').textContent='시작할 수 없어요: '+e.message+' (WebGL 지원 브라우저를 사용해 주세요.)';if(renderer){try{renderer.dispose();renderer.domElement.remove()}catch(_){}renderer=null;stations=[];obstacles=[];materials.clear();geometries.clear()}}
 finally{$('startBtn').disabled=false}
}
function nearest(){let best={kind:null,d:Infinity};for(let i=0;i<stations.length;i++){const s=stations[i],d=Math.hypot(p.x-s.x,p.z-s.z);if(d<best.d)best={kind:'station',i,d}}let d=Math.hypot(p.x,p.z+13.45);if(d<best.d)best={kind:'exit',d};return best}
function interact(){if(state!=='play')return;unlockSound();const n=nearest();if(n.d>2.15){toast('퀴즈 단말기나 황금 출입문에 가까이 가 보세요!');return}
 if(n.kind==='exit'){if(keys.size===5){win();return}toast('열쇠를 '+(5-keys.size)+'개 더 모아야 해요!');return}
 if(keys.has(n.i)){toast(stations[n.i].name+'의 열쇠는 이미 모았어요.');return}
 openQuiz(n.i)
}
function openQuiz(i){current=i;state='quiz';quizSolved=false;usedQuestionAttempts=0;feedbackLocked=false;overlays('quiz');const q=assigned[i];
 $('quizCategory').textContent=EXHIBITS[i].name+' · '+EXHIBITS[i].category;
 $('question').textContent=q.text;$('feedback').textContent='정답을 하나 골라 봐요.';$('continueBtn').hidden=true;$('closeQuiz').hidden=false;
 const box=$('answers');box.innerHTML='';q.options.forEach((o,j)=>{const b=document.createElement('button');b.className='answer';b.textContent=o.text;b.addEventListener('click',()=>answer(j,b));box.appendChild(b)});$('question').setAttribute('tabindex','-1');$('question').focus()
}
function answer(j,b){if(state!=='quiz'||quizSolved||feedbackLocked||b.disabled)return;const q=assigned[current],option=q.options[j];usedQuestionAttempts++;
 if(option.right){quizSolved=true;b.classList.add('good');Array.from($('answers').children).forEach(x=>x.disabled=true);$('feedback').textContent='정답! '+q.explain;$('continueBtn').hidden=false;$('closeQuiz').hidden=true;beep(540,880,.22);$('continueBtn').focus()}
 else{wrongCount++;b.classList.add('wrong');b.disabled=true;$('feedback').textContent='괜찮아요! 힌트: '+q.hint+' 다시 골라 보세요.';beep(250,200,.12)}
}
function claim(){if(state!=='quiz'||!quizSolved||current<0||keys.has(current))return;keys.add(current);stations[current].key.visible=false;stations[current].plate.material=mat(0x68bf7e);const name=stations[current].name;current=-1;state='play';overlays(null);updateHUD();beep(670,1050,.24);toast(keys.size===5?'모든 열쇠를 찾았어요! 북쪽 황금 출입문으로 가요!':name+' 열쇠 획득! '+keys.size+'/5');renderer?.domElement.focus({preventScroll:true})}
function closeQuiz(){if(state!=='quiz'||quizSolved)return;current=-1;state='play';overlays(null);renderer?.domElement.focus({preventScroll:true})}
function win(){if(state!=='play'||keys.size!==5)return;state='won';exitDoor.position.x=4.2;overlays('won');$('winText').textContent='다섯 열쇠를 모으고 출입문을 열었어요! 탐험 시간 '+timeText()+'. 훌륭한 철도 탐험가예요.';beep(440,880,.4);$('againBtn').focus()}
function pause(){if(state==='play'){state='paused';overlays('paused')}else if(state==='paused'){state='play';overlays(null);renderer?.domElement.focus({preventScroll:true})}}
function restart(){if(state==='intro')return;reset()}
function setupLook(cv){
 let drag=null;cv.addEventListener('pointerdown',e=>{if(state!=='play'||(e.pointerType==='mouse'&&e.button!==0))return;cv.focus({preventScroll:true});drag={id:e.pointerId,x:e.clientX,y:e.clientY};try{cv.setPointerCapture(e.pointerId)}catch(_){}});
 cv.addEventListener('pointermove',e=>{if(!drag||drag.id!==e.pointerId||state!=='play')return;p.yaw+=(e.clientX-drag.x)*.006;p.pitch=clamp(p.pitch-(e.clientY-drag.y)*.004,-.65,.55);drag.x=e.clientX;drag.y=e.clientY});
 for(const event of ['pointerup','pointercancel','lostpointercapture'])cv.addEventListener(event,()=>drag=null);
}
function drawMap(){
 const cv=$('minimap'),c=cv.getContext('2d'),sx=x=>100+x*5.9,sz=z=>88+z*5.4;c.clearRect(0,0,200,176);c.fillStyle='#f8f3e5';c.fillRect(4,5,192,166);c.strokeStyle='#9bb0b5';c.strokeRect(4,5,192,166);c.fillStyle='#dfebef';c.fillRect(86,6,28,164);
 c.fillStyle=keys.size===5?'#45aa6c':'#efb941';c.fillRect(84,3,32,10);c.font='bold 10px sans-serif';c.textAlign='center';c.fillStyle='#223f58';c.fillText('출구',100,25);
 for(let i=0;i<EXHIBITS.length;i++){const ex=EXHIBITS[i],x=sx(ex.x),z=sz(ex.z);c.fillStyle=keys.has(i)?'#83ca91':'#8bb8d1';c.fillRect(x-29,z-10,58,20);c.fillStyle='#203f58';c.font='bold 10px sans-serif';c.fillText(ex.short,x,z+3);c.fillStyle=keys.has(i)?'#469264':'#eab740';c.beginPath();c.arc(sx(stations[i]?.x||ex.side*2.85),z,3.8,0,Math.PI*2);c.fill()}
 c.save();c.translate(sx(p.x),sz(p.z));c.rotate(p.yaw);c.beginPath();c.moveTo(0,-7);c.lineTo(5,5);c.lineTo(-5,5);c.closePath();c.fillStyle='#e45849';c.fill();c.restore();
}
function update(dt){
 elapsed+=dt;p.yaw+=(Number(has('turnRight'))-Number(has('turnLeft')))*dt*1.9;
 const f=Number(has('forward'))-Number(has('back')),s=Number(has('right'))-Number(has('left')),v=Math.hypot(f,s)||1;
 move((Math.sin(p.yaw)*f+Math.cos(p.yaw)*s)*dt*4.1/v,(-Math.cos(p.yaw)*f+Math.sin(p.yaw)*s)*dt*4.1/v);const n=nearest();
 const near=n.d<=2.15;
 $('interactBtn').classList.toggle('ready',near);$('interactBtn').textContent=near?(n.kind==='exit'?'출입문 · E':keys.has(n.i)?'완료 · E':'퀴즈 · E'):'조사 · E';
 $('hint').textContent=near?(n.kind==='exit'?(keys.size===5?'황금 출입문을 열어요!':'열쇠 '+(5-keys.size)+'개가 더 필요해요.'):stations[n.i].name+' · '+(keys.has(n.i)?'열쇠 수집 완료!':stations[n.i].category+' 퀴즈를 풀어요!')):keys.size===5?'모두 모았어요! 지도 위쪽 황금 출입문으로 가요.':'지도에서 전시관을 찾고, 노란 단말기에 가까이 가요.';
 $('time').textContent=timeText();drawMap();
}
function render(now){const dt=Math.min(.05,Math.max(0,(now-last)/1000));last=now;if(state==='play')update(dt);if(now>toastUntil)$('toast').hidden=true;
 if(renderer){try{for(let i=0;i<stations.length;i++){const k=stations[i].key;if(k.visible){k.rotation.y=now*.0018;k.position.y=2.24+Math.sin(now*.003+i)*.08}}camera.position.set(p.x,1.65,p.z);camera.rotation.set(p.pitch,-p.yaw,0);renderer.render(scene,camera)}catch(e){console.error(e);state='intro';overlays('intro');$('loadMsg').textContent='3D 화면에 오류가 발생했습니다. 페이지를 새로고침해 주세요.';return}}
 requestAnimationFrame(render)
}
window.addEventListener('keydown',e=>{if(keymap[e.code]&&state==='play'){e.preventDefault();input.set('k'+e.code,keymap[e.code])}if(e.repeat)return;if(e.code==='KeyE'&&state==='play'){e.preventDefault();interact()}if((e.code==='KeyP'||e.code==='Escape')&&(state==='play'||state==='paused')){e.preventDefault();pause()}if(e.code==='KeyF'){e.preventDefault();fullScreen()}});
window.addEventListener('keyup',e=>input.delete('k'+e.code));
window.addEventListener('blur',clearInput);document.addEventListener('visibilitychange',()=>{if(document.hidden&&state==='play')pause()});
document.querySelectorAll('[data-hold]').forEach(b=>{b.addEventListener('pointerdown',e=>{if(e.pointerType==='mouse'&&e.button!==0)return;if(state!=='play')return;e.preventDefault();try{b.setPointerCapture(e.pointerId)}catch(_){}input.set('p'+e.pointerId,b.dataset.hold);b.classList.add('active')});for(const event of ['pointerup','pointercancel','lostpointercapture'])b.addEventListener(event,e=>{input.delete('p'+e.pointerId);b.classList.remove('active')})});
async function fullScreen(){try{if(document.fullscreenElement)await document.exitFullscreen();else{const shell=document.querySelector('.shell');if(shell.requestFullscreen)await shell.requestFullscreen();else toast('브라우저에서 전체화면을 켜 주세요.')}}catch(e){toast('전체화면이 제한되어 있어요. 독립 실행 HTML에서 다시 시도해 주세요.')}resize()}
$('startBtn').onclick=start;$('guideBtn').onclick=()=>$('guideText').hidden=!$('guideText').hidden;$('continueBtn').onclick=claim;$('closeQuiz').onclick=closeQuiz;$('pauseBtn').onclick=pause;$('resumeBtn').onclick=pause;$('againBtn').onclick=restart;$('resetBtn').onclick=restart;$('interactBtn').onclick=interact;$('fullBtn').onclick=fullScreen;$('soundBtn').onclick=()=>{sound=!sound;$('soundBtn').textContent=sound?'♪ 소리':'♪ 음소거';$('soundBtn').setAttribute('aria-pressed',String(sound));if(sound)unlockSound()};
requestAnimationFrame(render);
</script></body></html>'''

components.html(GAME_HTML, height=870, scrolling=True)
st.download_button("독립 실행 HTML 받기 (전체화면 플레이)", GAME_HTML, file_name="brick_rail_museum.html", mime="text/html", on_click="ignore")
with st.expander("배포 및 조작 안내"):
    st.markdown("**배포:** 이 파일과 requirements.txt (내용: streamlit)를 GitHub에 올리고 Streamlit Community Cloud에서 실행 파일을 지정하세요.\n\n**PC:** W/A/S/D 이동 · 마우스 드래그 또는 ←/→ 회전 · E 조사 · P 일시 정지. **모바일:** 하단 버튼 및 화면 드래그.\n\n3D 그래픽을 위한 Three.js는 공개 CDN에서 불러오므로 인터넷 연결이 필요합니다.")
