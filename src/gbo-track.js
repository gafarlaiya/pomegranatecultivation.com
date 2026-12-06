/* Gujarat Bio niche-site tracking: one event model for GA4 (via GTM Google tag) and Meta pixel.
   Config per site: window.GBO_CFG = {pixel:'<meta pixel id>', consentKey:'mm_consent', capi:'' } */
(function(){
var C=window.GBO_CFG||{},dl=window.dataLayer=window.dataLayer||[],ls=null;
try{ls=window.localStorage}catch(e){}
function g(k){try{return ls&&ls.getItem(k)}catch(e){return null}}
function s(k,v){try{ls&&ls.setItem(k,v)}catch(e){}}
function gt(){dl.push(arguments)}
var q=location.search;
if(/[?&]internal=1/.test(q))s('gbo_internal','1');
if(/[?&]internal=0/.test(q)){try{ls.removeItem('gbo_internal')}catch(e){}}
var internal=!!g('gbo_internal');
var fm=q.match(/[?&]fbclid=([^&#]+)/);if(fm&&!g('gbo_fbc'))s('gbo_fbc','fb.1.'+Date.now()+'.'+fm[1]);
var vid=g('gbo_vid');if(!vid){vid='v.'+Date.now().toString(36)+'.'+Math.random().toString(36).slice(2,10);s('gbo_vid',vid)}
function ck(k){var m=document.cookie.match('(?:^|; )'+k+'=([^;]*)');return m?decodeURIComponent(m[1]):''}
function consent(){var c=g(C.consentKey||'mm_consent');if(c==='yes')return true;if(c)return false;
  try{return!/^Europe\//.test(Intl.DateTimeFormat().resolvedOptions().timeZone)}catch(e){return true}}
function uid(p){return p+'.'+Date.now().toString(36)+Math.random().toString(36).slice(2,7)}
if(internal)gt('set',{traffic_type:'internal'});
function px(){
  if(window.fbq||!C.pixel||internal||!consent()){if(!window.fbq)window.fbq=function(){};return}
  !function(f,b,e,u,n,t,s){n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=u;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
  fbq('init',C.pixel,{external_id:vid,country:'in'});
  var r=uid('pv');fbq('track','PageView',{},{eventID:r});capi('PageView',r,'');
}
function capi(n,id,ch){
  if(!C.capi||internal||!consent())return;
  try{var j=JSON.stringify({event_name:n,event_id:id,channel:ch||'',vid:vid,fbp:ck('_fbp'),fbc:ck('_fbc')||g('gbo_fbc')||'',path:location.pathname});
    if(navigator.sendBeacon)navigator.sendBeacon(C.capi,new Blob([j],{type:'application/json'}));
    else fetch(C.capi,{method:'POST',keepalive:true,headers:{'Content-Type':'application/json'},body:j})}catch(e){}
}
var last={k:'',t:0};
function fire(name,extra){
  var k=name+(extra&&extra.link_text||''),now=Date.now();if(last.k===k&&now-last.t<800)return;last={k:k,t:now};
  var ei=uid('ct'),o={event:name,event_id:ei,page_type:C.pageType||(location.pathname.split('/')[1]||'home')};
  for(var x in extra||{})o[x]=extra[x];
  if(internal)o.traffic_type='internal';
  dl.push(o);
  if(internal)return;
  if(consent()||true){var p={event_id:ei};for(var y in extra||{})p[y]=extra[y];gt('event',name,p)}
  if(window.fbq&&consent()){
    if(name==='generate_lead')fbq('track','Lead',{content_name:(extra&&extra.form_name)||''},{eventID:ei});
    else{var ch=name.replace('click_','');fbq('track','Contact',{contact_channel:ch},{eventID:ei});capi('Contact',ei,ch)}
  }
}
window.__gboFire=fire;
document.addEventListener('click',function(e){
  var a=e.target.closest&&e.target.closest('a[href],[data-track]');if(!a)return;
  var h=a.getAttribute('href')||'',d=(a.dataset&&a.dataset.track)||'',n='';
  if(/^tel:/.test(h)||/call|phone/.test(d))n='click_phone';
  else if(h.indexOf('wa.me/')>-1||h.indexOf('api.whatsapp.com')>-1||/whatsapp/.test(d))n='click_whatsapp';
  else if(/^mailto:/.test(h))n='click_email';
  if(n)fire(n,{link_url:h.slice(0,200),link_text:(a.textContent||'').trim().slice(0,60)});
},true);
/* lead events pushed by the site's own code become generate_lead (no double count: only the listed names) */
var LEADS=C.leadEvents||['expert_requested','lead_saved'],op=dl.push;
dl.push=function(){for(var i=0;i<arguments.length;i++){var o=arguments[i];if(o&&o.event&&LEADS.indexOf(o.event)>-1&&!o.__g){o.__g=1;setTimeout(function(n){fire('generate_lead',{form_name:n,lead_channel:'form'})}.bind(null,o.event),0)}}return op.apply(dl,arguments)};
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',px);else px();
document.addEventListener('click',function(e){if(e.target.closest&&e.target.closest('[data-consent]'))setTimeout(px,50)});
})();
