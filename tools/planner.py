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
    return flights(page)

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
if __name__=='__main__':
    p=root/'index.html'
    if 'assets/plan.js' not in p.read_text(): p.write_text(upgrade(p.read_text()))
    else: p.write_text(flights(p.read_text()))
