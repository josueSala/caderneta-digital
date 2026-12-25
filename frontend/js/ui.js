const UI = {
  toast(message,error=false){const el=document.getElementById("toast");el.textContent=message;el.className="toast"+(error?" error":"");el.style.display="block";setTimeout(()=>el.style.display="none",3200);},
  modal(title,html){document.getElementById("modal-content").innerHTML=`<h2>${title}</h2>${html}`;document.getElementById("modal").classList.remove("hidden");},
  close(){document.getElementById("modal").classList.add("hidden");},
  esc(value){return String(value??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));},
  status(value){const cls=value==="Pendente"?"pending":value==="Em acompanhamento"?"follow":"";return `<span class="pill ${cls}">${this.esc(value)}</span>`;},
  empty(text){return `<div class="empty">${this.esc(text)}</div>`;}
};
document.getElementById("modal-close").addEventListener("click",UI.close);
document.getElementById("modal").addEventListener("click",e=>{if(e.target.id==="modal")UI.close();});
