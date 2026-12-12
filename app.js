const screens = ["main","selector","garage","gameplay"];
function showScreen(name){
  const target = name==="main"?"main":name;
  document.querySelectorAll(".screen").forEach(s=>s.classList.remove("active"));
  const el=document.getElementById("screen-"+target);
  if(el) el.classList.add("active");
  document.querySelectorAll(".bottom-nav button").forEach(b=>b.classList.toggle("active",b.dataset.go===name));
}
document.querySelectorAll("[data-go]").forEach(b=>b.addEventListener("click",()=>showScreen(b.dataset.go)));
document.querySelectorAll(".paint").forEach(b=>b.addEventListener("click",()=>{
  document.querySelectorAll(".paint").forEach(x=>x.classList.remove("active"));
  b.classList.add("active");
  const car=document.querySelector(".garage-car .car-body");
  if(car) car.style.background=`linear-gradient(180deg, color-mix(in srgb, ${getComputedStyle(b).getPropertyValue("--sw")} 68%, white), ${getComputedStyle(b).getPropertyValue("--sw")} 28%, #091a31)`;
}));
const items=[
 ["trail_classic.png","CLÁSICO"],["trail_cyan.png","CIAN"],["trail_blue.png","AZUL"],["trail_green.png","VERDE"],
 ["trail_purple_pink.png","PÚRPURA"],["trail_yellow.png","AMARILLO"],["trail_orange.png","NARANJA"],["trail_red.png","ROJO"],
 ["trail_white.png","BLANCO"],["trail_patterned_chain.png","CADENA"],["no_topper.png","SIN ADORNO"],["halo.png","HALO"],
 ["crown.png","CORONA"],["ghost.png","FANTASMA"],["birthday_cake.png","PASTEL"],["cap_hat.png","GORRA"]
];
const grid=document.getElementById("itemGrid");
items.forEach((it,i)=>{
 const tile=document.createElement("button");tile.className="item-tile"+(i===0?" selected":"");
 const image=document.createElement("img");image.src="/assets/inventory/"+it[0];image.alt=it[1];
 const dot=document.createElement("i");dot.className="new-dot";
 tile.append(image,dot);
 if(i===0){const check=document.createElement("img");check.className="equipped";check.src="/assets/svg/tabs/checkmark_equipped.svg";tile.append(check)}
 tile.addEventListener("click",()=>{
   document.querySelectorAll(".item-tile").forEach(x=>x.classList.remove("selected"));
   tile.classList.add("selected");
   document.querySelector(".item-info h2").textContent=it[1];
   document.querySelector(".item-info .item-preview img").src="/assets/inventory/"+it[0];
 });
 grid.append(tile);
});
document.querySelectorAll(".category-tabs button").forEach(btn=>btn.addEventListener("click",()=>{
 document.querySelectorAll(".category-tabs button").forEach(x=>x.classList.remove("active"));
 btn.classList.add("active");
 const title=btn.textContent.trim().split(/\s+/).slice(1).join(" ")||btn.textContent.trim();
 document.querySelector(".inventory-heading h2").textContent=title;
}));
document.addEventListener("keydown",e=>{
 if(e.key==="Escape"||e.key==="1")showScreen("main");
 if(e.key==="2")showScreen("selector");
 if(e.key==="3")showScreen("garage");
 if(e.key==="4")showScreen("gameplay");
});
showScreen("main");
