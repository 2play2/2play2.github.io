(() => {
  "use strict";
  const dataElement = document.getElementById("p300-data");
  if (!dataElement) return;
  const d = JSON.parse(dataElement.textContent);
  const speller = document.querySelector("[data-speller]");
  const cells = Array.from(speller.querySelectorAll("[data-cell]"));
  const group = speller.querySelector("#p300-group");
  let attended = 6;
  function updateSpeller() {
    const row = group.value[0] === "r";
    const index = Number(group.value.slice(1));
    const includes = n => (row ? Math.floor(n / 6) : n % 6) === index;
    cells.forEach((cell, i) => {
      cell.classList.toggle("is-highlighted", includes(i));
      cell.classList.toggle("is-attended", i === attended);
      cell.setAttribute("aria-pressed", String(i === attended));
    });
    const target = includes(attended);
    speller.querySelector("[data-speller-status]").textContent = target ? "Target" : "Non-target";
    speller.querySelector("[data-speller-description]").textContent = "The highlighted " + (row ? "row" : "column") + (target ? " contains " : " does not contain ") + cells[attended].textContent + ", your attended character.";
  }
  cells.forEach((cell, i) => cell.addEventListener("click", () => { attended = i; updateSpeller(); }));
  group.addEventListener("change", updateSpeller);
  updateSpeller();

  function chart(svg, cfg) {
    const width = Math.max(320, Math.min(680, svg.clientWidth || 680)), height = 300;
    const left = 51, right = width - 17, top = 30, bottom = height - 48;
    svg.setAttribute("viewBox", "0 0 " + width + " " + height);
    const x = v => left + (v-cfg.xmin)/(cfg.xmax-cfg.xmin)*(right-left);
    const y = v => bottom - (v-cfg.ymin)/(cfg.ymax-cfg.ymin)*(bottom-top);
    const esc = v => String(v).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
    const line = (x1,y1,x2,y2,cl) => '<line class="'+cl+'" x1="'+x1+'" y1="'+y1+'" x2="'+x2+'" y2="'+y2+'"/>';
    const txt = (xx,yy,t,anchor="middle") => '<text x="'+xx+'" y="'+yy+'" text-anchor="'+anchor+'">'+esc(t)+'</text>';
    let html = '<title>'+esc(cfg.title)+'</title>';
    if (cfg.shade) html += '<rect class="p300-chart-shade" x="'+x(cfg.shade[0])+'" y="'+top+'" width="'+(x(cfg.shade[1])-x(cfg.shade[0]))+'" height="'+(bottom-top)+'"/>';
    cfg.yticks.forEach(v => { html += line(left,y(v),right,y(v),"p300-gridline")+txt(left-8,y(v)+4,cfg.yfmt(v),"end"); });
    cfg.xticks.forEach(v => { html += line(x(v),top,x(v),bottom,"p300-gridline")+txt(x(v),bottom+20,cfg.xfmt(v)); });
    if (cfg.flash) html += line(x(0),top,x(0),bottom,"p300-flash-line");
    if (cfg.ymin < 0 && cfg.ymax > 0 && !cfg.log) html += line(left,y(0),right,y(0),"p300-zero-line");
    html += line(left,bottom,right,bottom,"p300-axis")+line(left,top,left,bottom,"p300-axis");
    html += txt(left,15,cfg.ylabel,"start")+txt((left+right)/2,height-10,cfg.xlabel);
    cfg.series.forEach(s => {
      const pts=cfg.xs.map((v,i)=>x(v).toFixed(2)+","+y(s.values[i]).toFixed(2)).join(" ");
      html += '<polyline class="'+s.cls+'" points="'+pts+'"/>';
      if(cfg.points) html += cfg.xs.map((v,i)=>'<circle class="'+s.cls+' p300-point" cx="'+x(v)+'" cy="'+y(s.values[i])+'" r="2.6"/>').join("");
    });
    svg.innerHTML=html;
    svg.setAttribute("aria-label",cfg.title);
  }
  const erp = document.querySelector("[data-erp]");
  function plotERP() {
    const i=Number(erp.querySelector("[data-erp-channel]").value);
    const count=erp.querySelector("[data-erp-count]").value;
    const mode=erp.querySelector("[data-erp-mode]").value;
    const a=d.averages[count], t=a.target[i], n=a.non_target[i];
    const diff=t.map((v,j)=>v-n[j]);
    const series=mode==="difference" ? [{cls:"p300-difference-line",values:diff}] : [{cls:"p300-other-line",values:n},{cls:"p300-target-line",values:t}];
    const magnitude=Math.max(1,...series.flatMap(s=>s.values.map(Math.abs)));
    const step=Math.max(0.5,Math.ceil(magnitude/2*2)/2);
    const max=step*2;
    chart(erp.querySelector("[data-erp-chart]"),{title:d.channels[i]+" EEG "+(mode==="difference"?"target minus non-target":"class average"),xs:d.times_ms,xmin:-200,xmax:800,ymin:-max,ymax:max,xticks:[-200,0,200,400,600,800],yticks:[-max,-step,0,step,max],xfmt:v=>v,yfmt:v=>Number(v.toFixed(1)),xlabel:"Time relative to flash (ms)",ylabel:"Amplitude (µV)",shade:[300,600],flash:true,series});
    erp.querySelector("[data-erp-legend]").innerHTML=mode==="difference" ? '<span><i class="p300-difference-key"></i>Target − non-target</span>' : '<span><i class="p300-target-key"></i>Target</span><span><i class="p300-other-key"></i>Non-target</span>';
    const window=diff.filter((_,j)=>d.times_ms[j]>=300 && d.times_ms[j]<=600);
    const mean=window.reduce((s,v)=>s+v,0)/window.length;
    erp.querySelector("[data-erp-note]").textContent = a.target_count.toLocaleString()+" target and "+a.non_target_count.toLocaleString()+" non-target epochs · "+d.channels[i]+" · 300–600 ms mean difference: "+mean.toFixed(3)+" µV";
  }
  const psd=document.querySelector("[data-psd]");
  function plotPSD() {
    const i=Number(psd.querySelector("[data-psd-channel]").value), length=psd.querySelector("[data-psd-length]").value;
    const a=d.spectra[length], log=v=>Math.log10(Math.max(v,1e-8));
    const t=a.target[i].map(log), n=a.non_target[i].map(log);
    const ymin=Math.floor(Math.min(...t,...n)), ymax=Math.max(ymin+1,Math.ceil(Math.max(...t,...n)));
    let ticks=[];for(let j=ymin;j<=ymax;j++) ticks.push(j);
    chart(psd.querySelector("[data-psd-chart]"),{title:d.channels[i]+" Welch power spectral density, "+length+" samples per segment",xs:a.frequencies,xmin:0,xmax:20,ymin,ymax,xticks:[0,5,10,15,20],yticks:ticks,xfmt:v=>v,yfmt:v=>Number(Math.pow(10,v).toPrecision(1)).toString(),xlabel:"Frequency (Hz)",ylabel:"PSD (µV²/Hz), log scale",log:true,points:true,series:[{cls:"p300-other-line",values:n},{cls:"p300-target-line",values:t}]});
    psd.querySelector("[data-psd-note]").textContent=length+" samples · "+a.spacing.toFixed(2)+" Hz frequency spacing · "+a.segments+" Welch segment"+(a.segments===1?"":"s")+" per epoch";
  }
  erp.querySelectorAll("select").forEach(el=>el.addEventListener("change",plotERP));
  psd.querySelectorAll("select").forEach(el=>el.addEventListener("change",plotPSD));
  plotERP();plotPSD();
  if ("ResizeObserver" in window) {
    let last=0;const observer=new ResizeObserver(entries=>{const width=entries[0].contentRect.width;if(Math.abs(width-last)>2){last=width;plotERP();plotPSD();}});
    observer.observe(erp);
  }
})();
