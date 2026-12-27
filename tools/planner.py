from pathlib import Path
import re
root=Path(__file__).resolve().parents[1]
def upgrade(page):
    start=page.index('<section class="container intro">')
    gallery=page.index('<section class="container" id="gallery">')
    plan=page.index('<section class="itinerary-section">') if '<section class="itinerary-section">' in page else page.index('<section class="itinerary-section"')
    end=page.index('<section class="container content-section" id="usj">')
    page=page[:start]+page[plan:end]+page[gallery:plan]+page[end:]
    page=page.replace('02 / THE SEVEN-DAY JOURNEY','01  /  ITINERARY').replace('01 / MOMENTS','02 / MOMENTS').replace('七天六夜，剛剛好的節奏。','每日行程').replace('選一天，看看今天的旅行。','點選日期查看當日路線與時程').replace('七日紀行</a>','每日行程</a>')
    page=page.replace('<a href="#gallery">旅行風景</a><a href="#overview">每日行程</a>','<a href="#overview">每日行程</a><a href="#gallery">旅行風景</a>')
    page=page[:page.index('<div class="hero-content">')]+"""<div class="hero-content"><p class="eyebrow">KANSAI &nbsp; / &nbsp; AUTUMN 2027</p><h1>京都<span>・</span>大阪</h1><p class="hero-subtitle">七天六夜　三代同行的賞楓之旅</p><p class="dates">2027.11.20　—　11.26　｜　5 大人・1 小孩</p><a class="button hero-button" href="#overview">查看每日行程　↓</a></div>
    <div class="scene" hidden><span aria-live="polite"></span><button aria-label="上一張風景">←</button><button aria-label="下一張風景">→</button></div>"""+page[page.index('</header>'):]
    page=page.replace('assets/style.css','assets/style.css?v=2').replace('assets/app.js','assets/app.js?v=2').replace('</head>','<link rel="stylesheet" href="assets/plan.css"><script defer src="assets/plan.js"></script></head>')
    page=page.replace('</body>','<nav class="dock" aria-label="快速導覽"><a href="#overview">行程</a><a href="#usj">USJ</a><a href="#hotel">住宿交通</a><a href="#budget">預算</a><a href="#checklist">清單</a></nav></body>')
    page=page.replace('2026.11.01 規劃版本','旅行手帳')
    return park(flights(page))

def flights(page):
    if 'JX822' in page: return page
    page=re.sub(r'11([./月])(2[0-6])',lambda m:'11'+m[1]+str(int(m[2])+1),page)
    page=re.sub(r'（([日一二三四五六])）',lambda m:'（'+'一二三四五六日'['日一二三四五六'.index(m[1])]+'）',page)
    page=page.replace('星期日嵐山車潮多','賞楓季嵐山人潮多').replace('11/24是日本國定假日','11/23 遇日本假日').replace('航班未確認，首日不排需要預約的景點。','落地後預留入境時間，依通關進度選搭 HARUKA。').replace('所有返程時間需以實際航班倒推；早班機應取消當日購物。','目標 11:00 前抵達關西機場第一航廈。南海列車為預留時段，請按當日班表選車。')
    page=page.replace('時程依原稿完整保留，為規劃參考。航班、','航班時間依星宇訂位信，出發前再確認。地面交通為估計，').replace('USJ、住宿、機票與景點票價待正式開賣確認。','機票已訂，團體票款仍按預算估列。').replace('確認桃園－關西來回航班','出發前核對 JX822／JX823 航班異動')
    page=page.replace('和服寫真','TEMP_DAY').replace('鐵道時光','和服寫真').replace('TEMP_DAY','鐵道時光')
    a,b,c=[page.index('<article class="day" id="day'+str(n)+'"') for n in (3,4,5)]
    third,fourth=page[a:b],page[b:c]
    def body(day): return day[day.index('<h3>'):]
    page=page[:a]+third[:third.index('<h3>')]+body(fourth).replace('DAY 04','DAY 03')+fourth[:fourth.index('<h3>')]+body(third).replace('DAY 03','DAY 04')+page[c:]
    page=page.replace('京都鐵道博物館 → 大阪難波','京都鐵道博物館・梅小路').replace('親子博物館＋移動日','親子鐵道日｜週三通常休館，提前一天參觀').replace('全家和服・八坂塔攝影・清水寺','和服寫真・清水寺 → 大阪難波').replace('三代同堂紀念日','三代同堂紀念日｜換宿大阪')
    gallery=page.index('id="gallery"')
    page=page[:gallery]+re.sub('#day([34])',lambda m:'#day'+str(7-int(m[1])),page[gallery:])
    plans={
    1:'06:20–09:20 桃園第一航廈集合、報到與出境|09:20–12:50 星宇 JX822 桃園 TPE → 關西 KIX 第一航廈|12:50–14:30 入境、領行李、簡餐|14:30–16:30 搭 JR HARUKA 前往京都站|16:30–17:30 飯店入住、休息|17:30–19:30 京都站晚餐、京都塔周邊散步',
    3:'08:00–09:00 飯店早餐|09:00–10:00 搭 JR 至梅小路京都西站|10:00–12:30 京都鐵道博物館|12:30–13:30 午餐|13:30–14:30 梅小路公園散步|14:30–15:30 搭 JR 回京都站|15:30–17:30 休息、整理行李|17:30–19:30 京都晚餐',
    4:'07:00–09:00 早餐、退房寄放行李，兩台計程車至東山|09:00–10:30 六人和服著裝與造型|10:30–12:00 八坂塔、二年坂專業攝影|12:00–13:00 午餐休息|13:00–14:00 三年坂、清水寺周邊散步|14:00–15:30 還和服、回飯店取行李|15:30–17:30 JR 京都至大阪，轉地鐵至難波入住|18:00–19:30 道頓堀晚餐與散步',
    7:'07:30–08:30 早餐、整理行李|08:30–09:00 核對證件、車票及航班|09:00–09:40 退房、前往南海難波站|09:40–10:50 預留候車與南海 Rapi:t 車程|10:50–14:00 關西第一航廈報到、安檢與登機|14:00–16:20 星宇 JX823 關西 KIX → 桃園 TPE 第一航廈'}
    for n,rows in plans.items():
        i=page.index('<tr>',page.index('id="day%d"'%n))
        page=page[:i]+''.join('<tr><td>'+row.replace(' ','</td><td>',1)+'</td></tr>' for row in rows.split('|'))+page[page.index('</table>',i):]
    return page.replace('<section class="itinerary-section"',"""<section class="container flights"><h2>星宇航空 <small>經濟艙 · 直飛</small></h2>
    <a href="#day1">11.21（日）　JX822 ↗<strong>09:20 桃園 TPE → 12:50 關西 KIX</strong>2 小時 30 分 · 建議 06:20 到機場</a>
    <a href="#day7">11.27（六）　JX823 ↗<strong>14:00 關西 KIX → 16:20 桃園 TPE</strong>3 小時 20 分 · 建議 11:00 前到機場</a>
    <p>兩地皆使用第一航廈。時間均為當地時間，日本快台灣一小時。依訂位信，起飛前 48 小時開放線上報到。</p></section><section class="itinerary-section" """)
def park(page):
    if 'id="parkKit"' in page: return page
    rows="""06:30–07:00 早餐，核對六張門票與指定入場時間
07:00–08:00 大阪難波搭阪神線至西九條，轉 JR 到環球城
08:00–09:00 排隊入園，確認任天堂入場資格及餐廳安排
09:00–09:15 任天堂世界入口合照，先問奇諾比奧咖啡店候位
09:15–10:00 瑪利歐賽車｜優先保留
10:00–10:40 耀西冒險｜慢慢看園區風景
10:40–11:30 咚奇剛礦車｜怕失重就改玩手環
11:30–12:30 奇諾比奧咖啡店午餐，依現場安排
12:30–13:30 能量手環挑戰、拍照，離區前確認想玩的都完成
13:30–14:30 全家休息、補水、洗手間
14:30–15:30 小小兵樂園｜容易暈車可改拍照
15:30–16:30 哈利波特魔法世界｜奶油啤酒、鷹馬飛行
16:30–17:30 環球奇境｜史努比或提早休息
17:30–18:30 紀念品、全家合照，確認六人到齊
18:30–20:00 離園晚餐、搭車回難波"""
    table=''.join('<tr><td>'+r.replace(' ','</td><td>',1)+'</td></tr>' for r in rows.splitlines())
    start=page.index('<tr>',page.index('id="day6"'))
    page=page[:start]+table+page[page.index('</table>',start):]
    page=page.replace('任天堂世界＋小小兵','6 歲親子路線｜下列時間為示例，優先配合開園、入區與票券時段。')
    page=page.replace('href="#usj"','href="#day6"').replace('孩子預估身高 <strong>107–121公分</strong>。','<a href="#day6">查看第六天的身高篩選、設施清單與票價試算 ↗</a>　')
    pos=page.index('</article>',start)
    kit=r"""
<section id="parkKit">
<style>
#parkKit{margin:0 3% 32px;border-top:1px solid var(--line);padding-top:26px;font-size:14px;line-height:1.7}
#parkKit h3{margin:0 0 12px;font-size:24px}
#parkKit .scale{background:#183e36;color:#fffaf0;padding:19px 22px;border-radius:9px;display:grid;gap:8px}
#parkKit .scale b{font:26px Georgia;color:#ffe1ab}
#parkKit input{accent-color:#a94426;min-width:0}
#parkKit input[type=range]{width:100%;height:32px;margin:0;accent-color:#f4c58d}
#parkKit .line{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}
#parkKit label{cursor:pointer}
#parkKit .filter{min-height:48px;display:flex;align-items:center}
#parkKit input[type=checkbox]{width:20px;height:20px;margin:0 9px 0 0;flex:none}
#parkKit .rides,#parkKit .prices{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
#parkKit .ride{display:flex;align-items:center;background:#f1f2e9;padding:12px;border-radius:6px}
#parkKit small{display:block;font-size:12px}
#parkKit .blocked{background:#f3ede6;color:#80503d;cursor:default}
#parkKit .played strong{text-decoration:line-through}
#parkKit details{border-bottom:1px solid var(--line);padding:0 4px 12px}
#parkKit summary{cursor:pointer;padding:19px 0 8px;font-weight:600;font-size:16px}
#parkKit a{color:#93422c}
#parkKit .prices input{display:block;width:100%;font-size:16px;padding:8px;border-radius:4px;border:1px solid #cbcabc;background:white;color:var(--ink)}
#parkKit .bill{display:block;background:#eee9dc;padding:14px;margin:12px 0;white-space:pre-line}
@media(max-width:670px){#parkKit{margin:0 16px 24px}#parkKit .rides{grid-template-columns:1fr}#parkKit .scale{padding:14px}}
@media print{#parkKit .ride{break-inside:avoid}#parkKit .scale,#parkKit .scale b{color:black}}
</style>
<p class="eyebrow">DAY 06　/　FAMILY PLAYBOOK</p><h3>環球影城・親子遊園手帳</h3>
<div class="scale"><label for="kidHeight" class="line">孩子身高 · 6 歲<b id="heightLabel">110 cm</b></label>
<input type="range" min="80" max="150" step="1" value="110" id="kidHeight">
<div class="line" aria-live="polite"><span id="eligible"></span><span id="played"></span></div></div>
<div class="line"><label class="filter"><input type="checkbox" id="onlyFit">只看符合身高的設施</label><span>玩過就打勾</span></div>
<div class="rides"></div><small id="parkSave">身高、勾選與試算僅存於此瀏覽器。</small>
<p>刺激度為親子選玩建議。身高僅供初篩，請以當日量測、健康條件及<a href="https://www.usj.co.jp/web/ja/jp/attractions/requirements/height-restriction" target="_blank" rel="noopener">官方乘坐規定 ↗</a>為準。陪同者也須符合設施要求。</p>
<details open><summary>任天堂世界｜入場、手環與午餐</summary>
<p>先確認六人入場時段有重疊。若分到下午，上午先去小小兵和環球奇境，再把任天堂行程整段移到下午。時間不夠就保留賽車、耀西，礦車與手環二選一。</p>
<p>綠水管入口與城堡前先拍全家福，再看孩子是否想加購能量手環。可試敲方塊、轉栗寶寶搖桿或挑戰食人花鬧鐘。<a href="https://www.usj.co.jp/web/ja/jp/areas/super-nintendo-world/super-mario-land/basic/power-up-band-key-challenges" target="_blank" rel="noopener">手環遊戲 ↗</a></p>
<p>入區先向<a href="https://www.usj.co.jp/web/ja/jp/restaurants/kinopios-cafe" target="_blank" rel="noopener">奇諾比奧咖啡店 ↗</a>詢問六人候位。若等太久，先吃隨手點心，完成區內活動後再到區外用餐。</p></details>
<details><summary>長輩休息與分組集合</summary>
<p>兩位大人陪孩子玩，另三位可在同區找座位休息。分開前拍下集合點招牌，約 13:30 在奇諾比奧咖啡店外不擋路處會合，再一起離區。若未一起入區，改在區外雙方都到得了的地點。</p>
<p>下午在小小兵區找餐廳休息。想玩禁忌之旅的大人分組排隊，其餘家人陪孩子逛活米村。孩子累了就省略最後一區，直接回難波。</p></details>
<details><summary>快速通關怎麼選？比較 3 人與 6 人費用</summary>
<p>六人都需入園門票。若只買三份快速通關，優先選含任天堂入區、瑪利歐賽車或耀西的組合，另外三人須另行確認相同時段的入區資格。若希望全家同行，選六份含相同入區時段的票。逐項確認是任選或包含，並避開孩子身高不足的設施。<a href="https://www.usj.co.jp/web/ja/jp/tickets/terms/expresspass" target="_blank" rel="noopener">官方通關規則 ↗</a></p>
<p>請輸入 2027 年開賣後的日圓價格。通關以同款單價比較，不購買的項目填 0。</p>
<div class="prices"></div><output class="bill" aria-live="polite"></output>
<small>共 5 大 1 小。試算不含手環及購物，不會重複加到全程台幣預算。</small></details>
<script>
(()=>{
 const kit=document.getElementById('parkKit'), q=s=>kit.querySelector(s);
 const key='akitabi-usj-2027-v1', warning=()=>q('#parkSave').textContent='目前無法保存，資料只在本次頁面有效。';
 let data={height:110,done:[],prices:[]};
 try{const saved=JSON.parse(localStorage.getItem(key));if(saved&&Array.isArray(saved.done)&&Array.isArray(saved.prices))data=saved}catch{warning()}
 const save=()=>{try{localStorage.setItem(key,JSON.stringify(data))}catch{warning()}};
 const rides=[['瑪利歐賽車',107,'中等・互動競速'],['耀西冒險',92,'溫和・看風景'],['咚奇剛瘋狂礦車',107,'刺激・急加速與落差'],['小小兵瘋狂乘車遊',102,'中等・晃動感強'],['鷹馬飛行',92,'中等・小型雲霄飛車'],['侏羅紀公園乘船遊',107,'刺激・落水會濕'],['飛天史努比',92,'溫和・空中旋轉'],['哈利波特禁忌之旅',122,'刺激・大幅擺動'],['好萊塢美夢乘車遊',132,'刺激・高速起伏'],['飛天翼龍',132,'刺激・懸吊翻轉']];
 const height=q('#kidHeight'),filter=q('#onlyFit');
 height.value=data.height;
 const boxes=rides.map(([name,min,feel],i)=>{
 const label=document.createElement('label');
 label.innerHTML='<input type="checkbox"><span><strong>'+name+'</strong><small>'+min+' cm 起 · '+feel+'</small><small></small></span>';
 q('.rides').append(label);
 const box=label.firstChild;box.checked=data.done.includes(i);
 box.onchange=()=>{data.done=boxes.flatMap((b,j)=>b.checked?[j]:[]);update();save()};
 return box});
 function update(){
 const h=+height.value;let n=0,done=0;
 boxes.forEach((box,i)=>{
 const fit=h>=rides[i][1],item=box.parentElement;
 item.hidden=filter.checked&&!fit;
 item.className='ride'+(fit?'':' blocked')+(box.checked?' played':'');
 box.disabled=!fit&&!box.checked;
 item.querySelector('small:last-child').textContent=fit?(h<122?'需合資格者陪同':'符合身高'):'還差 '+(rides[i][1]-h)+' cm';
 if(fit){n++;if(box.checked)done++}
 });
 q('#heightLabel').textContent=h+' cm';
 q('#eligible').textContent='符合身高 '+n+' / '+rides.length+' 項';
 q('#played').textContent='其中已玩 '+done+' 項';
 }
 height.oninput=()=>{data.height=+height.value;update();save()};filter.onchange=update;update();
 const prices=['成人門票／人','兒童門票／人','快速通關／人','餐飲／六人'].map((name,i)=>{
 const label=document.createElement('label');label.textContent=name;
 const field=document.createElement('input');field.type='number';field.inputMode='numeric';field.min=0;field.max=9999999;field.placeholder='¥';field.value=data.prices[i]??'';
 label.append(field);q('.prices').append(label);
 field.oninput=()=>{data.prices=prices.map(x=>x.value);bill();save()};return field});
 function bill(){
 const out=q('.bill');
 if(prices.some(x=>!x.value||!x.validity.valid)){out.textContent='請填完四項日圓整數金額（0 至 9,999,999）。';return}
 const [a,c,e,f]=prices.map(x=>+x.value),base=a*5+c+f,y=n=>'¥'+n.toLocaleString('en-US');
 out.textContent='門票＋餐飲　'+y(base)+'\n加 3 份通關　'+y(base+3*e)+'\n加 6 份通關　'+y(base+6*e)+'\n兩方案差額　'+y(3*e);
 }bill();
})();
</script></section>"""
    return page[:pos]+kit+page[pos:]


if __name__=='__main__':
    p=root/'index.html'
    if 'assets/plan.js' not in p.read_text(): p.write_text(upgrade(p.read_text()))
    else: p.write_text(park(flights(p.read_text())))
