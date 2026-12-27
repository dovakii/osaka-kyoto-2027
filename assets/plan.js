(()=>{
const one=s=>document.querySelector(s);
const routes=[
 ['關西機場|京都駅|京都タワー','若入境延誤，直接到京都站用餐，取消京都塔散步。'],
 ['京都駅|嵯峨嵐山駅|渡月橋|天龍寺|嵐山竹林の小径|トロッコ嵯峨駅','雨勢大時略過河岸與竹林，午餐後直接到車站。若小火車停駛，從嵯峨嵐山站搭 JR 回京都。'],
 ['京都駅|梅小路京都西駅|京都鉄道博物館|梅小路公園|京都駅','館內體驗排隊太久就看車輛展示。下雨時略過公園，直接回京都站。'],
 ['法観寺 八坂の塔|二寧坂|三年坂 京都|清水寺|京都駅|大阪駅|なんば駅|道頓堀','先與攝影師確認室內取景或改期。石階濕滑時，拍完全家福就還和服，回飯店取行李。'],
 ['なんば駅|大阪港駅|海遊館|天保山大観覧車|グランフロント大阪','風雨大時省略摩天輪，午餐後直接回難波，為隔天早起保留體力。'],
 ['大阪難波駅|西九条駅|ユニバーサルシティ駅|ユニバーサル・スタジオ・ジャパン','先核對指定入場時間。雨天優先選室內設施，約好午餐集合點，讓長輩可先休息。'],
 ['南海なんば駅|関西国際空港','以起飛時間倒推三小時到機場，再預留搭車與步行時間。若不充裕就取消購物。']
];
const walking=[[2],[2,3,4,5],[2,3],[1,2,3,7],[2,3],[3],[]];
document.querySelectorAll('.day').forEach((day,i)=>{
 const [points,tip]=routes[i], stops=points.split('|');
 const box=document.createElement('div');
 box.className='route';
 box.innerHTML='<strong>分段導航 · Google Maps</strong><p>'+stops.join(' → ')+'</p><details><summary>查看各段交通</summary></details><details><summary>雨天與體力備案</summary><p>'+tip+'</p></details><label for="memo'+i+'">當日筆記</label><textarea rows="2" maxlength="1500" id="memo'+i+'" placeholder="集合地點、預約時間…"></textarea><output>僅儲存在此瀏覽器</output><p class="print-note"></p>';
 stops.forEach((stop,j)=>{
 if(!j)return;
 const mode=walking[i].includes(j)?'walking':'transit';
 const a=document.createElement('a');
 a.target='_blank';a.rel='noopener noreferrer';
 a.href='https://www.google.com/maps/dir/?'+new URLSearchParams({api:1,origin:stops[j-1]+', Japan',destination:stop+', Japan',travelmode:mode});
 a.textContent=(mode==='walking'?'步行':'搭車')+' · '+stops[j-1]+' → '+stop+' ↗';
 box.querySelector('details').append(a);
 });
 const memo=box.querySelector('textarea'), key='akitabi-2027-day-'+[1,2,4,3,5,6,7][i], status=box.querySelector('output'), print=box.querySelector('.print-note');
 try{memo.value=localStorage.getItem(key)||''}catch{status.textContent='目前無法儲存'}
 print.textContent=memo.value;
 memo.oninput=()=>{print.textContent=memo.value;try{localStorage.setItem(key,memo.value);status.textContent='已儲存在此瀏覽器'}catch{status.textContent='無法儲存，請另行備份'}};
 day.querySelector('.day-visual').append(box);
});
const scene=one('.scene'), hero=one('.hero-image'), credit=one('.hero-credit');
const slides=[...['kiyomizu','arashiyama','yasaka','whaleshark','usj','dotonbori'].map((id,i)=>{
 const img=one('img[src="assets/images/'+id+'.jpg"]');
 return [img.cloneNode(),i?img.closest('figure').parentElement.querySelector('.credit')||img.closest('article').querySelector('.credit'):credit.querySelector('.credit')];
})];
let active=0;
function show(step){
 active=(active+step+slides.length)%slides.length;
 const [img,by]=slides[active], name=img.alt.replace('實景照片','');
 img.loading='eager';img.sizes='100vw';if(step)hero.replaceChildren(img);
 credit.replaceChildren(name+' / ',by.cloneNode(true));
 scene.querySelector('span').textContent='0'+(active+1)+' / 06　'+name;
}
scene.querySelectorAll('button').forEach((btn,i)=>btn.onclick=()=>show(i?1:-1));
show(0);scene.hidden=false;
})();
