const G=DATA,X=Object.keys(G).map(Number);const st={lo:35,hi:80,cost:1000,need:0};
const usd=(v)=>(v<0?"−$":"$")+Math.abs(Math.round(v)).toLocaleString("en-US");
const net=(g)=>G[g]-st.cost,ok=(g)=>net(g)>st.need;
const W=640,H=300,L=58,B=250,x=(g)=>L+(g-20)/80*(W-L-20),y=(v)=>130-v/2600*110;
const controls=document.getElementById("controls"),out=document.getElementById("out"),chart=document.getElementById("chart");
function range(label,key,min,max,step,fmt,fix){const r=el("label",{class:"sk-range"},controls);el("span",{},r,label);const i=el("input",{type:"range",min,max,step},r),v=el("b",{},r);i.addEventListener("input",()=>{st[key]=+i.value;fix&&fix();render()});return()=>{i.value=st[key];v.textContent=fmt(st[key])}}
const sync=[range("Lowest gas price","lo",20,100,5,usd,()=>{st.hi=Math.max(st.hi,st.lo)}),range("Highest gas price","hi",20,100,5,usd,()=>{st.lo=Math.min(st.lo,st.hi)}),range("Battery cost","cost",200,2200,100,usd),range("Worth it means more than","need",0,500,100,usd)];
function render(){sync.forEach(f=>f());const inR=X.filter(g=>g>=st.lo&&g<=st.hi),yes=inR.filter(ok),all=yes.length===inR.length,some=yes.length>0;
 const line=X.map(g=>`${x(g)},${y(net(g))}`).join(" ");
 chart.innerHTML=`<rect x="${x(st.lo)-7}" y="14" width="${x(st.hi)-x(st.lo)+14}" height="${B-14}" rx="6" fill="var(--wash)"/>`+[-2000,-1000,0,1000,2000].map(v=>`<line x1="${L}" x2="${W-14}" y1="${y(v)}" y2="${y(v)}" stroke="var(--${v?"grid":"axis"})"/><text x="${L-8}" y="${y(v)+4}" text-anchor="end">${usd(v)}</text>`).join("")+(st.need?`<line x1="${L}" x2="${W-14}" y1="${y(st.need)}" y2="${y(st.need)}" stroke="var(--text-secondary)" stroke-dasharray="5 4"/>`:"")+[20,40,60,80,100].map(g=>`<text x="${x(g)}" y="${B+20}" text-anchor="middle">$${g}</text>`).join("")+`<text x="${(L+W)/2}" y="${B+42}" text-anchor="middle">Gas price (per MWh)</text><polyline points="${line}" fill="none" stroke="var(--text-secondary)" stroke-width="1.5"/>`+X.map(g=>{const a=inR.includes(g);return `<circle cx="${x(g)}" cy="${y(net(g))}" r="${a?6.5:3.5}" fill="${ok(g)?"var(--series-1)":"var(--surface-1)"}" stroke="${ok(g)?"var(--series-1)":"var(--text-primary)"}" stroke-width="2" opacity="${a?1:.45}"><title>Gas ${usd(g)}: ${usd(net(g))}</title></circle>`}).join("");
 out.replaceChildren();const row=(t,v,why)=>{const r=el("div",{class:"sk-row"},out);el("span",{},r,t);r.appendChild(chip(v));if(why)el("small",{},r,why)};
 const no=inR.filter(g=>!ok(g));
 row("For all gas prices you allow, the battery is worth it",all,all?null:`At ${usd(no[no.length-1])} it is not: ${usd(net(no[no.length-1]))}.`);
 row("There exists at least one gas price you allow where it is worth it",some,some?`At ${usd(yes[yes.length-1])}: ${usd(net(yes[yes.length-1]))}.`:null);
 const f=X.find(ok);document.getElementById("verdict").textContent=all?"Settled: worth it at every price you allow. You do not need to know which price will happen.":!some?"Settled: not worth it at any price you allow. You do not need to know which price will happen.":"Not settled. The answer depends on which price happens.";
 document.getElementById("help").textContent=!all&&some?`What would settle it: evidence that gas will stay at ${usd(f)} or more, or at ${usd(f-5)} or less.`:"Change what you allow, what the battery costs, or what “worth it” means. Does the answer hold?"}
render();
