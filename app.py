"""LiSorb-Cal R2.1. Small Streamlit frame with verified, parallel static delivery."""
from pathlib import Path
import streamlit as st
from streamlit.components.v1 import html

BASE = Path(__file__).resolve().parent
st.set_page_config(page_title="LiSorb-Cal R2.1", layout="wide", initial_sidebar_state="collapsed")
digest = (BASE / "release.sha256").read_text(encoding="utf-8-sig").split()[0]
assert len(digest) == 64 and all(c in "0123456789abcdef" for c in digest)
st.markdown(
    '<style>.block-container{padding:1rem 0 0;max-width:100%}'
    'header[data-testid="stHeader"]{display:none}</style>',
    unsafe_allow_html=True,
)
html("""<!doctype html><html lang="en"><meta charset="utf-8"><style>
body{font:16px system-ui,sans-serif;color:#163840;margin:0;background:#f2f6f5}
main{padding:34px;border-top:5px solid #37c2aa}
progress{width:min(90%,460px);height:16px;accent-color:#087666}
button{background:#076e61;color:white;border:0;padding:10px 16px;border-radius:6px}
</style><main><h2>LiSorb-Cal R2.1</h2>
<p id="status" role="status">Loading the verified research application…</p>
<progress id="meter" max="23" value="0"></progress>
<button id="retry" hidden>Try again</button></main>
<script>
const expected='__HASH__', n=23, statusLine=document.getElementById('status'),
 meter=document.getElementById('meter'),retry=document.getElementById('retry');
async function part(i){
 const file='r21-'+String(i).padStart(2,'0')+'.bin';
 const paths=[new URL('./app/static/'+file,document.baseURI).href,
 'https://raw.githubusercontent.com/Samarnasr99/lisorb-cal/main/static/'+file];
 for(const url of paths){
   const controller=new AbortController(), timer=setTimeout(()=>controller.abort(),30000);
   try{
     const res=await fetch(url,{signal:controller.signal,referrerPolicy:'no-referrer'});
     if(!res.ok)continue;
     const bytes=new Uint8Array(await res.arrayBuffer());
     if(bytes.length===(i===22?347890:780000))return bytes;
   }catch(e){}finally{clearTimeout(timer)}
 }
 throw Error('Could not load segment '+(i+1)+'.');
}
async function start(){
 let next=0,done=0,stopped=false;const parts=new Array(n);
 retry.hidden=true;meter.value=0;statusLine.textContent='Loading the verified research application…';
 async function worker(){
   while(next<n&&!stopped){
     const i=next++;parts[i]=await part(i);
     if(stopped)return;
     meter.value=++done;statusLine.textContent='Loading R2.1 · '+done+' of '+n+' parts';
   }
 }
 try{
   await Promise.all(Array.from({length:5},worker));
   const data=await new Blob(parts).arrayBuffer();
   const hash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',data)),x=>x.toString(16).padStart(2,'0')).join('');
   if(hash!==expected)throw Error('Release checksum mismatch.');
   const markup=new TextDecoder('utf-8',{fatal:true}).decode(data);
   document.open();document.write(markup);document.close();
 }catch(e){stopped=true;statusLine.textContent=e.message+' Please reload or retry.';retry.hidden=false}
}
retry.onclick=start;start();
</script></html>""".replace("__HASH__",digest), height=1500, scrolling=True)
