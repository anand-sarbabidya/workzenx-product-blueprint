'use strict';
const SYSTEMS = {
  workforce:{name:'Workforce Management',modules:[
    {id:'attendance', name:'Attendance Management', subs:[['clock','Clock-in / Clock-out'],['timesheet','Timesheet & correction'],['attendance-report','Attendance reports'],['overtime','Overtime tracking']]},
    {id:'schedule',name:'Workforce Scheduling',subs:[['shifts','Shift planning'],['roster','Roster & availability']]},
    {id:'hr',name:'HR Management',subs:[['directory','Employee directory'],['onboarding','Onboarding & offboarding']]},
    {id:'payroll',name:'Payroll Management',subs:[['payrun','Payroll calculation'],['payslip','Payslip']]}
  ]},
  restaurantOps:{name:'Restaurant Management',modules:[
    {id:'orders',name:'Order Management',subs:[['order-capture','Order capture'],['menu','Menu management']]},
    {id:'pos',name:'POS',subs:[['checkout','Sales checkout'],['receipt','Sales receipt']]},
    {id:'kitchen',name:'Kitchen Operations',subs:[['kitchen-ticket','Kitchen tickets'],['kitchen-status','Preparation status']]}
  ]},
  inventory:{name:'Inventory & Procurement',modules:[
    {id:'stock',name:'Inventory Management',subs:[['stock-register','Stock register'],['stock-movement','Stock movement'],['reorder','Reorder alert']]}
  ]},
  hotelOps:{name:'Hotel Management',modules:[
    {id:'rooms',name:'Room Management',subs:[['room-register','Room register'],['room-status','Room status']]},
    {id:'reservation',name:'Reservation Management',subs:[['bookings','Booking creation'],['availability','Availability search']]},
    {id:'housekeeping',name:'Housekeeping',subs:[['cleaning','Cleaning tasks'],['inspection','Room inspection']]},
    {id:'frontdesk',name:'Front Desk',subs:[['checkin','Guest check-in'],['checkout-guest','Guest check-out']]}
  ]},
  work:{name:'Project & Task Management',modules:[
    {id:'project',name:'Project Management',subs:[['project-plan','Project planning'],['milestone','Milestones & progress']]},
    {id:'task',name:'Task Management',subs:[['task-assign','Task assignment'],['task-status','Task status'],['task-approval','Task approval']]},
    {id:'workflow',name:'Workflow Management',subs:[['workflow-template','Workflow templates'],['workflow-approval','Approval steps']]}
  ]}
};
const CONFIGS={
  restaurant:{name:'Restaurant Unit',systems:[['restaurantOps',['orders','pos','kitchen']],['inventory',['stock']],['workforce',['attendance','schedule']]],defaults:['order-capture','menu','checkout','receipt','kitchen-ticket','stock-register','clock','shifts']},
  hotel:{name:'Hotel Unit',systems:[['hotelOps',['rooms','reservation','housekeeping','frontdesk']],['workforce',['attendance','schedule','payroll']]],defaults:['room-register','room-status','bookings','availability','cleaning','checkin','clock','shifts']},
  software:{name:'Software Company Unit',systems:[['work',['project','task','workflow']],['workforce',['hr','attendance','payroll']]],defaults:['project-plan','milestone','task-assign','task-status','workflow-template','directory','clock','payrun']},
  attendance:{name:'Attendance-only Customer',systems:[['workforce',['attendance']]],defaults:['clock','timesheet','attendance-report']}
};
const DEPS={'checkout':['order-capture'],'receipt':['checkout'],'kitchen-ticket':['order-capture'],'kitchen-status':['kitchen-ticket'],'stock-movement':['stock-register'],'reorder':['stock-register'],'room-status':['room-register'],'bookings':['room-register'],'availability':['room-register'],'cleaning':['room-register'],'inspection':['cleaning'],'checkin':['bookings'],'checkout-guest':['checkin'],'overtime':['clock'],'timesheet':['clock'],'attendance-report':['clock'],'roster':['shifts'],'payslip':['payrun'],'milestone':['project-plan'],'task-status':['task-assign'],'task-approval':['task-assign'],'workflow-approval':['workflow-template']};
const allSub=Object.values(SYSTEMS).flatMap(s=>s.modules.flatMap(m=>m.subs));
const names=Object.fromEntries(allSub);
const selections=Object.fromEntries(Object.entries(CONFIGS).map(([k,v])=>[k,new Set(v.defaults)]));
let active='restaurant';
function resolve(explicit){
  const enabled=new Set(explicit),required=new Set();
  function add(k){for(const dep of DEPS[k]||[]){required.add(dep);if(!enabled.has(dep)){enabled.add(dep);add(dep);}}}
  for(const k of explicit)add(k);
  return {enabled,required};
}
function modulesFor(key){
  return CONFIGS[key].systems.map(([system,list])=>({name:SYSTEMS[system].name,modules:SYSTEMS[system].modules.filter(m=>list.includes(m.id))}));
}
function escapeHtml(s){return String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));}
const $=id=>document.getElementById(id);
function render(){
  const config=CONFIGS[active],data=modulesFor(active),explicit=selections[active],{enabled,required}=resolve(explicit);
  const currentFocus=document.activeElement?.id;
  $('selection-context').textContent=config.name+' · সিস্টেম অনুযায়ী নির্বাচন';
  $('preview-name').textContent=config.name;
  $('preview-context').textContent='নির্বাচিত ফাংশন অনুযায়ী workspace';
  $('builder-panel').setAttribute('aria-labelledby','tab-'+active);
  const html=[];const selected=[];let modules=0,subs=0;
  data.forEach((system,i)=>{
    const activeModules=system.modules.filter(m=>m.subs.some(([k])=>enabled.has(k)));
    const systemSubs=system.modules.flatMap(m=>m.subs), systemFull=systemSubs.every(([k])=>enabled.has(k)), systemAny=systemSubs.some(([k])=>enabled.has(k)), systemLocked=systemSubs.every(([k])=>required.has(k));
    html.push('<div class="system"><div class="system-head"><label class="checkline"><input id="system-'+i+'" type="checkbox" data-system="'+i+'" '+(systemFull?'checked ':'')+(systemAny&&!systemFull?'data-partial="true" ':'')+(systemLocked?'disabled ':'')+'><span>'+escapeHtml(system.name)+'</span></label><small>'+activeModules.length+'/'+system.modules.length+'</small></div>');
    for(const m of system.modules){
      const any=m.subs.some(([k])=>enabled.has(k));const full=m.subs.every(([k])=>enabled.has(k));const allLocked=m.subs.every(([k])=>required.has(k));const checkedCount=m.subs.filter(([k])=>enabled.has(k)).length;
      html.push('<div class="module"><label class="checkline"><input id="mod-'+m.id+'" type="checkbox" data-module="'+m.id+'" '+(full?'checked ':'')+(any&&!full?'data-partial="true" ':'')+(allLocked?'disabled ':'')+'><span><strong>'+escapeHtml(m.name)+'</strong> <span class="tiny muted">('+checkedCount+'/'+m.subs.length+')</span></span></label><div class="sublist">');
      for(const [k,n] of m.subs)html.push('<label class="checkline"><input id="sub-'+k+'" type="checkbox" data-sub="'+k+'" '+(enabled.has(k)?'checked ':'')+(required.has(k)?'disabled ':'')+'><span>'+escapeHtml(n)+(required.has(k)?'<span class="required-label" title="নির্বাচিত অন্য ফাংশনের জন্য আবশ্যিক">Dependency</span>':'')+'</span></label>');
      html.push('</div></div>');
    }html.push('</div>');
    if(activeModules.length){selected.push('<div class="preview-section"><h4>'+escapeHtml(system.name)+'</h4>');for(const m of activeModules){const list=m.subs.filter(([k])=>enabled.has(k));modules++;subs+=list.length;selected.push('<div class="preview-module"><div class="strong">'+escapeHtml(m.name)+'</div><p>'+list.map(([k,n])=>escapeHtml(n)+(required.has(k)?' <span class="required-label">Required</span>':'')).join(' · ')+'</p></div>');}selected.push('</div>');}
  });
  $('choices').innerHTML=html.join('');
  for(const input of $('choices').querySelectorAll('[data-partial]'))input.indeterminate=true;
  const minEmployee=data.some(s=>s.name==='Workforce Management'&&s.modules.some(m=>m.subs.some(([k])=>enabled.has(k))));
  $('preview-content').innerHTML='<div class="preview-title"><span class="green-dot"></span><span>'+ (modules?'প্রস্তাবিত সক্রিয় সল্যুশন':'কোনো মডিউল নির্বাচিত নয়')+'</span><span class="count">'+modules+' Module · '+subs+' Submodule</span></div>'+(selected.length?selected.join(''):'<div class="empty">বাঁ পাশ থেকে প্রয়োজনীয় ফাংশন বেছে নিন।</div>')+'<div class="foundation"><h4>✓ Shared Platform Services</h4><p>Identity &amp; RBAC · Workflow Runtime · Notifications · Audit · Reporting'+(minEmployee?' · Minimum employee records':'')+'</p><p style="margin-top:5px">নির্বাচিত সল্যুশনের জন্য প্রযোজ্য আবশ্যিক সেবা বজায় থাকবে।</p></div>';
  if(currentFocus&&document.getElementById(currentFocus))document.getElementById(currentFocus).focus({preventScroll:true});
}
$('choices').addEventListener('change',e=>{
  const target=e.target,explicit=selections[active];
  if(target.dataset.sub){const k=target.dataset.sub;target.checked?explicit.add(k):explicit.delete(k);}
  if(target.dataset.system!==undefined){const system=modulesFor(active)[Number(target.dataset.system)];if(system)for(const [k] of system.modules.flatMap(m=>m.subs))target.checked?explicit.add(k):explicit.delete(k);}
  if(target.dataset.module){const m=modulesFor(active).flatMap(s=>s.modules).find(m=>m.id===target.dataset.module);if(m)for(const [k] of m.subs)target.checked?explicit.add(k):explicit.delete(k);}
  render();
});
function selectBusiness(k){if(!CONFIGS[k])return;active=k;document.querySelectorAll('[data-business]').forEach(b=>{b.setAttribute('aria-selected',String(b.dataset.business===active));b.tabIndex=b.dataset.business===active?0:-1;});render();}
document.querySelectorAll('[data-business]').forEach(b=>b.addEventListener('click',()=>selectBusiness(b.dataset.business)));
document.querySelector('.tabs').addEventListener('keydown',e=>{const buttons=[...document.querySelectorAll('[data-business]')];const idx=buttons.indexOf(document.activeElement);if(idx<0)return;let next;if(e.key==='ArrowRight')next=(idx+1)%buttons.length;else if(e.key==='ArrowLeft')next=(idx+buttons.length-1)%buttons.length;else if(e.key==='Home')next=0;else if(e.key==='End')next=buttons.length-1;else return;e.preventDefault();buttons[next].focus();selectBusiness(buttons[next].dataset.business);});
$('reset-builder').addEventListener('click',()=>{selections[active]=new Set(CONFIGS[active].defaults);render();});
const bengali=n=>String(n).replace(/[0-9]/g,c=>'০১২৩৪৫৬৭৮৯'[+c]);
const checks=[...document.querySelectorAll('#decisions input')];
function review(){const n=checks.filter(x=>x.checked).length;$('decision-status').textContent=bengali(n)+' / ৫ আলোচ্য বিষয় চিহ্নিত';$('copy-status').textContent='';}
checks.forEach(x=>x.addEventListener('change',review));
$('copy-review').addEventListener('click',async()=>{
  const value='workzenX — Management review (draft; not a formal approval)\n'+checks.map(c=>(c.checked?'[x] ':'[ ] ')+c.parentElement.textContent.trim()).join('\n');
  try{if(navigator.clipboard&&window.isSecureContext){await navigator.clipboard.writeText(value);}else{const box=document.createElement('textarea');box.value=value;box.style.position='fixed';box.style.left='-9999px';document.body.append(box);box.select();const ok=document.execCommand('copy');box.remove();if(!ok)throw Error('copy');}$('copy-status').textContent='Summary কপি হয়েছে।';}catch{const old=$('manual-copy');if(old)old.remove();const box=document.createElement('textarea');box.id='manual-copy';box.value=value;box.style.cssText='width:100%;min-height:150px;margin-top:10px';$('copy-status').textContent='স্বয়ংক্রিয়ভাবে কপি করা যায়নি। নিচের লেখা কপি করুন।';$('copy-status').parentElement.after(box);box.focus();box.select();}
});
selectBusiness('restaurant');
