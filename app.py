"""LiSorb-Cal. Small Streamlit frame with verified, parallel static delivery."""
from pathlib import Path
import streamlit as st
from streamlit.components.v1 import html

BASE = Path(__file__).resolve().parent
st.set_page_config(page_title="LiSorb-Cal", layout="wide", initial_sidebar_state="collapsed")
digest = "0377623b58274e2486dc036977dca269e139f051eddf55ab92bb4e0d31f4d163"  # Pinned with the segment hashes for atomic reloads.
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
const segmentHashes=["16bc8a65d9d36116f379a8d94b2e2c0aa226fe1078cedbab369b42c687e41641", "7186aaa2cbd737a5b930dea53d64eecc0efad98599c6274ed011a34a00455274", "569040d6b6909d3c257451d71b4d0d92ab75652a2c90416b26ec4b5586a1046d", "4e7a77678539d5e0fe769fb224fcd3a3ef94b77d6f83c2de7e8750932f237f07", "f109c33909741f9a855a4a9e251167b53bb29bf5744bc7ef34d6674742f9d4a7", "58c0590596f0ea11278038faee8a5516cc7357cf057e2c4b9bcc5933929b20bf", "349fed7290849682e830d92ee804676ee165a66a47b14ccaf0b9ef929d051dad", "cf5c7730a0ecd83772be5614a78b82ee33f6b62223417488a61e8099e50d7253", "7dec2bd58bcbcad8c088006c8869e3ceac2efa9a52264193d19cedce11dcd2f2", "b0ecbde63aa67196abb015d47ff244709a6cc3b8e4f4a8cf8bb7d5bdb6cbf484", "b8cf86fc6f46a9954f685a0ba743d24d5061fd6252f5bff1625d0d68f75c9544", "4d62532b1d20d69ea2d1367d254e02b6e71fb20ac920b92254d9a7bff8b5fcf2", "4cb9098ea18868bca822e05e930c526b8c5c3fc86e7d9cdc0aa139699d21df59", "98ba9e21bd3d3ef48d5f5d863e49766f8179f6f50cc51c1b8afb4c1ef6b4b0d0", "2d9d9c826659c3bec3b158c1111a774754e46c0cd9adc53cc1ffc8897d18ee10", "47356e6e0326a150b2d4e6694206bb0aac3b8cc27904381ddf5e4d21b1d174bd", "651425a818b5337d2ba3acaad9d953e675efb58a91ec4d076dbc30c4a94399ee", "e26ed7b46e66bd00d99f6c691cb7235831000982972c8f0a99c7f7739730f477", "e6715fee11beac91abf89e885c097c7fb8dd3ec2d16d45c6dbcd7ac8af2294e5", "e1e81573e178c19f4af953b8e6c2d6c424a26b055c68af0c1492af576895a91a", "4c33ded6988adcbf686db5d42865289747f5f5d9182506e0f830e6a3f44899f8", "3a62d3a172d64e526acdae75ee2bce8c06fc9f3d58f442c198b6d00720271e27", "b822253bc61730afcdc324678fd2e6ab26ab3c7c13d40ea0d881904786e66990"];
async function part(i){
 const file='app-'+String(i).padStart(2,'0')+'.bin';
 const paths=[new URL('./app/static/'+file+'?release='+expected,document.baseURI).href,
 'https://raw.githubusercontent.com/Samarnasr99/lisorb-cal/b0a0a1e4af325058b21ccf7b568a7f9c2648e62f/static/'+file];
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
