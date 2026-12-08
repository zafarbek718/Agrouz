<!DOCTYPE html>
<html lang="uz">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Agrouz</title>
<script src="https://telegram.org/js/telegram-web-app.js"></script>
<style>
:root{--bg:#f2f5f3;--card:#fff;--ink:#14231d;--mute:#6b7a73;--line:#dfe6e2;--accent:#0f7a5c;--ai:#fff;--up:#0f7a5c;--down:#d6452a}
:root[data-theme="dark"]{--bg:#0f1713;--card:#18231d;--ink:#eef4f0;--mute:#8fa097;--line:#27352d;--accent:#2fbf8f;--ai:#06150e;--up:#2fbf8f;--down:#ff8a63}
*{box-sizing:border-box;margin:0}
body{font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--ink);padding:14px 14px 90px}
h2{font-size:21px;margin-bottom:12px}
h3{font-size:16px;margin:18px 0 6px}
.note{font-size:12px;color:var(--mute);margin-bottom:8px}
.warn{font-size:12px;background:var(--card);border:1px dashed var(--down);color:var(--down);border-radius:10px;padding:8px 10px;margin-bottom:10px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px;margin-bottom:10px}
.wx .big{display:flex;align-items:center;gap:12px}
.wx .t{font-size:38px;font-weight:700}
.wx .i{font-size:44px}
.wx .m{font-size:13px;color:var(--mute)}
.days{display:flex;gap:8px;margin-top:12px}
.days div{flex:1;text-align:center;background:var(--bg);border-radius:10px;padding:8px 2px;font-size:12px}
.days b{display:block;font-size:13px;margin:2px 0}
.row{display:flex;align-items:center;gap:10px;padding:11px 0;border-bottom:1px solid var(--line)}
.row:last-child{border:0}
.row .e{font-size:28px}
.row .t{flex:1;font-size:15px;font-weight:600;min-width:0}
.row .t small{display:block;font-weight:400;font-size:12px;color:var(--mute)}
.row .p{text-align:right;font-weight:700;font-size:15px;flex:none}
.row .p small{display:block;font-size:12px;font-weight:600;color:var(--mute)}
.up{color:var(--up)!important}
.chips{display:flex;gap:8px;overflow-x:auto;margin-bottom:10px;scrollbar-width:none}
.chips button{flex:none;border:1px solid var(--line);background:var(--card);color:var(--ink);padding:8px 14px;border-radius:20px;font-size:14px}
.chips button.on{background:var(--accent);color:var(--ai);border-color:var(--accent)}
input,select{width:100%;padding:12px;border-radius:10px;border:1px solid var(--line);background:var(--card);color:var(--ink);font-size:15px;margin-bottom:8px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.btn{width:100%;border:0;background:var(--accent);color:var(--ai);padding:13px;border-radius:12px;font-size:15px;font-weight:700;margin-top:4px}
.btn.s{width:auto;padding:8px 12px;font-size:13px;margin:4px 0 0}
.btn.g{background:var(--bg);color:var(--ink);border:1px solid var(--line)}
.btn.r{background:none;color:var(--down);border:1px solid var(--line)}
.badge{display:inline-block;background:var(--accent);color:var(--ai);font-size:12px;padding:3px 10px;border-radius:10px;font-weight:600}
.stats{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:10px 0}
.stats div{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px}
.stats b{display:block;font-size:18px}
.stats span{font-size:12px;color:var(--mute)}
.who{display:flex;align-items:center;gap:12px;margin-bottom:8px}
.av{width:52px;height:52px;border-radius:50%;background:var(--accent);color:var(--ai);display:flex;align-items:center;justify-content:center;font-size:22px;font-weight:700}
#nav{position:fixed;left:0;right:0;bottom:0;background:var(--card);border-top:1px solid var(--line);display:none;padding:6px 6px calc(6px + env(safe-area-inset-bottom,0px))}
#nav button{flex:1;border:0;background:none;color:var(--mute);font-size:11px;padding:6px 0;display:flex;flex-direction:column;align-items:center;gap:2px}
#nav button span{font-size:22px}
#nav button.on{color:var(--accent);font-weight:700}
.sheet{position:fixed;inset:0;background:rgba(0,0,0,.45);display:none;align-items:flex-end;z-index:10}
.sheet.show{display:flex}
.panel{background:var(--bg);width:100%;border-radius:18px 18px 0 0;padding:16px 14px calc(16px + env(safe-area-inset-bottom,0px))}
.empty{text-align:center;color:var(--mute);padding:20px 0;font-size:14px}
.lbl{font-size:13px;color:var(--mute);margin:4px 0}
</style>
</head>
<body>
<div id="view"></div>
<div id="nav">
  <button data-t="home"><span>🏠</span>Bosh</button>
  <button data-t="buy"><span>🛒</span>Sotib olish</button>
  <button data-t="sell"><span>🌾</span>Sotish</button>
  <button data-t="me"><span>👤</span>Profil</button>
</div>
<div class="sheet" id="sheet"><div class="panel" id="panel"></div></div>

<script>
// ====== SHU YERGA FIREBASE MANZILINI QO'YING ======
// Misol: "https://agrouz-default-rtdb.firebaseio.com"
// Bo'sh qolsa, sinov rejimi: ma'lumotlar faqat shu telefonda saqlanadi.
const DB_URL="";
// ==================================================

const REGIONS={"Toshkent":[41.31,69.28],"Samarqand":[39.65,66.96],"Buxoro":[39.77,64.42],"Farg'ona":[40.38,71.79],"Andijon":[40.78,72.34],"Namangan":[41.0,71.67],"Qashqadaryo":[38.86,65.79],"Surxondaryo":[37.22,67.28],"Xorazm":[41.55,60.63],"Navoiy":[40.1,65.37],"Jizzax":[40.12,67.84],"Sirdaryo":[40.49,68.78],"Qoraqalpog'iston":[42.46,59.61]};
const CATS=["Don","Paxta","Mevalar","Sabzavot","Sut va tuxum","Boshqa"];
const EMO=["🌾","☁️","🍎","🍇","🍉","🍅","🥕","🥔","🌽","🥛","🥚","🍯"];

const tg=(window.Telegram&&window.Telegram.WebApp)||{ready(){},expand(){},colorScheme:"light",initDataUnsafe:{},showAlert(m){alert(m)},showConfirm(m,cb){cb(confirm(m))},sendData(){}};
tg.ready();tg.expand();
document.documentElement.dataset.theme=tg.colorScheme==="dark"?"dark":"light";
const $=id=>document.getElementById(id);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const fmt=n=>Number(n).toLocaleString("ru-RU")+" so'm";
const nid=()=>Date.now().toString(36)+Math.random().toString(36).slice(2,5);
const tu=tg.initDataUnsafe&&tg.initDataUnsafe.user;
const uid=String(tu?tu.id:"demo");
const toList=o=>Object.entries(o||{}).map(([id,v])=>({id,...v}));

/* ---- Ma'lumotlar bazasi (Firebase yoki sinov rejimi) ---- */
function local(m,path,body){
  let t={};try{t=JSON.parse(localStorage.getItem("agro:tree")||"{}")}catch(e){}
  const ks=path.split("/");
  if(m==="GET"){let n=t;for(const k of ks){n=n&&n[k]}return n===undefined?null:n}
  let n=t;for(const k of ks.slice(0,-1)){n=n[k]=n[k]||{}}
  const l=ks[ks.length-1];
  if(m==="PUT")n[l]=body;else if(m==="PATCH")n[l]=Object.assign(n[l]||{},body);else if(m==="DELETE")delete n[l];
  try{localStorage.setItem("agro:tree",JSON.stringify(t))}catch(e){}
  return body===undefined?null:body;
}
async function db(m,path,body){
  if(!DB_URL)return local(m,path,body);
  const r=await fetch(DB_URL.replace(/\/$/,"")+"/"+path+".json",{method:m,headers:{"Content-Type":"application/json"},body:body===undefined?undefined:JSON.stringify(body)});
  if(!r.ok)throw new Error(r.status);
  return r.json();
}

let me=null,products=[],orders=[],tab="home",cat="Hammasi",regRole="xaridor",selEmo=EMO[0],wx=null,err=false;

async function sync(){
  try{
    const [p,o]=await Promise.all([db("GET","products"),me?db("GET",(me.role==="fermer"?"sellerOrders/":"buyerOrders/")+uid):null]);
    products=toList(p).sort((a,b)=>b.ts-a.ts);orders=toList(o).sort((a,b)=>b.ts-a.ts);err=false;
  }catch(e){err=true}
}
async function go(t){
  if(t)tab=t;
  $("view").innerHTML='<div class="empty">Yuklanmoqda…</div>';
  await sync();render();scrollTo(0,0);
}
function render(){
  $("nav").style.display=me?"flex":"none";
  document.querySelectorAll("#nav button").forEach(b=>b.classList.toggle("on",b.dataset.t===tab));
  if(err){$("view").innerHTML='<div class="card"><div class="empty">Serverga ulanib bo\'lmadi.<br>Internetni tekshiring.</div><button class="btn" data-act="retry">Qayta urinish</button></div>';return}
  $("view").innerHTML=!me?viewReg():({home:viewHome,buy:viewBuy,sell:viewSell,me:viewMe})[tab]();
  if(me&&tab==="home")loadWx();
}

/* ---- Ro'yxatdan o'tish ---- */
function viewReg(){
  return `<h2>Agrouz ga xush kelibsiz 🌱</h2>
  <div class="card"><div class="lbl">Siz kimsiz?</div>
  <div class="chips" id="roles"><button data-act="role" data-v="fermer" class="${regRole==="fermer"?"on":""}">🌾 Sotuvchi (fermer)</button><button data-act="role" data-v="xaridor" class="${regRole==="xaridor"?"on":""}">🛒 Xaridor</button></div>
  <input id="rn" placeholder="Ism familiya" value="${esc(tu?[tu.first_name,tu.last_name].filter(Boolean).join(" "):"")}">
  <input id="rp" type="tel" placeholder="Telefon raqam">
  <select id="rr">${Object.keys(REGIONS).map(r=>`<option>${r}</option>`).join("")}</select>
  <button class="btn" data-act="reg">Hisob yaratish</button></div>
  <div class="note">Har bir Telegram akkaunti uchun alohida hisob ochiladi.</div>`;
}

/* ---- Bosh sahifa ---- */
const row=p=>`<div class="row"><span class="e">${p.e}</span><div class="t">${esc(p.name)}<small>${esc(p.sellerName)} · ${esc(p.region)} · ${p.qty} ${p.unit} bor</small></div><div class="p">${fmt(p.price)}<small>1 ${p.unit}</small>${p.seller===uid?'<small class="up">Sizniki</small>':`<button class="btn s" data-act="order" data-id="${p.id}">Sotib olish</button>`}</div></div>`;
function viewHome(){
  const list=products.filter(p=>p.qty>0);
  return `<h2>Salom, ${esc(me.name.split(" ")[0])} 👋</h2>
  ${DB_URL?"":'<div class="warn">Sinov rejimi: ma\'lumotlar faqat shu telefonda. Umumiy bozor uchun DB_URL ni ulang.</div>'}
  <div class="card wx" id="wx"><div class="m">Ob-havo yuklanmoqda…</div></div>
  <h3>Bozor narxlari</h3><div class="note">Sotuvchilar qo'ygan so'nggi e'lonlar</div>
  <div class="card">${list.length?list.slice(0,6).map(row).join(""):'<div class="empty">Hozircha e\'lon yo\'q</div>'}${list.length>6?'<button class="btn g" data-act="all">Hammasini ko\'rish</button>':""}</div>`;
}
const WC=c=>c===0?["☀️","Ochiq"]:c<=3?["⛅","Bulutli"]:c<=48?["🌫️","Tumanli"]:c<=67?["🌧️","Yomg'ir"]:c<=77?["❄️","Qor"]:c<=82?["🌦️","Jala"]:["⛈️","Momaqaldiroq"];
async function loadWx(){
  const [la,lo]=REGIONS[me.region]||REGIONS["Toshkent"];
  try{
    if(!wx||wx.r!==me.region){
      const r=await fetch(`https://api.open-meteo.com/v1/forecast?latitude=${la}&longitude=${lo}&current=temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max,weather_code&timezone=auto&forecast_days=4`);
      wx={r:me.region,d:await r.json()};
    }
    const el=$("wx");if(!el)return;
    const c=wx.d.current,d=wx.d.daily,w=WC(c.weather_code),D=["Yak","Du","Se","Chor","Pay","Ju","Sha"];
    el.innerHTML=`<div class="big"><span class="i">${w[0]}</span><div><div class="t">${Math.round(c.temperature_2m)}°</div><div class="m">${esc(me.region)} · ${w[1]}</div></div></div>
    <div class="m" style="margin-top:6px">💧 Namlik ${c.relative_humidity_2m}% · 💨 Shamol ${Math.round(c.wind_speed_10m)} km/s</div>
    <div class="days">${d.time.slice(1).map((t,i)=>`<div>${D[new Date(t+"T12:00:00").getDay()]}<b>${WC(d.weather_code[i+1])[0]}</b>${Math.round(d.temperature_2m_max[i+1])}° / ${Math.round(d.temperature_2m_min[i+1])}°<br>☔ ${d.precipitation_probability_max[i+1]||0}%</div>`).join("")}</div>`;
  }catch(e){const el=$("wx");if(el)el.innerHTML='<div class="m">Ob-havo yuklanmadi. Internetni tekshiring.</div>'}
}

/* ---- Sotib olish ---- */
function viewBuy(){
  const list=products.filter(p=>p.qty>0&&(cat==="Hammasi"||p.cat===cat));
  return `<h2>Sotib olish</h2>
  <div class="chips">${["Hammasi",...CATS].map(c=>`<button data-act="cat" data-v="${c}" class="${c===cat?"on":""}">${c}</button>`).join("")}</div>
  <div class="card">${list.length?list.map(row).join(""):'<div class="empty">Hozircha e\'lon yo\'q</div>'}</div>`;
}
function openOrder(id){
  const p=products.find(x=>x.id===id);if(!p)return;
  $("panel").innerHTML=`<h3 style="margin-top:0">${p.e} ${esc(p.name)}</h3>
  <div class="note">${esc(p.sellerName)} · ${esc(p.region)} · ${fmt(p.price)} / ${p.unit}</div>
  <div class="lbl">Miqdor (${p.unit}), eng ko'pi ${p.qty}</div>
  <input id="oq" type="number" inputmode="decimal" min="1" max="${p.qty}" value="1">
  <input id="oa" placeholder="Yetkazish manzili">
  <div style="font-size:18px;font-weight:700;margin:6px 0 8px">Jami: <span id="ot">${fmt(p.price)}</span></div>
  <button class="btn" data-act="confirm" data-id="${id}">Buyurtma berish</button>
  <button class="btn g" data-act="closesheet">Bekor qilish</button>`;
  $("sheet").classList.add("show");
  $("oq").oninput=()=>{$("ot").textContent=fmt((+$("oq").value||0)*p.price)};
}
async function confirmOrder(id){
  const q=+$("oq").value,a=$("oa").value.trim();
  if(!(q>0)){tg.showAlert("Miqdorni kiriting.");return}
  if(!a){tg.showAlert("Manzilni kiriting.");return}
  try{
    const p=await db("GET","products/"+id);
    if(!p||q>p.qty){tg.showAlert("Yetarli mahsulot qolmagan"+(p?" (bor: "+p.qty+")":"")+".");await go();$("sheet").classList.remove("show");return}
    const o={id:nid(),ts:Date.now(),name:p.name,e:p.e,unit:p.unit,qty:q,price:p.price,total:q*p.price,buyer:uid,buyerName:me.name,phone:me.phone,addr:a,seller:p.seller,sellerName:p.sellerName,sellerPhone:p.phone||"",date:new Date().toLocaleDateString("ru-RU")};
    await db("PATCH","products/"+id,{qty:p.qty-q});
    await db("PUT",`buyerOrders/${uid}/${o.id}`,o);
    await db("PUT",`sellerOrders/${p.seller}/${o.id}`,o);
    $("sheet").classList.remove("show");
    await go("me");
    tg.showAlert("Buyurtma qabul qilindi ✅");
    try{tg.sendData(JSON.stringify({items:[{name:o.name,qty:o.qty}],total:o.total,phone:o.phone,addr:o.addr,seller:o.sellerName,buyer:o.buyerName}))}catch(e){}
  }catch(e){tg.showAlert("Xatolik. Qayta urinib ko'ring.")}
}

/* ---- Sotish ---- */
function viewSell(){
  if(me.role!=="fermer")return `<h2>Mahsulot sotish</h2><div class="card"><div class="empty">Sotish faqat sotuvchilar uchun.<br>Rolni "Sotuvchi" ga o'zgartiring.</div><button class="btn" data-act="switchrole">Sotuvchi bo'lish</button></div>`;
  const mine=products.filter(p=>p.seller===uid);
  return `<h2>Mahsulot sotish</h2><div class="card">
  <div class="lbl">Belgi</div><div class="chips" id="emo">${EMO.map(e=>`<button data-act="emo" data-v="${e}" class="${e===selEmo?"on":""}">${e}</button>`).join("")}</div>
  <input id="sn" placeholder="Mahsulot nomi (masalan: Bug'doy)">
  <select id="sc">${CATS.map(c=>`<option>${c}</option>`).join("")}</select>
  <div class="two"><input id="sp" type="number" inputmode="numeric" placeholder="Narxi (so'm)"><select id="su"><option>kg</option><option>dona</option><option>litr</option><option>tonna</option></select></div>
  <input id="sq" type="number" inputmode="decimal" placeholder="Qancha bor (miqdor)">
  <button class="btn" data-act="add">E'lon qo'shish</button></div>
  <h3>Mening e'lonlarim</h3><div class="card">${mine.length?mine.map(p=>`<div class="row"><span class="e">${p.e}</span><div class="t">${esc(p.name)}<small>${p.qty} ${p.unit} qoldi</small></div><div class="p">${fmt(p.price)}<small>1 ${p.unit}</small><button class="btn s g" data-act="edit" data-id="${p.id}">Tahrirlash</button></div></div>`).join(""):'<div class="empty">Hali e\'lon qo\'shmagansiz</div>'}</div>`;
}
async function addProduct(){
  const n=$("sn").value.trim(),pr=+$("sp").value,q=+$("sq").value;
  if(!n||!(pr>0)||!(q>0)){tg.showAlert("Nom, narx va miqdorni kiriting.");return}
  const p={ts:Date.now(),seller:uid,sellerName:me.name,phone:me.phone,region:me.region,e:selEmo,name:n,cat:$("sc").value,price:pr,unit:$("su").value,qty:q};
  try{await db("PUT","products/"+nid(),p);await go();tg.showAlert("E'lon qo'shildi ✅")}catch(e){tg.showAlert("Saqlab bo'lmadi. Qayta urinib ko'ring.")}
}
function openEdit(id){
  const p=products.find(x=>x.id===id);if(!p)return;
  $("panel").innerHTML=`<h3 style="margin-top:0">${p.e} ${esc(p.name)}</h3>
  <div class="lbl">Narxi (so'm / ${p.unit})</div><input id="ep" type="number" inputmode="numeric" value="${p.price}">
  <div class="lbl">Qancha bor (${p.unit})</div><input id="eq" type="number" inputmode="decimal" value="${p.qty}">
  <button class="btn" data-act="saveedit" data-id="${id}">Saqlash</button>
  <button class="btn r" data-act="del" data-id="${id}">E'lonni o'chirish</button>
  <button class="btn g" style="margin-top:8px" data-act="closesheet">Yopish</button>`;
  $("sheet").classList.add("show");
}

/* ---- Profil ---- */
function viewMe(){
  const f=me.role==="fermer",sum=orders.reduce((s,o)=>s+o.total,0);
  return `<h2>Profil</h2><div class="card"><div class="who"><div class="av">${esc(me.name[0]||"?").toUpperCase()}</div><div><div style="font-weight:700;font-size:17px">${esc(me.name)}</div><span class="badge">${f?"🌾 Sotuvchi":"🛒 Xaridor"}</span></div></div>
  <div style="font-size:14px;color:var(--mute);line-height:1.6">📞 ${esc(me.phone)}<br>📍 ${esc(me.region)}<br>🆔 ${esc(uid)}</div></div>
  <div class="stats">${f?`<div><b>${products.filter(p=>p.seller===uid).length}</b><span>Mening e'lonlarim</span></div><div><b>${orders.length}</b><span>Kelgan buyurtmalar</span></div><div style="grid-column:span 2"><b>${fmt(sum)}</b><span>Jami daromad</span></div>`:`<div><b>${orders.length}</b><span>Buyurtmalarim</span></div><div><b>${fmt(sum)}</b><span>Jami xarid</span></div>`}</div>
  <h3>${f?"Kelgan buyurtmalar":"Buyurtmalarim"}</h3><div class="card">${orders.length?orders.map(o=>`<div class="row"><span class="e">${o.e}</span><div class="t">${esc(o.name)} × ${o.qty} ${o.unit}<small>${f?esc(o.buyerName)+" · "+esc(o.phone)+" · "+esc(o.addr):esc(o.sellerName)+(o.sellerPhone?" · "+esc(o.sellerPhone):"")} · ${o.date}</small></div><div class="p">${fmt(o.total)}</div></div>`).join(""):'<div class="empty">Hozircha buyurtma yo\'q</div>'}</div>
  <button class="btn g" data-act="switchrole">Rolni o'zgartirish (${f?"Xaridor":"Sotuvchi"})</button>
  <button class="btn r" style="margin-top:8px" data-act="logout">Hisobni o'chirish</button>`;
}

/* ---- Hodisalar ---- */
document.addEventListener("click",async e=>{
  const n=e.target.closest("#nav button");
  if(n){go(n.dataset.t);return}
  const b=e.target.closest("[data-act]");if(!b)return;
  const a=b.dataset.act,v=b.dataset.v,id=b.dataset.id;
  if(a==="role"){regRole=v;document.querySelectorAll("#roles button").forEach(x=>x.classList.toggle("on",x.dataset.v===v))}
  else if(a==="reg"){
    const nm=$("rn").value.trim(),ph=$("rp").value.trim();
    if(!nm||ph.length<7){tg.showAlert("Ism va telefon raqamni kiriting.");return}
    const u={role:regRole,name:nm,phone:ph,region:$("rr").value};
    try{await db("PUT","users/"+uid,u);me=u;go("home")}catch(x){tg.showAlert("Saqlab bo'lmadi. Qayta urinib ko'ring.")}
  }
  else if(a==="retry")init();
  else if(a==="cat"){cat=v;render()}
  else if(a==="all")go("buy");
  else if(a==="order")openOrder(id);
  else if(a==="confirm")confirmOrder(id);
  else if(a==="closesheet")$("sheet").classList.remove("show");
  else if(a==="emo"){selEmo=v;document.querySelectorAll("#emo button").forEach(x=>x.classList.toggle("on",x.dataset.v===v))}
  else if(a==="add")addProduct();
  else if(a==="edit")openEdit(id);
  else if(a==="saveedit"){
    const pr=+$("ep").value,q=+$("eq").value;
    if(!(pr>0)||q<0){tg.showAlert("Narx va miqdorni to'g'ri kiriting.");return}
    try{await db("PATCH","products/"+id,{price:pr,qty:q});$("sheet").classList.remove("show");go()}catch(x){tg.showAlert("Saqlab bo'lmadi.")}
  }
  else if(a==="del"){try{await db("DELETE","products/"+id);$("sheet").classList.remove("show");go()}catch(x){tg.showAlert("O'chirib bo'lmadi.")}}
  else if(a==="switchrole"){me.role=me.role==="fermer"?"xaridor":"fermer";try{await db("PUT","users/"+uid,me)}catch(x){}go()}
  else if(a==="logout")tg.showConfirm("Hisobingiz va e'lonlaringiz o'chiriladi. Davom etasizmi?",async ok=>{
    if(!ok)return;
    try{for(const p of products.filter(p=>p.seller===uid))await db("DELETE","products/"+p.id);await db("DELETE","users/"+uid)}catch(x){}
    me=null;render();
  });
});

async function init(){
  $("view").innerHTML='<div class="empty">Yuklanmoqda…</div>';
  try{me=await db("GET","users/"+uid);err=false}catch(e){err=true;render();return}
  if(me)await go("home");else render();
}
init();
</script>
</body>
</html>
