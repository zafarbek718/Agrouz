# Agrouz
..<!DOCTYPE html>
<html lang="uz">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Do'kon</title>
<script src="https://telegram.org/js/telegram-web-app.js"></script>
<style>
:root{--bg:#f2f5f3;--card:#fff;--ink:#14231d;--mute:#6b7a73;--line:#dfe6e2;--accent:#0f7a5c;--accent-ink:#fff;--sale:#e4572e}
:root[data-theme="dark"]{--bg:#0f1713;--card:#18231d;--ink:#eef4f0;--mute:#8fa097;--line:#27352d;--accent:#2fbf8f;--accent-ink:#06150e;--sale:#ff8a63}
*{box-sizing:border-box;margin:0}
body{font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--ink);padding-bottom:96px}
header{position:sticky;top:0;background:var(--bg);padding:14px 14px 8px;z-index:5}
h1{font-size:22px;font-weight:700;margin-bottom:10px}
.cats{display:flex;gap:8px;overflow-x:auto;padding-bottom:6px;scrollbar-width:none}
.cats button{flex:none;border:1px solid var(--line);background:var(--card);color:var(--ink);padding:8px 14px;border-radius:20px;font-size:14px}
.cats button.on{background:var(--accent);color:var(--accent-ink);border-color:var(--accent)}
.grid{display:grid;grid-template-columns:repeat(2,1fr);gap:10px;padding:6px 14px}
.card{background:var(--card);border-radius:14px;padding:12px;display:flex;flex-direction:column;border:1px solid var(--line)}
.pic{font-size:54px;text-align:center;padding:10px 0;position:relative}
.tag{position:absolute;top:0;left:0;background:var(--sale);color:#fff;font-size:11px;padding:2px 7px;border-radius:8px}
.name{font-size:15px;font-weight:600}
.unit{font-size:12px;color:var(--mute);margin-bottom:8px}
.price{font-size:16px;font-weight:700;margin-top:auto}
.old{font-size:12px;color:var(--mute);text-decoration:line-through;margin-left:6px;font-weight:400}
.add{margin-top:8px;border:0;background:var(--accent);color:var(--accent-ink);padding:10px;border-radius:10px;font-size:14px;font-weight:600}
.qty{margin-top:8px;display:flex;align-items:center;justify-content:space-between;background:var(--bg);border-radius:10px}
.qty button{border:0;background:none;color:var(--ink);font-size:20px;width:44px;height:38px}
.qty span{font-weight:700}
.bar{position:fixed;left:0;right:0;bottom:0;padding:10px 14px calc(10px + env(safe-area-inset-bottom,0px));background:var(--bg);border-top:1px solid var(--line);display:none}
.bar.show{display:block}
.bar button{width:100%;border:0;background:var(--accent);color:var(--accent-ink);padding:14px;border-radius:12px;font-size:16px;font-weight:700}
.sheet{position:fixed;inset:0;background:rgba(0,0,0,.45);display:none;align-items:flex-end;z-index:10}
.sheet.show{display:flex}
.panel{background:var(--bg);width:100%;max-height:85vh;overflow:auto;border-radius:18px 18px 0 0;padding:16px 14px calc(16px + env(safe-area-inset-bottom,0px))}
.row{display:flex;align-items:center;gap:10px;padding:10px 0;border-bottom:1px solid var(--line)}
.row .e{font-size:28px}
.row .t{flex:1;font-size:14px}
.row .t small{display:block;color:var(--mute)}
.total{display:flex;justify-content:space-between;font-size:18px;font-weight:700;padding:14px 0}
input{width:100%;padding:12px;border-radius:10px;border:1px solid var(--line);background:var(--card);color:var(--ink);font-size:15px;margin-bottom:8px}
.ghost{border:0;background:none;color:var(--mute);width:100%;padding:10px;font-size:14px}
.empty{text-align:center;color:var(--mute);padding:30px 0}
</style>
</head>
<body>
<header>
  <h1 id="shopName">Mening do'konim</h1>
  <div class="cats" id="cats"></div>
</header>
<div class="grid" id="grid"></div>
<div class="bar" id="bar"><button id="openCart"></button></div>

<div class="sheet" id="sheet">
  <div class="panel">
    <h2 style="font-size:19px;margin-bottom:4px">Savat</h2>
    <div id="items"></div>
    <div class="total"><span>Jami</span><span id="sum"></span></div>
    <input id="phone" type="tel" placeholder="Telefon raqamingiz">
    <input id="addr" placeholder="Manzil">
    <button class="add" style="width:100%;padding:14px;font-size:16px" id="order">Buyurtma berish</button>
    <button class="ghost" id="close">Yopish</button>
  </div>
</div>

<script>
// ====== SHU YERNI O'ZGARTIRING ======
const SHOP_NAME = "Mening do'konim";
const PRODUCTS = [
  {id:1, cat:"Mevalar", name:"Olma", unit:"1 kg", price:18000, old:22000, e:"🍎"},
  {id:2, cat:"Mevalar", name:"Banan", unit:"1 kg", price:24000, e:"🍌"},
  {id:3, cat:"Mevalar", name:"Uzum", unit:"1 kg", price:32000, e:"🍇"},
  {id:4, cat:"Sabzavot", name:"Pomidor", unit:"1 kg", price:15000, e:"🍅"},
  {id:5, cat:"Sabzavot", name:"Sabzi", unit:"1 kg", price:6000, e:"🥕"},
  {id:6, cat:"Sabzavot", name:"Kartoshka", unit:"1 kg", price:7000, e:"🥔"},
  {id:7, cat:"Ichimlik", name:"Sut", unit:"1 litr", price:12000, e:"🥛"},
  {id:8, cat:"Ichimlik", name:"Apelsin sharbati", unit:"1 litr", price:20000, old:25000, e:"🧃"},
  {id:9, cat:"Non", name:"Non", unit:"1 dona", price:4000, e:"🍞"},
  {id:10, cat:"Non", name:"Kruassan", unit:"1 dona", price:9000, e:"🥐"}
];
// ====================================

const tg = window.Telegram.WebApp;
tg.ready(); tg.expand();
document.documentElement.dataset.theme = tg.colorScheme === "dark" ? "dark" : "light";
document.getElementById("shopName").textContent = SHOP_NAME;
document.title = SHOP_NAME;

const fmt = n => n.toLocaleString("ru-RU") + " so'm";
const cart = {}; // id -> soni
let cat = "Hammasi";
const $ = id => document.getElementById(id);

function renderCats(){
  const list = ["Hammasi", ...new Set(PRODUCTS.map(p => p.cat))];
  $("cats").innerHTML = list.map(c => `<button class="${c===cat?"on":""}" data-c="${c}">${c}</button>`).join("");
}
function renderGrid(){
  const list = PRODUCTS.filter(p => cat==="Hammasi" || p.cat===cat);
  $("grid").innerHTML = list.map(p => {
    const q = cart[p.id] || 0;
    const ctrl = q
      ? `<div class="qty"><button data-d="-1" data-id="${p.id}">−</button><span>${q}</span><button data-d="1" data-id="${p.id}">+</button></div>`
      : `<button class="add" data-d="1" data-id="${p.id}">Savatga</button>`;
    return `<div class="card"><div class="pic">${p.old?'<span class="tag">Chegirma</span>':""}${p.e}</div>
      <div class="name">${p.name}</div><div class="unit">${p.unit}</div>
      <div class="price">${fmt(p.price)}${p.old?`<span class="old">${fmt(p.old)}</span>`:""}</div>${ctrl}</div>`;
  }).join("");
}
function totals(){
  let n=0,s=0;
  for(const id in cart){ const p=PRODUCTS.find(x=>x.id==id); n+=cart[id]; s+=cart[id]*p.price; }
  return {n,s};
}
function renderBar(){
  const {n,s} = totals();
  $("bar").classList.toggle("show", n>0);
  $("openCart").textContent = `Savat · ${n} ta · ${fmt(s)}`;
}
function renderCart(){
  const ids = Object.keys(cart);
  $("items").innerHTML = ids.length ? ids.map(id => {
    const p = PRODUCTS.find(x=>x.id==id);
    return `<div class="row"><span class="e">${p.e}</span><div class="t">${p.name}<small>${fmt(p.price)} × ${cart[id]}</small></div>
      <div class="qty" style="margin:0;width:112px"><button data-d="-1" data-id="${id}">−</button><span>${cart[id]}</span><button data-d="1" data-id="${id}">+</button></div></div>`;
  }).join("") : `<div class="empty">Savat bo'sh</div>`;
  $("sum").textContent = fmt(totals().s);
}
function change(id,d){
  cart[id] = (cart[id]||0) + d;
  if(cart[id] <= 0) delete cart[id];
  renderGrid(); renderBar();
  if($("sheet").classList.contains("show")){
    renderCart();
    if(!Object.keys(cart).length) $("sheet").classList.remove("show");
  }
}
document.addEventListener("click", e => {
  const b = e.target.closest("button"); if(!b) return;
  if(b.dataset.c){ cat = b.dataset.c; renderCats(); renderGrid(); }
  else if(b.dataset.id){ tg.HapticFeedback?.selectionChanged(); change(b.dataset.id, +b.dataset.d); }
});
$("openCart").onclick = () => { renderCart(); $("sheet").classList.add("show"); };
$("close").onclick = () => $("sheet").classList.remove("show");
$("order").onclick = () => {
  const phone = $("phone").value.trim(), addr = $("addr").value.trim();
  if(!phone || !addr){ tg.showAlert("Telefon raqam va manzilni kiriting."); return; }
  const items = Object.keys(cart).map(id => {
    const p = PRODUCTS.find(x=>x.id==id);
    return {id:p.id, name:p.name, qty:cart[id], price:p.price};
  });
  tg.sendData(JSON.stringify({items, total:totals().s, phone, addr}));
};
renderCats(); renderGrid(); renderBar();
</script>
</body>
</html>
