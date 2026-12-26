"""LiSorb-Cal. Small Streamlit frame with verified, parallel static delivery."""
from pathlib import Path
import streamlit as st
from streamlit.components.v1 import html

BASE = Path(__file__).resolve().parent
st.set_page_config(page_title="LiSorb-Cal", layout="wide", initial_sidebar_state="collapsed")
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
</style><main><h2>LiSorb-Cal</h2>
<p id="status" role="status">Loading LiSorb-Cal…</p>
<progress id="meter" max="23" value="0"></progress>
<button id="retry" hidden>Try again</button></main>
<script>
const expected='__HASH__', n=23, statusLine=document.getElementById('status'),
 meter=document.getElementById('meter'),retry=document.getElementById('retry');
const segmentHashes=["0b94fd8e1125fa36de9ff09aa30f77a838d14c304887c91da41e421d544f32a8", "7186aaa2cbd737a5b930dea53d64eecc0efad98599c6274ed011a34a00455274", "be8be315c56408d39e3643d27e7507f785d1ad15fa0fb8e0e1882142c816b3c8", "ff7ad958f7fadfe81bca7135cc3f192f25461587c6351d735739fb30b0cb9842", "baea6e3be1d68415492377601239b0c8901ae77b03a5fe4c084b7067a2f599b4", "429a3b982fe42b6c3d38fc54a243e8bc823d25c9e1068098b50f7bedb9fa092d", "4b015ca342a4c2056acf62057ad3353b4a91e6369a8eaa9264b2eec3c5f2f079", "4afea975281b453f5fa1c4af80a478e968a30a93b158e4799a02a73eee4807a3", "409b2a4fcf393792ed1e077e217ab93d1d9257f02ea9dbe160fa7466672e3f08", "b2eb0a51f9cb6fb160e7d757f2aca936a1e81d8f2f3011008029703cb1da5495", "2139dac78c8f89cdce9df422e9ec00339b8bf09fe6bb530ba0b042245a3c64d6", "820452df311b88b76ca803120beb172e1f271642e2d65e659bc6be342ed485ed", "5683d60cf0fb601f76a801e60ec05d5b821e4e178748d6f05ac395e9096c2b21", "bd6cfb55d0650e30a520e6047d6c19f5f4269d700b96c7d9f8e8819276d23eba", "085125faf61a3a2277423a57ea8b2d29c2b401150bd8d7508f43acc84a52bdd0", "2033df3e9ebd958271dbfa8f5f35be7a71b6d4b03ac4c02e23953ce64e7a4de3", "ef120bd12f80a80a5455b5f28eaaaae247da9e35d37d84c3ed62a74c58c860d8", "5a1f08e01bfeda362c4f09c2b90099a340c47d003fef0c8412f02b6135134077", "9f7dd120876fc8b688084bff00d76bba83e502964ee8e03088a87cd5cf98cd26", "513d1a2e6d0961fb0909c6d78d5f08c001b97df37b3821a4f14d09f0bab96b63", "1fcd9c1a275582200724d4565c0763cc5468274b45952f473dab91705f507832", "5ce8a30224e0ad1e0a62c97a22575438298615fcd8d8b2a255e122f05326cc6e", "47e40be0a9487ad5583a7343c233eff34093cf431f7b77087d12ab6e7707e832"];
async function part(i){
 const file='app-'+String(i).padStart(2,'0')+'.bin';
 const paths=[new URL('./app/static/'+file+'?release='+expected,document.baseURI).href,
 'https://raw.githubusercontent.com/Samarnasr99/lisorb-cal/ffc66f9e3436d310c0596b4953d4b2a56863ea50/static/'+file];
 for(const url of paths){
   const controller=new AbortController(), timer=setTimeout(()=>controller.abort(),30000);
   try{
     const res=await fetch(url,{signal:controller.signal,referrerPolicy:'no-referrer'});
     if(!res.ok)continue;
     const bytes=new Uint8Array(await res.arrayBuffer());
     const actual=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',bytes)),x=>x.toString(16).padStart(2,'0')).join('');
     if(actual===segmentHashes[i])return bytes;
   }catch(e){}finally{clearTimeout(timer)}
 }
 throw Error('Could not load segment '+(i+1)+'.');
}
async function start(){
 let next=0,done=0,stopped=false;const parts=new Array(n);
 retry.hidden=true;meter.value=0;statusLine.textContent='Loading LiSorb-Cal…';
 async function worker(){
   while(next<n&&!stopped){
     const i=next++;parts[i]=await part(i);
     if(stopped)return;
     meter.value=++done;statusLine.textContent='Loading '+done+' of '+n+' parts';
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
