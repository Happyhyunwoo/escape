"""JUAN BRICK MUSEUM V4 — original child-friendly 3D quiz escape game.
Run: streamlit run brick_rail_museum_v3.py
Requires Streamlit and an internet connection for the Three.js CDN.
All models, UI and sound effects are generated in the browser.
"""
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="JUAN BRICK MUSEUM | 퀴즈 탐험", page_icon="🚆", layout="wide", initial_sidebar_state="collapsed")
st.markdown("""<style>.stApp{background:#e8f1f6}[data-testid="stHeader"]{background:transparent}.block-container{max-width:1200px;padding-top:.8rem;padding-bottom:1rem}</style>""", unsafe_allow_html=True)

GAME_HTML = r'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><title>JUAN BRICK MUSEUM</title>
<style>
*{box-sizing:border-box}html,body{margin:0;font-family:system-ui,-apple-system,"Apple SD Gothic Neo",sans-serif;background:#e8f1f6;color:#183449}button{font:inherit;cursor:pointer;touch-action:manipulation}button:focus-visible{outline:3px solid #ef9d13;outline-offset:2px}button:disabled{opacity:.45;cursor:default}
.shell{max-width:1160px;margin:auto;padding:8px}.top{display:flex;justify-content:space-between;align-items:center;gap:8px;margin:0 0 9px}.brand{font:950 clamp(21px,4vw,30px)/1.1 system-ui;color:#193f5d;letter-spacing:-1.5px}.brand small{display:block;font-size:10px;font-weight:800;color:#496d88;letter-spacing:2px;margin-top:5px}.topButtons{display:flex;gap:5px}.btn{background:#fff;color:#24465f;border:1px solid #a5bdce;border-bottom:3px solid #87a6be;border-radius:8px;padding:8px 10px;font-size:12px;font-weight:800;white-space:nowrap}
#stage{height:clamp(440px,65vw,650px);position:relative;background:#c1e5f7;border:3px solid #284c66;border-radius:13px;overflow:hidden;touch-action:none;isolation:isolate}#view{position:absolute;inset:0;touch-action:none}#view canvas{display:block;width:100%;height:100%;outline:none}#hud{position:absolute;inset:0;pointer-events:none}.stats{display:flex;gap:6px;align-items:center;margin:10px}.badge{background:#fffef4f2;color:#203f56;border:1px solid #c1d7df;box-shadow:0 2px 0 #8ab0c0;border-radius:7px;padding:8px 12px;font-size:12px;font-weight:800}.badge strong{font-size:16px;color:#b37520}.keys{display:flex;gap:3px;align-items:center}.keyIcon{filter:grayscale(1);opacity:.4;font-size:18px}.keyIcon.got{filter:none;opacity:1}.spacer{flex:1}#minimap{position:absolute;right:10px;top:59px;width:126px;height:111px;background:#fffef5;border:2px solid #557a95;border-radius:6px;box-shadow:0 2px #587789}#hint{position:absolute;top:53px;left:12px;max-width:calc(100% - 154px);padding:8px 10px;border-radius:7px;background:#fdfbf2ed;color:#254860;font-weight:800;font-size:12px;line-height:1.45}#cross{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);color:white;font-size:22px;text-shadow:0 1px 3px #142d3d}#toast{position:absolute;left:50%;bottom:20px;transform:translateX(-50%);max-width:90%;width:max-content;background:#213e58ee;color:#fff;padding:10px 15px;border-radius:9px;font-size:13px;font-weight:700;text-align:center}#toast[hidden]{display:none}
.overlay{position:absolute;inset:0;z-index:10;background:linear-gradient(120deg,#d4e9f3f7,#dbeaf2ab);display:flex;justify-content:center;align-items:center;padding:14px;overflow:auto}.overlay[hidden]{display:none}.panel{width:min(490px,100%);background:#fffdf3;border:3px solid #c9dce3;border-radius:16px;box-shadow:5px 6px #8ba7b2aa;padding:22px;text-align:center}.eyebrow{font-size:11px;font-weight:900;letter-spacing:1.4px;color:#507a96}.panel h1{font-size:clamp(24px,5vw,39px);line-height:1.13;color:#173d58;margin:9px 0}.panel p{font-size:14px;line-height:1.6;color:#496274;margin:8px 0 15px}.trainTags{display:flex;flex-wrap:wrap;justify-content:center;gap:5px;margin:10px 0 15px}.tag{font-size:11px;font-weight:800;padding:5px 8px;border-radius:4px;background:#e5eef4;color:#2a4a65}.primary{padding:12px 17px;width:100%;border:1px solid #ffdf87;border-bottom:4px solid #ba8a26;border-radius:8px;background:#ffd160;color:#1c3b50;font-weight:950;font-size:16px}.primary:active{transform:translateY(2px)}.plain{border:0;background:none;text-decoration:underline;color:#43697f;font-size:12px;padding:8px 4px}.quizPanel{width:min(520px,100%);text-align:left;padding:20px}.quizPanel h2{font-size:clamp(20px,4vw,29px);line-height:1.35;margin:8px 0 15px;word-break:keep-all}.answers{display:grid;grid-template-columns:1fr 1fr;gap:8px}.answer{display:flex;align-items:center;justify-content:center;min-height:52px;text-align:center;font-weight:850;font-size:17px;padding:10px 6px;background:#e6f1f7;border:2px solid #b5d0dc;border-bottom:4px solid #8db1c5;border-radius:9px;color:#1f435c}.answer.good{background:#cef0d4;border-color:#69ae77}.answer.wrong{background:#ffebc4;border-color:#dfa44c}.answer:disabled{opacity:1;cursor:default}.feedback{min-height:37px;font-size:13px;line-height:1.5;margin:12px 0;color:#305974;font-weight:700}.row{display:flex;gap:8px;align-items:center}.controls{display:flex;justify-content:space-between;gap:8px;align-items:center;margin-top:9px;background:#f9fcfd;border:1px solid #a9c4d5;border-radius:12px;padding:9px;touch-action:none}.dpad{display:grid;grid-template-columns:repeat(3,44px);grid-template-rows:repeat(2,37px);gap:4px}.control{border:1px solid #a8c3d4;border-bottom:3px solid #88abba;color:#1d4861;background:#e6f1f7;border-radius:7px;font-size:18px;font-weight:900;touch-action:none;user-select:none;-webkit-user-select:none}.control.active{background:#fbd05b;border-color:#d6a437}.actionRow{display:flex;align-items:center;gap:6px}.actionRow .btn{padding:12px 10px}.actionRow .interact{background:#ffcf5b;border-color:#d2a342;font-size:14px}.actionRow .ready{background:#8bdba3;border-color:#519b6a}.instructions{font-size:11px;color:#557184;margin:7px 3px;line-height:1.5}.controls small{display:block;color:#557184;font-size:10px}.error{font-size:12px;color:#a5522c;margin:6px 0;line-height:1.5}.celebration{font-size:37px;margin:0;letter-spacing:4px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0)}
.shell:fullscreen{background:#e8f1f6;max-width:none;width:100%;overflow:auto}.shell:fullscreen #stage{height:calc(100vh - 155px);min-height:280px;max-height:none}
@media(max-width:540px){.shell{padding:4px}.top{margin-bottom:6px}.brand{font-size:19px}.brand small{font-size:8px;letter-spacing:1px}.btn{font-size:10px;padding:6px}.topButtons{gap:3px}#stage{height:390px;border-width:2px}.panel{padding:13px;border-width:2px}.panel h1{font-size:25px}.panel p{font-size:12px;margin:7px 0}.tag{font-size:10px}.primary{padding:10px}.stats{margin:5px;gap:4px}.badge{padding:5px 6px;font-size:10px}.badge strong{font-size:13px}.keyIcon{font-size:14px}#minimap{width:93px;height:82px;top:44px;right:6px}#hint{top:44px;left:6px;max-width:calc(100% - 109px);font-size:11px;padding:6px}#toast{font-size:11px;bottom:8px;padding:7px}.controls{padding:5px;gap:3px}.dpad{grid-template-columns:repeat(3,36px);grid-template-rows:repeat(2,34px);gap:3px}.actionRow{gap:3px}.actionRow .btn{font-size:11px;padding:8px 6px}.actionRow .interact{font-size:12px}.quizPanel h2{font-size:20px;margin:5px 0 8px}.answer{min-height:43px;font-size:14px}.feedback{min-height:26px;font-size:12px;margin:8px 0}.quizPanel .eyebrow{font-size:10px}}
.exhibitTools{margin-top:7px;display:flex;justify-content:space-between;align-items:center;gap:5px;background:#fff;border:1px solid #b6cbd9;border-radius:9px;padding:7px 9px;font-size:12px;font-weight:750;color:#31556e}.toolButtons{display:flex;gap:5px;flex-wrap:wrap}.toolButtons .btn{padding:7px 9px}.toolButtons #exitCabinBtn{background:#ffd160;border-color:#bc933a}@media(max-width:540px){.exhibitTools{flex-wrap:wrap;font-size:10px;padding:5px}.toolButtons .btn{padding:6px;font-size:10px}}
</style></head><body>
<main class="shell"><header class="top"><div class="brand">JUAN BRICK MUSEUM<small>JUAN BRICK MUSEUM</small></div><div class="topButtons"><button id="soundBtn" class="btn" aria-pressed="true">♪ 소리</button><button id="pauseBtn" class="btn" disabled>Ⅱ 정지</button><button id="resetBtn" class="btn" disabled>↻ 처음</button></div></header>
<div id="stage"><div id="view"></div><div id="hud" hidden><div class="stats"><div class="badge">열쇠 <strong id="count">0/5</strong></div><div class="badge keys" id="keyIcons" aria-label="수집한 열쇠"></div><div class="spacer"></div><div class="badge">탐험 <span id="time">00:00</span></div></div><p id="hint">전시관의 퀴즈 단말기로 가 보세요.</p><canvas id="minimap" width="200" height="176" aria-label="박물관 지도"></canvas><div id="cross">+</div><div id="toast" hidden role="status"></div></div>
<div id="intro" class="overlay"><div class="panel"><div class="eyebrow">다섯 열쇠를 찾아라!</div><h1>기차들의 비밀<br>JUAN BRICK MUSEUM</h1><p>다섯 전시관을 둘러보고 퀴즈를 풀어요.<br>열쇠 5개를 모아 황금 출입문을 열면 성공!</p><div class="trainTags"><span class="tag">🚄 KTX-산천</span><span class="tag">🚄 KTX-청룡</span><span class="tag">🚆 ITX-새마을</span><span class="tag">🚃 무궁화호</span><span class="tag">🚇 2호선</span></div><p>상식 · 수학 · 넌센스 · 과학<br>틀려도 괜찮아요. 힌트를 보고 다시 풀 수 있어요.</p><button class="primary" id="startBtn">탐험 시작!</button><div id="loadMsg" class="error" role="status"></div><button id="guideBtn" class="plain">조작 방법 보기</button><p id="guideText" hidden>W/A/S/D로 이동, 마우스 드래그나 ←/→로 시점 회전, E로 조사해요. 휴대폰에서는 아래 버튼과 화면 드래그를 사용하세요.</p></div></div>
<div id="quiz" class="overlay" hidden><section class="panel quizPanel" role="dialog" aria-label="퀴즈"><div class="eyebrow" id="quizCategory"></div><h2 id="question"></h2><div id="answers" class="answers"></div><div id="feedback" class="feedback" aria-live="polite"></div><button id="continueBtn" class="primary" hidden>열쇠 받기!</button><button id="closeQuiz" class="plain">나중에 다시 풀기</button></section></div>
<div id="paused" class="overlay" hidden><div class="panel"><h1>잠깐 쉬어요!</h1><p>탐험 시간도 잠시 멈췄어요.</p><button id="resumeBtn" class="primary">계속 탐험</button></div></div>
<div id="won" class="overlay" hidden><div class="panel"><p class="celebration">🏅 🚆 🔑</p><h1>박물관 탈출 성공!</h1><p id="winText"></p><button id="againBtn" class="primary">새로운 퀴즈로 다시 탐험</button></div></div>
</div>
<section class="controls" aria-label="조작 버튼"><div class="dpad"><span></span><button data-hold="forward" class="control" aria-label="앞으로">▲</button><span></span><button data-hold="left" class="control" aria-label="왼쪽 이동">◀</button><button data-hold="back" class="control" aria-label="뒤로">▼</button><button data-hold="right" class="control" aria-label="오른쪽 이동">▶</button></div><div class="actionRow"><button data-hold="turnLeft" class="control btn" aria-label="왼쪽 보기">↶</button><button data-hold="turnRight" class="control btn" aria-label="오른쪽 보기">↷</button><button id="interactBtn" class="btn interact" disabled>조사 · E</button><button id="fullBtn" class="btn" aria-label="전체화면">⛶</button></div></section>
<section class="exhibitTools" aria-label="열차 체험"><span id="exhibitName">열차 가까이에서 체험할 수 있어요.</span><div class="toolButtons"><button id="cabinBtn" class="btn" disabled>퀴즈 풀기</button><button id="exitCabinBtn" class="btn" hidden>박물관 복귀</button></div></section><p class="instructions">W/A/S/D 또는 방향 버튼 · 화면 드래그 / ← → 시점 · E 조사 · P 일시 정지 · F 전체화면</p><div class="sr" aria-live="polite" id="announce"></div></main>
<script>
'use strict';
const $=id=>document.getElementById(id);
const WORLD={minX:-15.5,maxX:15.5,minZ:-14.5,maxZ:14.5};
const EXHIBITS=[
 {name:'KTX-산천',short:'산천',category:'수학',x:-8.6,z:-9.2,side:-1,body:0xf0f2f0,stripe:0x415caa,accent:0x8899ad,shape:'sancheon'},
 {name:'KTX-청룡',short:'청룡',category:'과학',x:8.6,z:-9.2,side:1,body:0x244b78,stripe:0xcfa74c,accent:0x253d54,shape:'cheongryong'},
 {name:'ITX-새마을',short:'새마을',category:'상식',x:-8.6,z:-1.2,side:-1,body:0xbfc8ce,stripe:0xc7353d,accent:0x414b56,shape:'itx'},
 {name:'무궁화호',short:'무궁화',category:'넌센스',x:8.6,z:-1.2,side:1,body:0xf1e7d1,stripe:0xcb443f,accent:0x2b5692,shape:'mugunghwa'},
 {name:'서울 지하철 2호선',short:'2호선',category:'수학',x:-8.6,z:6.8,side:-1,body:0xc2cdd2,stripe:0x209154,accent:0x456e60,shape:'metro'}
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
// In-house faceted brick-model mesh design. Exterior proportions are deliberately compressed.
const movingDoors=[],trains=[],dioramaMotion=[],doorPeople=[];
const metalMats=new Map();
function finishMat(color,metal=.30,rough=.38,glow=0){
 const k=[color,metal,rough,glow].join(':');
 if(!metalMats.has(k))metalMats.set(k,new T.MeshStandardMaterial({color,metalness:metal,roughness:rough,emissive:glow||0,emissiveIntensity:glow?.8:0,side:T.DoubleSide}));
 return metalMats.get(k);
}
function modelBox(w,h,d,c,x,y,z,parent,metal=.25,rough=.39,glow=0){
 const m=new T.Mesh(geom(w,h,d),finishMat(c,metal,rough,glow));m.position.set(x,y,z);parent.add(m);return m
}
function beam(a,b,w,c,parent){
 const d=new T.Vector3(b[0]-a[0],b[1]-a[1],b[2]-a[2]),m=box(w,d.length(),w,c,(a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2,parent);
 m.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),d.normalize());return m
}
const faceQueues=new WeakMap();
function face(vertices,c,root,metal=.28,rough=.34,glow=0){
 let batch=faceQueues.get(root);if(!batch){batch=new Map();faceQueues.set(root,batch)}
 let k=[c,metal,rough,glow].join(':'),item=batch.get(k);if(!item){item={a:[],material:finishMat(c,metal,rough,glow)};batch.set(k,item)}
 for(let i=1;i<vertices.length-1;i++)for(const p of [vertices[0],vertices[i],vertices[i+1]])item.a.push(...p);
}
function flushFaces(root){
 const batch=faceQueues.get(root);if(!batch)return;
 for(const {a,material} of batch.values()){const geometry=new T.BufferGeometry();geometry.setAttribute('position',new T.Float32BufferAttribute(a,3));geometry.computeVertexNormals();root.add(new T.Mesh(geometry,material))}
 faceQueues.delete(root);
}
const SHAPES={
 sancheon:[[-1.43,.25,.79],[-1.29,.42,.91],[-1.03,.61,1.12],[-.73,.69,1.52],[-.44,.70,1.81],[-.20,.70,1.89]],
 cheongryong:[[-1.43,.21,.77],[-1.32,.36,.87],[-1.04,.53,1.03],[-.72,.68,1.45],[-.36,.73,1.80],[-.08,.73,1.89]],
 itx:[[-1.43,.50,1.26],[-1.34,.64,1.57],[-1.17,.70,1.82],[-.84,.70,1.89]],
 mugunghwa:[[-1.43,.57,1.68],[-1.33,.68,1.83],[-1.12,.70,1.89]],
 metro:[[-1.43,.58,1.67],[-1.36,.68,1.85],[-1.18,.72,1.89]]
};
function noseRing(x,w,t){const b=.66,v=Math.min(.13,(t-b)/3);return [[x,b,-w*.82],[x,b,w*.82],[x,b+v,w],[x,t-v,w],[x,t,w*.70],[x,t,-w*.70],[x,t-v,-w],[x,b+v,-w]]}
function nose(ex,root,rear=false){
 const profile=SHAPES[ex.shape],rings=profile.map(p=>noseRing(...p));
 const fast=ex.shape==='sancheon'||ex.shape==='cheongryong';
 for(let i=0;i<rings.length-1;i++){
   for(let j=0;j<8;j++){
     const n=(j+1)%8,glass=fast&&(ex.shape==='sancheon'?i===3:i===3||i===4)&&[3,4,5].includes(j);
     const mask=!fast&&i===0&&[3,4,5].includes(j);
     const c=glass||mask?0x172d40:ex.shape==='mugunghwa'&&j!==4?ex.accent:ex.shape==='itx'&&i<2?ex.stripe:ex.body;
     face([rings[i][j],rings[i][n],rings[i+1][n],rings[i+1][j]],c,root,glass||mask?.12:.30,glass||mask?.19:.37);
     if([2,6].includes(j)){
       const zsign=j===2?1:-1, a=rings[i],b=rings[i+1],x1=profile[i][0],x2=profile[i+1][0],z1=zsign*profile[i][1],z2=zsign*profile[i+1][1];
       const lo=ex.shape==='cheongryong'?.85:.78,hi=ex.shape==='cheongryong'?.90:Math.min(.98,profile[i][2]-.03);
       const top1=Math.max(lo+.025,Math.min(hi,profile[i][2]-.02)),top2=Math.max(lo+.025,Math.min(hi,profile[i+1][2]-.02));
       if(profile[i][2]>lo+.04)face([[x1,lo,z1+zsign*.004],[x2,lo,z2+zsign*.004],[x2,top2,z2+zsign*.004],[x1,top1,z1+zsign*.004]],ex.stripe,root);
     }
   }
 }
 face(rings[0],fast?ex.body:ex.shape==='mugunghwa'?ex.accent:0x243946,root);flushFaces(root);
 const last=profile[profile.length-1][0],width=1.43-last;
 modelBox(width,1.11,ex.shape==='metro'?1.44:1.40,ex.body,last+width/2,1.245,0,root);
 modelBox(width,.12,1.42,ex.stripe,last+width/2,.80,0,root);
 if(fast){
   for(let z of [-.17,.17])modelBox(.085,.075,.09,rear?0xe65043:0xffffff,-1.36,.83,z,root,.05,.3,rear?0xa82b2b:0xf8e8bc);
   modelBox(.045,.047,.23,0xc8d5dc,-1.452,.735,0,root);
 }else{
   for(let z of [-.34,.34]){
     modelBox(.045,.28,.30,0x1d3848,-1.455,1.39,z,root,.1,.2);
     modelBox(.048,.075,.10,rear?0xe65043:0xffefaa,-1.462,.93,z,root,.05,.27,rear?0xa82b2b:0xffe6a0)
   }
   modelBox(.05,.08,.09,0xc94547,-1.461,.77,.37,root,.05,.3,0xad2525);
   modelBox(.045,.11,1.03,ex.shape==='mugunghwa'?0xce4135:ex.stripe,-1.457,1.04,0,root);
   const led=sign(ex.shape==='metro'?'2  순환':ex.shape==='itx'?'ITX 새마을':'무궁화호','#10202b','#ffdf68',.69,.135,root);led.rotation.y=-Math.PI/2;led.position.set(-1.466,1.60,0)
 }
 // Narrow windshield frame and roof panel seams reinforce the MOC style.
 modelBox(.19,.025,.70,ex.accent,last+.16,1.90,0,root)
}
function trainWheel(x,z,parent){
 const outward=z>0?1:-1;
 const w=cylinder(.255,.255,.16,0x263642,x,.43,z,parent,14);w.rotation.x=Math.PI/2;
 const rim=cylinder(.18,.18,.174,0x798a95,x,.43,z+outward*.018,parent,12);rim.rotation.x=Math.PI/2;
 const hub=cylinder(.075,.075,.184,0x303d44,x,.43,z+outward*.026,parent,10);hub.rotation.x=Math.PI/2;
}
function bogies(root){
 for(let bx of [-.88,.88]){
   modelBox(.77,.17,1.06,0x3d4c5a,bx,.55,0,root);
   for(let dx of [-.23,.23])for(let z of [-.62,.62])trainWheel(bx+dx,z,root);
   for(let z of [-.68,.68]){
     modelBox(.71,.12,.055,0x536270,bx,.50,z,root);
     for(let dx of [-.24,.24]){modelBox(.10,.14,.072,0x344d5b,bx+dx,.56,z,root);modelBox(.13,.035,.08,0x9eabad,bx+dx,.61,z,root)}
   }
 }
 modelBox(.53,.15,.82,0x45596b,0,.53,0,root);modelBox(.37,.11,.72,0x70828b,.53,.55,0,root)
}
function pantograph(root,x=0,z=0){
 modelBox(.55,.07,.47,0x5a7179,x,1.96,z,root);
 for(let s of [-1,1]){
   const a=[x-.18,2.00,z+s*.13],b=[x+.18,2.21,z+s*.13],c=[x-.12,2.45,z+s*.13];
   beam(a,b,.038,0x5e6e76,root);beam(b,c,.038,0x9aa8ab,root);
   modelBox(.075,.07,.085,0xb25435,x-.18,1.99,z+s*.13,root)
 }
 modelBox(.13,.045,.82,0x283d49,x-.12,2.47,z,root)
}
function carDoors(root,ex,carIndex,locations){
 for(let side of [-1,1])for(let center of locations){
   const z=.713*side,group=new T.Group();group.position.set(center,0,z);root.add(group);
   modelBox(.44,.92,.04,0x30485c,0,1.17,-.021*side,group,.1,.48);
   modelBox(.36,.12,.07,0xa4adb4,0,.73,.01*side,group);

   for(let dir of [-1,1]){
     const leaf=new T.Group();leaf.position.set(dir*.105,0,0);group.add(leaf);
     modelBox(.204,.91,.038,ex.body,0,1.17,.035*side,leaf);
     modelBox(.155,.27,.045,0x294b69,0,1.42,.046*side,leaf,.06,.20);
     modelBox(.205,.10,.040,ex.stripe,0,.87,.048*side,leaf);
     modelBox(.027,.17,.046,0xe6c661,-dir*.065,1.13,.052*side,leaf);
     movingDoors.push({ex:EXHIBITS.indexOf(ex),node:leaf,base:dir*.105,dir,travel:0,target:0})
   }
 }
}
function sideShell(root,ex,carIndex){
 const doors=ex.shape==='metro'?[-.81,.81]:[.90];
 modelBox(2.86,.12,1.40,ex.body,0,.70,0,root);
 modelBox(2.84,.12,1.37,ex.body,0,1.84,0,root);
 modelBox(2.69,.06,1.21,ex.accent,0,1.93,0,root);
 modelBox(.08,1.08,1.37,ex.body,-1.39,1.25,0,root);
 modelBox(.08,1.08,1.37,ex.body,1.39,1.25,0,root);
 for(let side of [-1,1]){
   let edges=[-1.38];for(const center of doors){edges.push(center-.23,center+.23)}edges.push(1.38);
   for(let j=0;j<edges.length-1;j+=2){
     const a=edges[j],b=edges[j+1],w=b-a,cx=(a+b)/2;if(w<=.02)continue;
     modelBox(w,.44,.075,ex.body,cx,.96,side*.666,root);
     modelBox(w,.14,.083,ex.stripe,cx,.86,side*.696,root);
     modelBox(w,.13,.075,ex.body,cx,1.70,side*.666,root);
     let n=Math.max(1,Math.floor(w/.31)),gap=w/n;
     for(let j=0;j<n;j++){
       const xx=a+gap*(j+.5);
       modelBox(gap*.86,.39,.065,0x203e55,xx,1.40,.675*side,root,.09,.18);
       modelBox(gap*.67,.27,.072,ex.shape==='cheongryong'?0x3c5874:0x42657c,xx,1.40,.681*side,root,.1,.2);
       modelBox(gap*.72,.03,.078,0x91b8ca,xx,1.55,.687*side,root,.05,.32);
       modelBox(.024,.51,.077,ex.body,a+gap*j,1.44,.69*side,root)
     }
   }
   modelBox(2.76,.06,.04,ex.accent,0,.75,.707*side,root);
 }
 carDoors(root,ex,carIndex,doors)
}
function locoBody(root,ex){
 nose(ex,root);
 for(let side of [-1,1]){
   modelBox(1.49,.94,.08,0xeee6d5,.62,1.23,side*.66,root);
   modelBox(1.5,.18,.09,0xd84942,.62,.90,side*.706,root);
   modelBox(1.46,.35,.08,0x2e5e9b,.62,1.48,side*.71,root);
   for(let i=0;i<7;i++)modelBox(.06,.24,.04,0x263b4b,.20+i*.15,1.47,side*.758,root);
 }
 pantograph(root,.53)
}
function train(ex){
 const root=new T.Group();root.position.set(ex.x,.26,ex.z);scene.add(root);trains.push(root);
 const centers=[-3.02,0,3.02];
 modelBox(8.8,.015,1.0,0x596b75,0,.285,0,root,.02,.88);
 for(let i=0;i<3;i++){
   const car=new T.Group();car.position.x=centers[i];root.add(car);
   const head=i===0,tail=i===2&&ex.shape!=='mugunghwa';
   if(tail)car.rotation.y=Math.PI;
   bogies(car);
   if(head&&ex.shape==='mugunghwa')locoBody(car,ex);
   else{
     if(head||tail){nose(ex,car,tail);
       // Add the passenger half of the cab beyond the streamlined nose.
       if(ex.shape!=='sancheon'){for(let side of [-1,1]){modelBox(.43,.32,.04,0x284a65,.65,1.39,side*.713,car,.12,.2);modelBox(.92,.12,.04,ex.stripe,.77,.86,side*.716,car)}}
       // Animated platform doors are on the hollow passenger coaches.
     }else sideShell(car,ex,i);
     if(ex.shape==='sancheon'&&(head||tail)||ex.shape!=='sancheon'&&i===1){pantograph(car,head?.66:0)}
   }
   // Roof tiles / cooling grilles and exposed studs only over the full-height roof.
   for(let x of head||tail?[.36,.84]:[-.95,0,.95])for(let z of [-.46,.46])stud(x,1.98,z,ex.body,car);
   if(i===1||ex.shape==='metro'){modelBox(.53,.07,.56,0x9aaeb8,-.48,1.99,0,car);for(let j=0;j<4;j++)modelBox(.045,.035,.45,0x425e70,-.65+j*.105,2.035,0,car)}
   if(i<2){
     const cx=centers[i]+1.51;
     for(let j=0;j<3;j++)modelBox(.038,.64,.98,0x344653,cx-.05+j*.05,1.20,0,root);
     modelBox(.20,.12,.22,0x25394b,cx,.50,0,root)
   }
 }
 // Vehicle model identification, readable directly from the aisle.
 const label=sign(ex.short, '#24435b','#ffffff',.79,.18,root);label.position.set(.03,1.73,.716*(ex.side===-1?1:-1));if(ex.side===1)label.rotation.y=Math.PI;
 return root
}
function detailedTrack(ex){
 // Rail heads, ties, clips, crushed-stone effect and model catenary.
 for(let j=0;j<23;j++){
   const x=ex.x-4.84+j*.44;modelBox(.16,.075,1.83,0x917961,x,.37,ex.z,scene,.05,.85);
   for(let dz of [-.62,.62])modelBox(.105,.048,.14,0x43494e,x,.416,ex.z+dz,scene);
   for(let dz of [-1.08,1.08])box(.13,.04,.11,0xa0acae,x,.34,ex.z+dz)
 }
 for(let dz of [-.62,.62]){modelBox(9.88,.045,.18,0x64727b,ex.x,.43,ex.z+dz,scene);modelBox(9.88,.03,.068,0xbcc9d0,ex.x,.464,ex.z+dz,scene,.65,.26)}
 for(let dx of [-4.65,4.65]){
   const x=ex.x+dx,z=ex.z-1.43;box(.12,2.8,.12,0x718997,x,1.72,z);
   box(.09,.09,1.50,0x8197a0,x,3.10,z+.70);
   beam([x,2.72,z],[x,3.10,z+.68],.04,0x7b9099,scene);
   cylinder(.07,.07,.14,0xa88b68,x,3.02,ex.z,scene);
 }
 box(9.25,.021,.021,0x536d78,ex.x,2.98,ex.z);box(9.25,.018,.018,0x83949a,ex.x,3.16,ex.z);
 for(let dx of [-3,-1.5,0,1.5,3])box(.012,.18,.012,0x687d86,ex.x+dx,3.07,ex.z);
}
// A miniature railway loop in the free exhibit bay.
function makeDiorama(){
 const root=new T.Group();root.position.set(8.8,0,7);scene.add(root);
 brick(8.0,.62,4.8,0x507f69,0,.31,0,root,false);
 box(7.85,.12,4.65,0x9cc580,0,.68,0,root);
 const rx=3.13,rz=1.67,N=48;
 for(let i=0;i<N;i++){
   const a=i*Math.PI*2/N,b=(i+1)*Math.PI*2/N;
   const tie=box(.075,.04,.42,0x826c54,rx*Math.cos(a),.78,rz*Math.sin(a),root);
   tie.rotation.y=-Math.atan2(rz*Math.cos(a),-rx*Math.sin(a));
   for(let dr of [-.14,.14]){
     const x1=(rx+dr)*Math.cos(a),z1=(rz+dr)*Math.sin(a),x2=(rx+dr)*Math.cos(b),z2=(rz+dr)*Math.sin(b);
     const r=box(Math.hypot(x2-x1,z2-z1)+.025,.04,.034,0xb5c6cc,(x1+x2)/2,.82,(z1+z2)/2,root);
     r.rotation.y=-Math.atan2(z2-z1,x2-x1);
   }
 }
 for(let i=0;i<4;i++){
   const x=-1.8+i*1.15;brick(.68,.56,.7,[0xf0d291,0xe58467,0xcddfee,0xeac859][i],x,1.01,0,root,false);
   brick(.79,.095,.79,0x315d73,x,1.34,0,root,false);box(.18,.25,.018,0x8aafcd,x,1.09,.36,root)
 }
 for(let i=0;i<5;i++){let x=-2.3+i*1.1,z=i%2?.73:-.73;cylinder(.065,.09,.22,0x967958,x,.84,z,root);cylinder(.04,.24,.48,0x429d69,x,1.13,z,root)}
 for(let i=0;i<3;i++){
   const car=new T.Group();root.add(car);dioramaMotion.push(car);
   modelBox(.56,.25,.35,i===0?0x1f64a1:0xf4f0de,0,.20,0,car);
   modelBox(.56,.06,.36,0xf0bc43,0,.12,0,car);
   for(let z of [-.18,.18])for(let xx of [-.13,.13]){modelBox(.13,.1,.015,0x2d536c,xx,.25,z,car);const w=cylinder(.065,.065,.04,0x253848,xx,.075,z,car,8);w.rotation.x=Math.PI/2}
 }
 panel('움직이는 미니 철도',8.8,2.05,4.63,3.1,.48,'#47836d');addObstacle(8.8,7,8,4.8)
}
function animateTrains(dt,now){
 for(const d of movingDoors){d.travel+=(d.target-d.travel)*Math.min(1,dt*7);if(Math.abs(d.target-d.travel)<.0005)d.travel=d.target;d.node.position.x=d.base+d.dir*d.travel*.20}
 for(const a of doorPeople)a.node.visible=a.door.target===1&&a.door.travel>.65;
 let phase=now*.00037;
 for(let i=0;i<dioramaMotion.length;i++){
   const a=phase-i*.245,x=3.13*Math.cos(a),z=1.67*Math.sin(a),car=dioramaMotion[i];car.position.set(x,.82,z);car.rotation.y=-Math.atan2(1.67*Math.cos(a),-3.13*Math.sin(a))
 }
}
let cabinScene=null,cabinPos={x:0,z:4.5,yaw:0,pitch:0},cabinType=-1,pausedFrom='play';
function buildCabin(i){
 const ex=EXHIBITS[i],room=new T.Scene();room.background=new T.Color(0xdbe8ee);
 const styles=[{seat:0x354d78,head:0xf2f1ed,floor:0x737d89,wall:0xe5e3dc,trim:0x8c9cae,rows:10},{seat:0x334b63,head:0xd3b88b,floor:0x666c75,wall:0xe9e7e2,trim:0xb2a28c,rows:9},{seat:0x893e48,head:0xece4dc,floor:0x81858a,wall:0xe5e2db,trim:0xa9adb0,rows:10},{seat:0x526d8e,head:0xf4eee2,floor:0x77736e,wall:0xe7dfce,trim:0x9a8875,rows:10},{seat:0x679b87,head:0xcbd8d0,floor:0x929a9d,wall:0xe6e9e7,trim:0x4a9b71,rows:0}];
 const a=styles[i],metro=i===4;
 room.add(new T.HemisphereLight(0xffffff,0x9aa5ae,2.0));const light=new T.DirectionalLight(0xfff5e8,.8);light.position.set(0,4,3);room.add(light);
 const b=(w,h,d,c,x,y,z,metal=0,rough=.75)=>modelBox(w,h,d,c,x,y,z,room,metal,rough);
 function cushion(w,h,d,c,x,y,z){const sh=new T.Shape(),r=Math.min(w,h)*.22;sh.moveTo(-w/2+r,-h/2);sh.lineTo(w/2-r,-h/2);sh.quadraticCurveTo(w/2,-h/2,w/2,-h/2+r);sh.lineTo(w/2,h/2-r);sh.quadraticCurveTo(w/2,h/2,w/2-r,h/2);sh.lineTo(-w/2+r,h/2);sh.quadraticCurveTo(-w/2,h/2,-w/2,h/2-r);sh.lineTo(-w/2,-h/2+r);sh.quadraticCurveTo(-w/2,-h/2,-w/2+r,-h/2);const g=new T.ExtrudeGeometry(sh,{depth:d,bevelEnabled:true,bevelSize:.015,bevelThickness:.015,bevelSegments:2,steps:1,curveSegments:5});g.translate(0,0,-d/2);const m=new T.Mesh(g,finishMat(c,0,.88));m.position.set(x,y,z);room.add(m);return m}
 b(3.4,.10,12,a.floor,0,-.06,0);b(1.06,.012,12,metro?0xadb5b5:0x565d66,0,.006,0);b(3.4,.12,12,a.wall,0,2.65,0);
 for(const side of [-1,1]){
 b(.14,2.6,12,a.wall,side*1.74,1.3,0);b(.12,.12,12,a.trim,side*1.64,.13,0);
 for(let j=0;j<8;j++){const z=-5.25+j*1.5;
 b(.08,.91,1.27,0x43515a,side*1.65,1.52,z);b(.075,.80,1.15,0x9cc7dc,side*1.60,1.52,z,.18,.18);b(.08,.20,1.12,0x87aa91,side*1.55,1.18,z);b(.09,.045,1.23,0xe9eff0,side*1.54,1.94,z);b(.12,.06,1.29,a.trim,side*1.59,1.04,z);
 if(i===3)b(.09,.13,1.22,0xb4a18a,side*1.52,1.91,z);
 }
 if(metro){for(let j=0;j<3;j++){const z=-3.8+j*3.8;cushion(.63,.15,2.65,a.seat,side*1.22,.48,z);cushion(.13,.48,2.65,a.seat,side*1.51,.76,z);for(let k=0;k<5;k++)b(.60,.012,.018,0xb9cec4,side*1.22,.565,z-1.06+k*.53);cylinder(.026,.026,2.4,0xbfc7ca,side*.69,1.2,z,room);b(.045,.045,2.7,0xbfc7ca,side*.69,2.28,z,.7,.25);for(let k=0;k<5;k++){const zz=z-1.05+k*.52;b(.025,.18,.025,0x707d83,side*.69,2.17,zz);const ring=new T.Mesh(new T.TorusGeometry(.075,.015,8,18),finishMat(0xe7e9e7,0,.4));ring.position.set(side*.69,2.04,zz);ring.rotation.y=Math.PI/2;room.add(ring)}}
 for(let z of [-1.9,1.9]){b(.09,1.95,.83,0xcbd1d1,side*1.54,1.05,z);b(.10,.65,.65,0x7498ac,side*1.48,1.45,z,.1,.2);b(.11,1.9,.025,0x68757b,side*1.47,1.05,z);}
 }else{for(let j=0;j<a.rows;j++){const z=-4.7+j*(9.4/(a.rows-1));for(const x of [.81,1.28]){b(.30,.38,.34,0x656b71,side*x,.22,z,.35);cushion(.40,.15,.54,a.seat,side*x,.48,z);const back=cushion(.40,.62,.13,a.seat,side*x,.79,z+.22);back.rotation.x=-.09;cushion(.33,.20,.14,a.head,side*x,1.04,z+.24);b(.035,.07,.42,0x777d83,side*(x-.20),.68,z,.2);b(.035,.07,.42,0x777d83,side*(x+.20),.68,z,.2);b(.29,.22,.025,0x555c64,side*x,.77,z+.31);if(i===1)b(.18,.11,.028,0x263c4b,side*x,.91,z+.32,.1,.3)} }
 b(.62,.065,11.5,a.trim,side*1.36,2.11,0,.2);b(.035,.13,11.5,0xc9cdd0,side*1.06,2.17,0,.4);
 }
 b(.20,.07,11.8,0xfff8e8,side*1.12,2.56,0);
 }
 for(const z of [-5.99,5.99]){b(3.4,2.64,.13,a.wall,0,1.32,z);b(.98,2.05,.14,a.trim,0,1.02,z-Math.sign(z)*.08,.2);b(.62,.73,.15,0x7998aa,0,1.43,z-Math.sign(z)*.09,.1,.2);const label=panel(z<0?ex.name:'박물관 복귀 버튼',0,2.34,z-Math.sign(z)*.12,1.8,.25,'#3c687c',room);if(z>0)label.rotation.y=Math.PI;}
 for(let z=-5;z<=5;z+=2)b(.48,.035,1.55,0xfff9e9,0,2.58,z);
 // Cabin-only procedural materials and details, no external assets.
 function texture(base,kind){const cv=document.createElement('canvas');cv.width=cv.height=256;const c=cv.getContext('2d');c.fillStyle='#'+base.toString(16).padStart(6,'0');c.fillRect(0,0,256,256);let seed=37;for(let n=0;n<8500;n++){seed=(seed*1664525+1013904223)>>>0;const x=seed%256;seed=(seed*1664525+1013904223)>>>0;const y=seed%256;c.fillStyle=n%2?'rgba(255,255,255,.09)':'rgba(0,0,0,.09)';c.fillRect(x,y,kind==='fabric'?2:1,1)}const t=new T.CanvasTexture(cv);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(kind==='floor'?8:2,kind==='floor'?24:2);return t}
 const fabric=texture(a.seat,'fabric'),floorTex=texture(a.floor,'floor');
 room.traverse(o=>{if(o.isMesh&&o.material?.color){const h=o.material.color.getHex();if(h===a.seat||h===a.floor){o.material=o.material.clone();o.material.color.setHex(0xffffff);o.material.map=h===a.seat?fabric:floorTex;o.material.roughness=.92}}});
 // Curved ceiling shoulders, continuous warm light strips and ventilation slots.
 for(const side of [-1,1]){const shoulder=b(.52,.12,11.85,a.wall,side*1.45,2.43,0);shoulder.rotation.z=side*.55;modelBox(.055,.035,11.7,0xfff5df,side*.91,2.53,0,room,0,.4,0xffe7bf);for(let j=0;j<35;j++)b(.075,.022,.12,0x777f83,side*1.42,2.39,-5.6+j*.32);for(let j=0;j<8;j++){const z=-5.25+j*1.5;const cv=document.createElement('canvas');cv.width=512;cv.height=256;const ctx=cv.getContext('2d');const grad=ctx.createLinearGradient(0,0,0,256);grad.addColorStop(0,'#92c5e6');grad.addColorStop(.65,'#e4edf0');grad.addColorStop(1,'#739a65');ctx.fillStyle=grad;ctx.fillRect(0,0,512,256);for(let n=0;n<9;n++){ctx.fillStyle=n%2?'#719b76':'#92ad85';ctx.beginPath();ctx.moveTo(n*70-60,220);ctx.lineTo(n*70+30,100+(n*37)%65);ctx.lineTo(n*70+140,220);ctx.fill()}ctx.fillStyle='rgba(255,255,255,.25)';ctx.fillRect(0,0,512,8);const tex=new T.CanvasTexture(cv);tex.colorSpace=T.SRGBColorSpace;const win=new T.Mesh(new T.PlaneGeometry(1.12,.76),new T.MeshBasicMaterial({map:tex}));win.position.set(side*1.505,1.52,z);win.rotation.y=-side*Math.PI/2;room.add(win);b(.055,.035,1.22,0xc6c9c8,side*1.49,1.10,z);if(!metro){const tag=sign(String(j+1)+' A B / C D','#e5e4df','#384653',.35,.09,room);tag.position.set(side*1.04,2.19,z);tag.rotation.y=-side*Math.PI/2;}}}
 if(!metro){for(let j=0;j<a.rows;j++){const z=-4.7+j*(9.4/(a.rows-1));for(const side of [-1,1])for(const x of [.81,1.28]){b(.25,.018,.035,0x9fa6aa,side*x,.87,z+.33);b(.07,.025,.022,0x353e45,side*x,.86,z+.35);b(.28,.12,.018,0x343b43,side*x,.58,z+.32);}}}else{for(const side of [-1,1])for(const z of [-1.9,1.9]){const map=sign('●  2호선  ·  순환선  ●','#f5f6f3','#25864b',.76,.15,room);map.position.set(side*1.46,2.14,z);map.rotation.y=-side*Math.PI/2;}}
 for(const z of [-4,0,4]){const lamp=new T.PointLight(0xfff4df,7,5,2);lamp.position.set(0,2.38,z);room.add(lamp)}
   const person=new T.Group();room.add(person);person.position.set(0,0,-5.12);person.scale.setScalar(3.0);
   const k=i,shirt=[0xc5a16b,0xf3c62e,0xf4f4ef,0x7546a6,0x278b57][k];
   const B=(w,h,d,c,x,y,z)=>modelBox(w,h,d,c,x,y,z,person,0,.38);
   const C=(r,t,h,c,x,y,z)=>cylinder(r,t,h,c,x,y,z,person,16);
   for(const x of [-.045,.045]){B(.078,.16,.085,k===1?0x378b38:0x263b53,x,.08,0);B(.078,.04,.115,0x263b53,x,.02,.018)}
   B(.18,.19,.10,shirt,0,.25,0);
   for(const x of [-.116,.116]){B(.047,.15,.065,shirt,x,.25,0);C(.028,.028,.045,0xffcf36,x,.155,.015)}
   C(.079,.079,.13,0xffcf36,0,.415,0);C(.04,.04,.025,0xffcf36,0,.49,0);
   for(const x of [-.028,.028])B(.013,.019,.006,0x20252b,x,.43,.078);B(.045,.009,.006,0x503321,0,.395,.078);
   if(k===0){C(.135,.135,.018,0x76502d,0,.485,0);C(.075,.09,.07,0xb28a53,0,.525,0);B(.15,.16,.08,0x79502e,0,.25,-.085);for(const x of [-.05,.05]){B(.022,.18,.012,0x79502e,x,.25,.057);B(.05,.045,.014,0xe6c99a,x,.22,.065)}C(.035,.035,.07,0x303b40,.10,.16,.08)}
   if(k===1){for(let y=.19;y<.58;y+=.043)for(let x of [-.065,-.022,.022,.065]){if(y>.35&&Math.abs(x)<.05&&y<.49)continue;const m=new T.Mesh(new T.SphereGeometry(.027,8,6),finishMat(0xffd33b,0,.42));m.position.set(x,y,.09);person.add(m)}for(const x of [-.09,.09]){const leaf=B(.07,.32,.055,0x399c46,x,.28,.04);leaf.rotation.z=x>0?-.23:.23}C(.025,.045,.055,0x78a744,0,.59,0)}
   if(k===2){C(.112,.112,.15,0xf1f3f4,0,.45,0);B(.15,.075,.018,0x314b67,0,.445,.106);B(.13,.09,.08,0xaab6c4,0,.25,-.09);B(.10,.055,.018,0x547b9a,0,.26,.06);B(.025,.02,.02,0xe65242,.04,.27,.075)}
   if(k===3){C(.12,.12,.025,0x38255b,0,.49,0);C(.008,.085,.15,0x7546a6,0,.57,0);B(.20,.23,.025,0x482b78,0,.25,-.07);C(.012,.012,.25,0x9b6b35,.15,.22,.05);const star=new T.Mesh(new T.OctahedronGeometry(.045),finishMat(0xffd34a));star.position.set(.15,.37,.05);person.add(star)}
   if(k===4){C(.10,.11,.10,0x278b57,0,.49,0);for(const x of [-.055,.055]){const eye=new T.Mesh(new T.SphereGeometry(.038,10,8),finishMat(0x75bd57));eye.position.set(x,.55,.045);person.add(eye)}B(.12,.15,.025,0xb5d86b,0,.25,.065);for(let j=0;j<4;j++){const spike=new T.Mesh(new T.ConeGeometry(.035,.075,4),finishMat(0xf4a23b));spike.position.set(0,.19+j*.085,-.10);spike.rotation.x=-Math.PI/2;person.add(spike)}}

 const plastic=finishMat(0xffcf36,0,.23);person.traverse(o=>{if(o.isMesh&&o.material?.color?.getHex()===0xffcf36)o.material=plastic});
 const faceCanvas=document.createElement('canvas');faceCanvas.width=256;faceCanvas.height=256;const fc=faceCanvas.getContext('2d');fc.clearRect(0,0,256,256);fc.fillStyle='#24201b';for(const x of [86,170]){fc.beginPath();fc.ellipse(x,100,13,19,0,0,Math.PI*2);fc.fill();}fc.strokeStyle='#38251b';fc.lineWidth=9;fc.beginPath();fc.arc(128,133,37,.15,Math.PI-.15);fc.stroke();fc.fillStyle='white';for(const x of [82,166]){fc.beginPath();fc.arc(x,94,4,0,Math.PI*2);fc.fill();}const ft=new T.CanvasTexture(faceCanvas);ft.colorSpace=T.SRGBColorSpace;if(k!==2){const fm=new T.Mesh(new T.PlaneGeometry(.14,.13),new T.MeshBasicMaterial({map:ft,transparent:true,depthWrite:false}));fm.position.set(0,.415,.085);person.add(fm);}
 for(const x of [-.116,.116]){const hand=new T.Mesh(new T.TorusGeometry(.025,.009,10,20,Math.PI*1.55),finishMat(0xffcf36,0,.24));hand.position.set(x,.145,.035);person.add(hand);}
 const host=panel(HOSTS[i],0,2.22,-5.10,1.25,.22,'#24465e',room);
 for(const side of [-1,1]){for(let j=0;j<8;j++){const z=-5.25+j*1.5;b(.035,.025,1.26,0xd8d9d7,side*1.48,1.96,z,.3,.3);b(.045,.025,1.26,0xb9bdbf,side*1.48,1.07,z,.4,.3);if(!metro){b(.04,.20,1.16,0xd0ccc2,side*1.46,1.99,z);}}for(let j=0;j<12;j++){b(.025,.025,.85,0xb4b9bc,side*.55,.018,-5.5+j);}}
 for(const z of [-5.75,5.75]){b(.025,1.9,.035,0xb7bdc1,-.51,1.05,z,.75,.24);b(.025,1.9,.035,0xb7bdc1,.51,1.05,z,.75,.24);}
 return room
}
const HOSTS=['탐험가','옥수수 인간','우주비행사','마법사','공룡 인간'];
const cabinCache=new Map();
function activePos(){return state==='cabin'?cabinPos:p}
function navigable(){return state==='play'||state==='cabin'}
function exhibitNear(){if(state!=='play')return -1;const n=nearest();return n.kind==='station'&&n.d<=2.55?n.i:-1}
function exhibitHUD(){
 const i=exhibitNear(),inside=state==='cabin',quiz=state==='quiz';
 $('exhibitName').textContent=inside?EXHIBITS[cabinType].name+' · '+HOSTS[cabinType]+' 만나기':i>=0?EXHIBITS[i].name+' · 객실 미션':'열차 가까이에서 퀴즈를 시작해요.';
 $('cabinBtn').hidden=inside||quiz;$('cabinBtn').disabled=i<0;$('cabinBtn').textContent=i>=0&&keys.has(i)?'객실 다시 탐방':'퀴즈 풀기';
 $('exitCabinBtn').hidden=!inside;$('minimap').hidden=inside||quiz;
}
function enterCabin(){const i=exhibitNear();if(i<0)return;
 if(!cabinCache.has(i))cabinCache.set(i,buildCabin(i));
 cabinType=i;cabinScene=cabinCache.get(i);cabinPos={x:0,z:4.7,yaw:0,pitch:0};
 state='cabin';clearInput();overlays(null);$('interactBtn').textContent='대화 · E';$('hint').textContent='통로 끝의 '+HOSTS[i]+'에게 가 보세요!';exhibitHUD();renderer?.domElement.focus({preventScroll:true})
}
function leaveCabin(){if(state!=='cabin')return;state='play';clearInput();overlays(null);exhibitHUD();toast('박물관으로 돌아왔어요. 미션을 계속할 수 있어요!');renderer?.domElement.focus({preventScroll:true})}
function updateCabin(dt){
 const q=cabinPos;q.yaw+=(Number(has('turnRight'))-Number(has('turnLeft')))*dt*1.9;
 const f=Number(has('forward'))-Number(has('back')),s=Number(has('right'))-Number(has('left')),v=Math.hypot(f,s)||1;
 q.x=clamp(q.x+(Math.sin(q.yaw)*f+Math.cos(q.yaw)*s)*dt*2.3/v,-.49,.49);q.z=clamp(q.z+(-Math.cos(q.yaw)*f+Math.sin(q.yaw)*s)*dt*2.3/v,-4.35,5.35);elapsed+=dt;$('time').textContent=timeText();const near=q.z<-3.45;$('interactBtn').classList.toggle('ready',near);$('interactBtn').textContent='대화 · E';$('hint').textContent=near?HOSTS[cabinType]+'에게 E로 말을 걸어요!':'통로 끝의 '+HOSTS[cabinType]+'에게 가 보세요!'
}

function makeKey(parent){const g=new T.Group();parent.add(g);let ring=new T.Mesh(new T.TorusGeometry(.22,.08,8,16),mat(0xf5c34d));g.add(ring);box(.13,.60,.13,0xf5c34d,0,-.47,0,g);box(.27,.11,.13,0xffdf7f,.12,-.65,0,g);box(.20,.11,.13,0xffdf7f,.08,-.47,0,g);return g}
function buildScene(){
 T=window.THREE;scene=new T.Scene();scene.background=new T.Color(0xd9edf6);scene.fog=new T.Fog(0xd9edf6,23,64);camera=new T.PerspectiveCamera(73,1,.06,80);camera.rotation.order='YXZ';
 renderer=new T.WebGLRenderer({antialias:true,powerPreference:'high-performance'});renderer.setPixelRatio(Math.min(1.45,window.devicePixelRatio||1));renderer.outputColorSpace=T.SRGBColorSpace;renderer.toneMapping=T.ACESFilmicToneMapping;renderer.toneMappingExposure=1.15;renderer.domElement.tabIndex=0;$('view').appendChild(renderer.domElement);
 scene.add(new T.HemisphereLight(0xf7fcff,0x9aac9a,2.0));const sun=new T.DirectionalLight(0xffefd0,2.1);sun.position.set(-8,18,10);scene.add(sun);const fill=new T.DirectionalLight(0xc4e7ff,.85);fill.position.set(10,10,-8);scene.add(fill);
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
 panel('JUAN BRICK MUSEUM',0,3.2,14.79,7.8,.95,'#224e70').rotation.y=Math.PI;
 panel('출구 · 열쇠 5개',0,3.45,-14.72,4.2,.67,'#9b712b');
 exitDoor=new T.Group();exitDoor.position.set(0,0,-14.66);scene.add(exitDoor);
 box(3.7,3.06,.2,0x9f7834,0,1.52,0,exitDoor);box(3.43,2.9,.24,0xf9ce60,0,1.45,.13,exitDoor);box(.07,2.9,.07,0xa47d39,0,1.45,.29,exitDoor);
 for(let x of [-.27,.27])box(.12,.38,.12,0x53667a,x,1.42,.33,exitDoor);
 exitLight=cylinder(.19,.19,.09,0xdc5e4d,0,3.07,-14.40,scene);exitLight.rotation.x=Math.PI/2;
 for(let i=0;i<EXHIBITS.length;i++){
   const e=EXHIBITS[i];
   brick(10.25,.28,3.6,0x6a94aa,e.x,.14,e.z,scene,false);box(10.1,.06,3.42,0xb9c9c9,e.x,.31,e.z);
   detailedTrack(e);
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
 makeDiorama();
 batchStatic();resize();window.addEventListener('resize',resize);if(window.ResizeObserver)new ResizeObserver(resize).observe($('stage'));setupLook(renderer.domElement);
}
function batchStatic(){
 if(!T.InstancedMesh)return;
 const keep=new Set([exitLight]);for(const a of doorPeople)a.node.traverse(n=>keep.add(n));exitDoor.traverse(n=>keep.add(n));for(const d of movingDoors)d.node.traverse(n=>keep.add(n));for(const c of dioramaMotion)c.traverse(n=>keep.add(n));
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
function overlays(which){for(let id of ['intro','quiz','paused','won'])$(id).hidden=id!==which;$('hud').hidden=which==='intro';$('pauseBtn').disabled=state==='intro'||state==='won'||state==='quiz';$('resetBtn').disabled=state==='intro';$('interactBtn').disabled=!navigable();if(!navigable())clearInput();exhibitHUD()}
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
 for(const d of movingDoors){d.target=d.travel=0;d.node.position.x=d.base}for(const a of doorPeople)a.node.visible=false;cabinType=-1;pausedFrom='play';if(exitDoor)exitDoor.position.x=0;state='play';overlays(null);$('toast').hidden=true;updateHUD();if(renderer)renderer.domElement.focus({preventScroll:true});toast('반가워요! 지도에서 가까운 전시관으로 가 보세요.')
}
async function start(){
 if($('startBtn').disabled)return;$('startBtn').disabled=true;$('loadMsg').textContent='3D 박물관을 준비하고 있어요…';unlockSound();
 try{await loadThree();if(!renderer)buildScene();reset();$('loadMsg').textContent=''}catch(e){$('loadMsg').textContent='시작할 수 없어요: '+e.message+' (WebGL 지원 브라우저를 사용해 주세요.)';if(renderer){try{renderer.dispose();renderer.domElement.remove()}catch(_){}renderer=null;stations=[];obstacles=[];movingDoors.length=0;trains.length=0;dioramaMotion.length=0;materials.clear();geometries.clear();metalMats.clear();cabinCache.clear()}}
 finally{$('startBtn').disabled=false}
}
function nearest(){let best={kind:null,d:Infinity};for(let i=0;i<stations.length;i++){const s=stations[i],d=Math.hypot(p.x-s.x,p.z-s.z);if(d<best.d)best={kind:'station',i,d}}let d=Math.hypot(p.x,p.z+13.45);if(d<best.d)best={kind:'exit',d};return best}
function interact(){if(state==='cabin'){if(cabinPos.z>=-3.45){toast('피규어에게 조금 더 가까이 가 보세요!');return}if(keys.has(cabinType)){toast('이미 열쇠를 받았어요! 박물관 복귀 버튼을 눌러요.');return}openQuiz(cabinType);return}if(state!=='play')return;unlockSound();const n=nearest();if(n.d>2.15){toast('퀴즈 단말기나 황금 출입문에 가까이 가 보세요!');return}
 if(n.kind==='exit'){if(keys.size===5){win();return}toast('열쇠를 '+(5-keys.size)+'개 더 모아야 해요!');return}
 enterCabin()
}
function openQuiz(i){current=i;state='quiz';quizSolved=false;usedQuestionAttempts=0;feedbackLocked=false;overlays('quiz');const q=assigned[i];
 $('quizCategory').textContent=HOSTS[i]+'의 퀴즈 · '+EXHIBITS[i].category;
 $('question').textContent=q.text;$('feedback').textContent='정답을 하나 골라 봐요.';$('continueBtn').hidden=true;$('closeQuiz').hidden=false;
 const box=$('answers');box.innerHTML='';q.options.forEach((o,j)=>{const b=document.createElement('button');b.className='answer';b.textContent=o.text;b.addEventListener('click',()=>answer(j,b));box.appendChild(b)});$('question').setAttribute('tabindex','-1');$('question').focus()
}
function answer(j,b){if(state!=='quiz'||quizSolved||feedbackLocked||b.disabled)return;const q=assigned[current],option=q.options[j];usedQuestionAttempts++;
 if(option.right){quizSolved=true;b.classList.add('good');Array.from($('answers').children).forEach(x=>x.disabled=true);$('feedback').textContent='정답! '+q.explain;$('continueBtn').hidden=false;$('closeQuiz').hidden=true;beep(540,880,.22);$('continueBtn').focus()}
 else{wrongCount++;b.classList.add('wrong');b.disabled=true;$('feedback').textContent='괜찮아요! 힌트: '+q.hint+' 다시 골라 보세요.';beep(250,200,.12)}
}
function claim(){if(state!=='quiz'||!quizSolved||current<0||keys.has(current))return;keys.add(current);stations[current].key.visible=false;stations[current].plate.material=mat(0x68bf7e);const name=stations[current].name;current=-1;state='cabin';overlays(null);updateHUD();beep(670,1050,.24);toast(keys.size===5?'모든 열쇠를 찾았어요! 북쪽 황금 출입문으로 가요!':name+' 열쇠 획득! '+keys.size+'/5');renderer?.domElement.focus({preventScroll:true})}
function closeQuiz(){if(state!=='quiz'||quizSolved)return;current=-1;state='cabin';overlays(null);renderer?.domElement.focus({preventScroll:true})}
function win(){if(state!=='play'||keys.size!==5)return;state='won';exitDoor.position.x=4.2;overlays('won');$('winText').textContent='다섯 열쇠를 모으고 출입문을 열었어요! 탐험 시간 '+timeText()+'. 훌륭한 철도 탐험가예요.';beep(440,880,.4);$('againBtn').focus()}
function pause(){if(navigable()){pausedFrom=state;state='paused';overlays('paused')}else if(state==='paused'){state=pausedFrom;overlays(null);if(state==='cabin'){$('hint').textContent='통로 끝 피규어에게 E로 말을 걸어요.';$('interactBtn').textContent='대화 · E'}renderer?.domElement.focus({preventScroll:true})}}
function restart(){if(state==='intro')return;reset()}
function setupLook(cv){
 let drag=null;cv.addEventListener('pointerdown',e=>{if(!navigable()||(e.pointerType==='mouse'&&e.button!==0))return;cv.focus({preventScroll:true});drag={id:e.pointerId,x:e.clientX,y:e.clientY};try{cv.setPointerCapture(e.pointerId)}catch(_){}});
 cv.addEventListener('pointermove',e=>{if(!drag||drag.id!==e.pointerId||!navigable())return;const q=activePos();q.yaw+=(e.clientX-drag.x)*.006;q.pitch=clamp(q.pitch-(e.clientY-drag.y)*.004,-.65,.55);drag.x=e.clientX;drag.y=e.clientY});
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
 $('time').textContent=timeText();drawMap();exhibitHUD();
}
function render(now){const dt=Math.min(.05,Math.max(0,(now-last)/1000));last=now;if(state==='play')update(dt);else if(state==='cabin')updateCabin(dt);if(navigable())animateTrains(dt,now);if(now>toastUntil)$('toast').hidden=true;
 if(renderer){try{for(let i=0;i<stations.length;i++){const k=stations[i].key;if(k.visible){k.rotation.y=now*.0018;k.position.y=2.24+Math.sin(now*.003+i)*.08}}const inCabin=state==='cabin'||state==='quiz'||(state==='paused'&&pausedFrom==='cabin'),q=inCabin?cabinPos:p;camera.position.set(q.x,1.65,q.z);camera.rotation.set(q.pitch,-q.yaw,0);renderer.render(inCabin?cabinScene:scene,camera)}catch(e){console.error(e);state='intro';overlays('intro');$('loadMsg').textContent='3D 화면에 오류가 발생했습니다. 페이지를 새로고침해 주세요.';return}}
 requestAnimationFrame(render)
}
window.addEventListener('keydown',e=>{if(keymap[e.code]&&navigable()){e.preventDefault();input.set('k'+e.code,keymap[e.code])}if(e.repeat)return;if(e.code==='KeyE'&&navigable()){e.preventDefault();interact()}if((e.code==='KeyP'||e.code==='Escape')&&(navigable()||state==='paused')){e.preventDefault();pause()}if(e.code==='KeyF'){e.preventDefault();fullScreen()}});
window.addEventListener('keyup',e=>input.delete('k'+e.code));
window.addEventListener('blur',clearInput);document.addEventListener('visibilitychange',()=>{if(document.hidden&&navigable())pause()});
document.querySelectorAll('[data-hold]').forEach(b=>{b.addEventListener('pointerdown',e=>{if(e.pointerType==='mouse'&&e.button!==0)return;if(!navigable())return;e.preventDefault();try{b.setPointerCapture(e.pointerId)}catch(_){}input.set('p'+e.pointerId,b.dataset.hold);b.classList.add('active')});for(const event of ['pointerup','pointercancel','lostpointercapture'])b.addEventListener(event,e=>{input.delete('p'+e.pointerId);b.classList.remove('active')})});
async function fullScreen(){try{if(document.fullscreenElement)await document.exitFullscreen();else{const shell=document.querySelector('.shell');if(shell.requestFullscreen)await shell.requestFullscreen();else toast('브라우저에서 전체화면을 켜 주세요.')}}catch(e){toast('전체화면이 제한되어 있어요. 독립 실행 HTML에서 다시 시도해 주세요.')}resize()}
$('cabinBtn').onclick=enterCabin;$('exitCabinBtn').onclick=leaveCabin;$('startBtn').onclick=start;$('guideBtn').onclick=()=>$('guideText').hidden=!$('guideText').hidden;$('continueBtn').onclick=claim;$('closeQuiz').onclick=closeQuiz;$('pauseBtn').onclick=pause;$('resumeBtn').onclick=pause;$('againBtn').onclick=restart;$('resetBtn').onclick=restart;$('interactBtn').onclick=interact;$('fullBtn').onclick=fullScreen;$('soundBtn').onclick=()=>{sound=!sound;$('soundBtn').textContent=sound?'♪ 소리':'♪ 음소거';$('soundBtn').setAttribute('aria-pressed',String(sound));if(sound)unlockSound()};
requestAnimationFrame(render);
</script></body></html>'''

components.html(GAME_HTML, height=935, scrolling=True)
st.download_button("독립 실행 HTML 받기 (전체화면 플레이)", GAME_HTML, file_name="brick_rail_museum_v5.html", mime="text/html", on_click="ignore")
with st.expander("배포 및 조작 안내"):
    st.markdown("**배포:** 이 파일과 requirements.txt (내용: streamlit)를 GitHub에 올리고 Streamlit Community Cloud에서 실행 파일을 지정하세요.\n\n**PC:** W/A/S/D 이동 · 마우스 드래그 또는 ←/→ 회전 · E 조사 · P 일시 정지. **모바일:** 하단 버튼 및 화면 드래그.\n\n열차 앞에서 퀴즈 풀기를 누르면 객실로 이동합니다. 통로 끝 피규어에게 E로 말을 걸어 퀴즈를 풀고, 박물관 복귀 버튼으로 돌아오세요.\n\n3D 그래픽을 위한 Three.js는 공개 CDN에서 불러오므로 인터넷 연결이 필요합니다.")
