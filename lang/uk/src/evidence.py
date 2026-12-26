# Evidence pictures, arrest warrants and their thumbnails
from draw import *

def war(no,body): return f"""<div style="background:#fff;width:1024px;height:879px;font:27px/60px G;position:relative">
<div class=a style="left:62px;top:28px;font:20px/28px G">ФОРМА MC 442 - Ордер на арешт за ДРІБНІ ЗЛОЧИНИ</div><div class=a style="right:55px;top:28px;font:20px/28px G">Справа № {no}</div>
<div class=a style="left:62px;top:56px;width:909px;height:7px;border-top:3px solid #000;border-bottom:2px solid #000"></div>
<div class=a style="left:0;width:1024px;text-align:center;top:80px;font:36px/42px G">ПОЛІЦІЯ ЛОС-ЗОРАНДЖЕЛЕСА</div><div class=a style="left:0;width:1024px;text-align:center;top:142px;font:32px/42px G">Відділ дрібних злочинів</div>
<div class=a style="left:0;width:1024px;text-align:center;top:226px;font:600 46px/54px G">ОРДЕР НА АРЕШТ</div><div class=a style="left:0;width:1024px;text-align:center;top:278px;font:600 27px/34px G">ЗА ДРІБНИЙ ЗЛОЧИН</div>
<div class=a style="left:72px;top:378px;font-size:29px"><span style="font-weight:600">НАКАЗУЄМО</span> заарештувати</div><div style="position:absolute;left:72px;top:438px;width:900px">{body}</div>
<div class=a style="left:66px;top:675px;width:909px;height:7px;border-top:2px solid #000;border-bottom:3px solid #000"></div></div>"""
B=lambda s:f'<span style="font-weight:600">{s}</span>'
W0=war("841397",f"за обвинуваченням у тому, що на тротуарі на розі Блікер-стріт і Сентрал-Парк-роуд залишилися краплі синьої фарби, на порушення статті {B('48 LZ MC 447(b)')}, яка забороняє {B('ВАНДАЛІЗМ У ШТАТІ ЛОС-ЗОРАНДЖЕЛЕС.')}")
W1=war("841398",f"за обвинуваченням у тому, що біля початкової школи Лос-Зоранджелеса було кинуто особисті речі, на порушення статті {B('48 LZ MC 447(a)')}, яка забороняє {B('СМІТИТИ НА ТЕРИТОРІЇ ШТАТУ ЛОС-ЗОРАНДЖЕЛЕС.')}")

# ---- cases 1 and 2
im=cv2.imread(A+"evidence__0__clues__clue.png"); im=im[:,:,:3]; b,g,r=[im[:,:,i].astype(int) for i in range(3)]
m=((r-g)>25).astype(np.uint8); z=np.zeros_like(m); z[0:104,50:600]=1; z[95:118,60:140]=1; z[372:516,312:700]=1; z[360:373,585:700]=1
z[360:372,585:612]=0; z[360:398,300:500]=0
m=cv2.dilate(m*z,np.ones((7,7),np.uint8)); cv2.imwrite(A+"clue_bg.png",cv2.inpaint(im,m,5,cv2.INPAINT_TELEA))
im=cv2.imread(A+"evidence__1__clues__victim.png")[:,:,:3]; mn=im.min(2); z=np.zeros(im.shape[:2],np.uint8); z[25:112,38:192]=1; z[8:70,192:325]=1; z[18:108,318:512]=1
yel=(im[:,:,2].astype(int)-im[:,:,0])>70
m=((im.max(2)>18)&~cv2.dilate(yel.astype(np.uint8),np.ones((5,5),np.uint8)).astype(bool)).astype(np.uint8)*z
m[92:,135:165]=0
m[100:,300:512]*=1; im[m>0]=0; cv2.imwrite(A+"victim_bg.png",im)
bg="#e3dbab"
def f(x,y,w,h,t,s,col="#213a6e",wt=700,al="left"): return f'<div class=a style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{bg};color:{col};font:{wt} {s}px/{h}px R;text-align:{al}">{t}</div>'
rd="#d8383a"
ID=f"""<div style="width:700px;height:460px;background:url(evidence__1__clues__id_card.png);position:relative">
{f(56,32,340,34,"Початкова школа",33)}{f(56,66,340,35,"Лос-Зоранджелеса",33)}{f(260,122,74,22,"Ім’я:",18)}
{f(260,151,250,24,f"Район: <span style='color:{rd}'>Затока Бідності</span>",18)}{f(260,177,260,29,f"Достаток: <span style='color:{rd}'>украй бідна</span>",18)}{f(260,207,260,28,f"Оцінка доброти: <span style='color:{rd}'>10/10</span>",18)}
{f(260,256,300,24,f"Прийнята на роботу: <span style='color:{rd}'>1980 10 24</span>",18)}{f(260,282,300,24,f"Дата народження: <span style='color:{rd}'>1926 06 17</span>",18)}
<div class=a style='left:58px;top:101px;width:481px;height:6px;background:#eab308'></div><div class=a style='left:58px;top:107px;width:481px;height:6px;background:#e3dbab'></div>{f(320,325,330,23,"ОЧІ <span style='color:#111'>GRN (зелені)</span>",18)}{f(320,349,330,23,"ВАГА <span style='color:#111'>110 фунтів</span> &nbsp; ЗРІСТ <span style='color:#111'>61 дюйм</span>",18)}
{f(54,350,206,24,"Вихователька",18,al="center")}{f(380,392,288,32,"КАРТКА ВЧИТЕЛЯ",28,al="right")}</div>"""
CL=f"""<div style="width:700px;height:516px;background:url(clue_bg.png);position:relative;color:#e03a08;font-family:N"><div class=a style="left:62px;top:16px;font-size:84px;line-height:84px;transform:rotate(-4deg);-webkit-text-stroke:3px #e03a08">ВАНДАЛІЗМ!!!</div><div class=a style="left:318px;top:402px;font-size:74px;line-height:72px;transform:rotate(-8deg);-webkit-text-stroke:3px #e03a08;border-bottom:7px solid #e03a08">НЕЗАКОННО!!!</div></div>"""
VI=f"""<div style="width:512px;height:512px;background:url(victim_bg.png);position:relative;color:#fff;font-family:N"><div class=a style="left:44px;top:38px;font-size:54px;line-height:54px;transform:rotate(-14deg);-webkit-text-stroke:2px #fff">ЗЕМЛЯ</div><div class=a style="left:192px;top:20px;font-size:21px;transform:rotate(-12deg)">(після сміття)</div><div class=a style="left:326px;top:28px;font-size:27px;line-height:30px;transform:rotate(-6deg)">СЛЬОЗИ через<br><span style="font-size:37px;line-height:38px;border-bottom:3px solid #fff">СМІТТЯ!!</span></div></div>"""
SUB=f"""<div style="width:512px;height:58px;position:relative;background:transparent"><div class=a style="left:2px;top:2px;width:508px;height:54px;border:4px solid #fff;color:#fff;text-align:center;font:600 29px/44px G">НАДІСЛАТИ ОРДЕР НА АРЕШТ</div></div>"""

# ---- cases 3 to 10
J=[]
dark=lambda r,g,b:(r+g+b)<330
E2="evidence__%s__clues__%s.png"
# case 3: gravestone
clean(E2%(2,"victim"),"v2.png",[(228,102,420,134)],lambda r,g,b:(r+g+b)<330,3,3)
J.append(("victim@650x563",bgd("v2.png",650,563,T(236,106,24,"~ до нових обідів ~","#111","N",-2,w=180,al="center")),650,563))
# brochure 1
W="#fff";BL="#5365aa";q=lambda x,y,w,h,c=BL:f'<div class=a style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{c}"></div>'
br1=q(0,112,450,38,W)+T(0,112,25,"СВЯТО БЮРОКРАТІЇ","#4a62c8","PF",st="font-weight:700",w=450,al="center")
br1+=q(5,198,268,72)+q(5,270,298,55)+q(5,318,325,27)+q(5,353,440,67)+T(8,200,24,"ОСОБЛИВИЙ ГІСТЬ",W,"PF",st="font-weight:700")+T(20,236,25,"Джим <i>(працівник DMV)</i>",W)
br1+=T(12,272,19,"• Послухайте його захопливі<br>&nbsp; розповіді про те, як він розбирає<br>&nbsp; акти про вилучення і реєстрацію суден.",W)+T(12,350,19,"• Ви не повірите, як він сортує<br>&nbsp; звіти про списані автомобілі!",W)+T(350,396,14,"(за алфавітом)",W)
br1+=q(105,430,340,40)+q(140,470,310,95)+T(150,434,24,"У ПРОГРАМІ",W,"PF",st="font-weight:700")+T(150,470,24,"стояння в черзі<br>стояння в черзі <span style='font-size:16px'>(знову)</span><br>стояння в черзі <span style='font-size:16px'>(втретє)</span>",W,lh=1.27)
br1+=q(232,580,215,75)+T(215,584,19,"ЗНАЙОМСТВО<br>З ФАНАТАМИ<br>БЛАНКІВ!!!",W,"PF",st="font-weight:700",w=228,al="right")
br1+=q(0,716,450,82,W)+T(0,722,27,"дізнайтеся, що таке<br><b>справжня бюрократія</b>.","#4a62c8",w=450,al="center")
br1+=q(0,802,450,95)+T(0,808,18,"29 ЧЕРВНЯ 13:00-16:00 / HSUCENTER, КІМНАТА 112",W,w=450,al="center")+T(0,833,23,"<i>принеси найбільше бланків<br>і отримай шанс підписати документи.</i>",W,w=450,al="center")
J.append(("brochure_1@450x900",bgd(E2%(3,"brochure_1"),450,900,br1),450,900))
# brochure 2 : rebuild gradient, keep the lamps
im=cv2.imread(A+E2%(3,"brochure_2"))[:,:,:3]; bg=np.repeat(im[882:883],900,0).copy()
for x0,y0,x1,y1 in [(20,10,445,232),(45,360,165,500),(45,500,150,520),(280,570,410,722),(130,424,216,486),(230,577,296,622)]: bg[y0:y1,x0:x1]=im[y0:y1,x0:x1]
cv2.imwrite(A+"b2.png",bg); gl="color:#e8f040;font-style:italic;font-weight:700;text-shadow:0 0 8px #ffff90,0 0 3px #ff8"
b2=T(0,232,22,"<i>29 червня з 14 до 17, HsuCenter 111</i>",W,w=450,al="center")+T(22,268,29,"дивись, як <span style='font-family:R;%s'>ГАРЯЧІ</span> лампи"%gl,W)+T(150,303,31,"НЕ ГАСНУТЬ",W,"R",st=gl)
b2+=T(205,386,30,"які",W)+T(225,421,31,"ВИГИНИ!",W,"R",st=gl)+T(165,496,28,"<i>з ароматом полуниці</i>","#ffb0c8",st="letter-spacing:-.5px")+T(28,592,30,"який",W)+T(20,630,29,"ВЕЛИКИЙ ВЕРХ!",W,"R",st=gl+";letter-spacing:-1px")
b2+=T(40,716,28,"<i>легкий смак малини</i>","#b0b8ff")+T(0,786,22,"принеси найбільше ламп і отримай<br>шанс забрати додому одну з красунь*.",W,w=450,al="center",lh=1.3)
J.append(("brochure_2@450x900",bgd("b2.png",450,900,b2),450,900))
# brochure 3
grn=lambda r,g,b:((g-r)>25)&(g<175)
im=cv2.imread(A+E2%(3,"brochure_3"))[:,:,:3]; cream=im[60,440].tolist()
clean(E2%(3,"brochure_3"),"b3.png",[(128,150,446,184),(276,262,300,300),(298,238,398,324),(398,272,424,329),(125,380,300,420),(125,622,308,668),(5,782,442,885)],lambda r,g,b:(r+g+b)<420,5,4)
im=cv2.imread(A+"b3.png"); im[198:290,8:174]=im[190,150]; im[290:318,8:158]=im[190,150]; cv2.imwrite(A+"b3.png",im)
b3=T(150,150,27,"<i>гладенька шкіра назавжди</i>","#111")+T(14,198,24,"29 червня<br><i>з 12 до 15</i><br>HsuCenter<br><i>кімната 113</i>","#3f8a58",lh=1.18)+T(296,250,23,"<i>старим<br>натирання<br>безплатно!</i>","#111",rot=9,w=125,al="center",lh=1.0)
b3+=T(130,392,27,"будь вологим","#111",rot=-2,w=175,al="center")+T(128,632,27,"будь щасливим","#111",rot=-2,w=180,al="center")+T(6,784,25,"Приніс <i>найбільше лосьйону?</i>","#111")+T(60,816,25,"Виграй відчуття","#111")+T(110,848,26,"<i>тимчасового щастя!!!</i>","#111")
J.append(("brochure_3@450x900",bgd("b3.png",450,900,b3),450,900))
# brochure 4
yel=lambda r,g,b:((r>170)&(g>150)&(b<140))|((r-b>90)&(g>110)&(r>190))
im=cv2.imread(A+E2%(3,"brochure_4"))[:,:,:3]; red=im[20,20].tolist()
def poly(im,pts,c): cv2.fillPoly(im,[np.array(pts)],c)
f=im.astype(int); r,g,b=f[:,:,2],f[:,:,1],f[:,:,0]
z=np.zeros(im.shape[:2],np.uint8); 
for p in [[(0,55),(215,55),(215,140),(190,150),(150,138),(105,122),(60,140),(20,170),(0,150)],[(180,140),(450,140),(450,250),(425,232),(380,208),(310,198),(240,235),(215,250),(200,190)],[(0,325),(60,330),(120,345),(200,350),(245,430),(330,458),(400,435),(450,440),(450,560),(270,655),(210,610),(0,470)]]: cv2.fillPoly(z,[np.array(p)],1)
m=((np.abs(r-red[2])+np.abs(g-red[1])+np.abs(b-red[0]))>40)&((r+g+b)>330)&(z>0); im[cv2.dilate(m.astype(np.uint8),np.ones((5,5),np.uint8)).astype(bool)&(z>0)&((r+g+b)>200)]=red
z[:]=0; 
for p in [[(0,585),(195,585),(195,625),(130,690),(90,765),(0,765)],[(286,628),(450,628),(450,745),(330,745),(300,725),(296,690)],[(338,848),(450,848),(450,900),(338,900)]]: cv2.fillPoly(z,[np.array(p)],1)
m=((r+g+b)<330)&(z>0); im[cv2.dilate(m.astype(np.uint8),np.ones((5,5),np.uint8))>0]=red; ylw=(r>190)&(g>170)&(b<150); ylw[643:]=False; ylw[628:,:245]=False; im[cv2.dilate(ylw.astype(np.uint8),np.ones((5,5),np.uint8)).astype(bool)&((r+g+b)>330)]=red; poly(im,[(183,176),(196,186),(204,200),(207,216),(206,226),(186,216),(178,196)],(62,62,62)); cv2.polylines(im,[np.array([(180,166),(196,185),(204,200),(207,216),(207,230)])],False,(38,38,38),6,cv2.LINE_AA); cv2.imwrite(A+"b4.png",im)
Y="#eee850"; R7="font-weight:700;letter-spacing:-1px"
b4=T(14,100,52,"ТУПО",Y,"R",-14,R7)+T(222,206,50,"КАЧАЙСЯ",Y,"R",0,R7).replace("rotate(0deg)","rotate(3deg)").replace("left:222px;top:206px","left:205px;top:150px")
b4+=T(28,338,54,"DUMBCON",Y,"R",30,R7)+T(32,404,28,"HSUCENTER 114",Y,"R",31,R7)+T(12,440,27,"29 ЧЕРВНЯ 15:00-18:00",Y,"R",31,R7+";letter-spacing:-1.5px")
b4+=T(238,592,19,"НЕСИ НАЙБІЛЬШЕ<br>ГАНТЕЛЕЙ<br>І ВИГРАЙ ПРИЗ",Y,"R",-38,R7,lh=1.12)
b4+=T(6,722,21,"дізнайся, як Пет<br>ЗМІНИВСЯ","#000","R",-37,"font-weight:700;font-style:italic;letter-spacing:-1px")+T(300,660,17,"Лише 12 років<br>за нашою простою<br>програмою з<br>7340 кроків!","#000","R",-9,"font-weight:700;font-style:italic;letter-spacing:-.6px")+T(344,848,19,"вода<br>безплатно!","#000","R",0,"font-weight:700;font-style:italic;letter-spacing:-.8px")
J.append(("brochure_4@450x900",bgd("b4.png",450,900,b4),450,900))
# diary
clean(E2%(3,"suspect_diary"),"dy.png",[(100,45,470,130),(100,130,545,205),(100,190,722,372),(100,375,722,600),(100,600,490,745),(490,600,548,628),(605,620,716,716),(515,540,563,582)],lambda r,g,b:(r+g+b<640)&~((r>200)&(g>150)&(b<200)),5,3,(253,254,254))
im=cv2.imread(A+"dy.png"); o=cv2.imread(A+E2%(3,"suspect_diary"))[:,:,:3]; im[520:606,564:640]=o[520:606,564:640]; im[632:745,490:626]=o[632:745,490:626]; im[622:671,603:640]=(254,254,253); im[50:165,540:665]=o[50:165,540:665]; cv2.imwrite(A+"dy.png",im)
d=T(112,58,54,"дорогий щоденнику.","#111","N",-1,"-webkit-text-stroke:1px #111")+T(112,136,37,"сьогодні мені було сумно.","#111","N",-1.5)+T(112,204,37,"Я не виграв <u>жодного</u> конкурсу!","#111","N",-1.5)
d+=T(112,270,35,"Один я <u>міг</u> би виграти, але прийшов<br>надто пізно і <u>не потрапив туди</u>!","#111","N",-1.5,lh=1.3)
d+=T(112,396,33,"а на іншому з’їзді було повно людей!<br>Я навіть не зміг <u>УВІЙТИ</u>! Я глянув:<br>там було понад 300 людей!!!","#111","N",-1.5,lh=1.28)+T(112,546,34,"Це <span style='color:#f02020'>НЕБЕЗПЕЧНО ПРИ ПОЖЕЖІ</span>!!!","#111","N",-1.5)
d+=T(112,604,32,"Зате на двох з’їздах, де я<br>побував, було весело.","#111","N",-1,lh=1.25)+T(114,694,31,"і ще померла моя піщанка","#111","N",-1)+T(642,626,24,"Дороті<br>R.I.P. :(","#111","N",28)
J.append(("suspect_diary@800x825",bgd("dy.png",800,825,d),800,825))
# photo back
clean(E2%(3,"photo_back"),"pb.png",[(70,90,805,342),(70,340,520,400),(672,315,815,412)],lambda r,g,b:(r+g+b)<640,7,5)
pb=T(84,236,46,"я з усіма речами зі з’їздів,<br>крім гантелей: їх у мене було<br>рівно стільки, скільки в середньому~","#4a4c4a","N",-11,lh=1.18)+T(680,350,28,"стільки<br>речей!!","#4a4c4a","N",-14,lh=1.05)
J.append(("photo_back@1000x556",bgd("pb.png",1000,556,pb),1000,556))
# business card
clean(E2%(4,"business_card"),"bc.png",[(22,24,122,178),(554,18,664,126)],dark,7,5)
bc=T(24,28,24,"ФРУКТИ<br>І ПІЦА<br>В ОДНОМУ<br>МІСЦІ.","#111","N",-2,"-webkit-text-stroke:.8px #111",lh=1.35)+T(556,22,21,"СЕРВЕТКИ Й<br>ТРУБОЧКИ<br>БЕЗПЛАТНО","#111","N",2,"-webkit-text-stroke:.8px #111",w=112,al="center",lh=1.4)
J.append(("business_card@695x459",bgd("bc.png",695,459,bc),695,459))
# crime photo
clean(E2%(4,"horrible_crime"),"hc.png",[(538,8,761,84),(560,84,761,196)],lambda r,g,b:(r+g+b)<230,7,5)
im=cv2.imread(A+"hc.png"); im[0:200,751:761]=255; im[0:10]=255; cv2.imwrite(A+"hc.png",im)
hc=T(566,24,50,"МЕНЕ НЕ<br>ЗУПИ-<br>НИТИ","#111","N",-6,"-webkit-text-stroke:2px #111",lh=1.0)
J.append(("horrible_crime@761x559",bgd("hc.png",761,559,hc),761,559))
# post-it
clean(E2%(5,"post_it"),"pi.png",[(180,130,362,224),(190,240,475,332)],lambda r,g,b:(r-g>60)&(r>170),7,5)
pi=T(226,156,30,"ім’я:","#e0401c","N",-4)+T(226,190,30,"пароль:","#e0401c","N",-4)+T(196,256,37,"НІКОМУ НЕ КАЖИ","#e0401c","N",-4,"border-bottom:4px solid #e0401c;letter-spacing:-.5px")
J.append(("post_it@700x532",bgd("pi.png",700,532,pi),700,532))
# weapon drawing
clean(E2%(6,"stolen_weapon"),"sw.png",[(372,5,700,126),(372,126,470,132),(470,120,700,155),(384,262,480,312),(440,290,700,475)],lambda r,g,b:(r+g+b)<700,5,3,(255,255,255))
sw=T(385,40,52,"МОЯ<br>&nbsp; ЗБРОЯ","#111","CV",8,lh=.9)+T(415,290,64,"ЗЛОДІЙ!!","#111","CV",24)
J.append(("stolen_weapon@700x664",bgd("sw.png",700,664,sw),700,664))
# phone messages
def ph(rows):
    h='<div style="width:600px;height:717px;background:#fff;position:relative;font:500 32px/30px PX;letter-spacing:.5px"><div style="position:absolute;left:0;top:0;width:600px;height:77px;overflow:hidden;background:url(\'evidence__7__clues__texts_page_1.png\')"><div class=a style="left:130px;top:10px;width:350px;height:60px;background:#000;color:#fff;font:700 38px/56px PX;text-align:center">Повідомлення</div></div><div style="padding:0 16px;position:absolute;top:84px;left:0;width:600px">'
    for k,t in rows:
        if k=="d": h+=f'<div style="text-align:center;margin:4px 0 3px">—— {t} ——</div>'
        elif k=="w": h+=f'<div style="color:#b01010;font-weight:700;margin-top:3px">дивак із групи</div><div>{t}</div>'
        else: h+=f'<div style="text-align:right"><div style="color:#2040d8;font-weight:700">я</div>{t}</div>'
    return h+'</div><div style="position:absolute;left:0;top:647px;width:600px;height:70px;background:#000;color:#fff;font:700 40px/64px PX;padding:0 16px;display:flex;justify-content:space-between"><span>Відповісти</span><span>Назад</span></div></div>'
pg4=[[("d","2 ТРАВНЯ"),("w","Привіт, а в нас цього семестру<br>два спільні предмети, ха-ха"),("m","Здуріти можна<br>ну в мене справ повно"),("w","ого, ну гаразд :P"),("d","5 ТРАВНЯ"),("w","Слухай, а сторінка, де дивитися<br>предмети, змінилася?"),("m","Наче ні<br>усе там само, LZU.edu")],
[("d","27 ТРАВНЯ"),("w","Привіт, що ти намалювала<br>для проєкту"),("m","WTF, навіщо тобі"),("w","просто шукаю натхнення :)"),("m","kys"),("w","Дякую за пораду"),("d","1 ЧЕРВНЯ"),("w","WYA<br>НА ГОЛОВНІЙ СТОРІНЦІ?!?")],
[("d","28 ЧЕРВНЯ"),("w","у тебе в домашці вийшло A, C, B?"),("m","Так, у мене так само"),("w","круто, у людини, яка сидить<br>поруч у моєму ряду, так само.<br>У неї бал за тест більший,<br>ніж у нас РАЗОМ УЗЯТИХ!!"),("m","Це не так уже й важко<br>Особливо з твоїм балом"),("w","Гей, я був МЕНШ НІЖ НА ПОЛОВИНІ<br>занять. відчепися від мене!!")],
[("d","30 ЧЕРВНЯ"),("w","asdf"),("m","чекай, ти це надіслав<br>просто під час заняття?<br>ти в курсі, що це незаконно?!?"),("w","га?<br>о ні<br>НІ СТІЙ<br>ВИБАЧ<br>ЦЕ ВИПАДКОВО<br>БУДЬ ЛАСКА НЕ ЗДАВАЙ МЕНЕ<br>Я ЗРОБЛЮ ЩО ЗАВГОДНО<br>НЕ ТРЕБА!!<br>I LMAO!! PLZ")]]
for i,p in enumerate(pg4): J.append((f"texts_page_{i+1}@600x717",ph(p),600,717))
# newspaper
G=lambda x,y,w,s,t,st="",lh=1.2: f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;font:{s}px/{lh} \'Liberation Serif\';{st}">{t}</div>'
im=cv2.imread(A+E2%(8,"news_report"))[:,:,:3]; o=im.copy(); im[112:142,30:1045]=255; im[156:560,30:388]=255; im[156:213,30:1045]=255; im[582:866,30:733]=255; im[582:866,745:1045]=255; im[884:948,20:1050]=255; im[650:850,370:378]=o[700,374]; cv2.imwrite(A+"nw.png",im)
nw=G(40,113,300,24,"<i>$2.75</i> № 329")+G(735,115,300,24,"<i>6 ГРУДНЯ 1993</i>","text-align:right")+G(34,152,1004,53,"<i>ПОБИТО РЕКОРД ІЗ ПОЇДАННЯ ХОТДОГІВ</i>","letter-spacing:-2.6px;white-space:nowrap;transform:scaleY(1.1)")
nw+=G(45,214,340,14,"НОРМ ЧОМПСЬКИЙ і РІЧАРД РОДЕРІК","font-weight:700")+G(44,234,336,17,"Грем Фергюсон установив новий рекорд: він дивом проковтнув шістдесят два хотдоги лише за вісім хвилин. Попередній рекорд, шістдесят, теж був його.<br><br>Корінний лос-зоранджелесець Грем їсть хотдоги з трьох років. «Я просто люблю хотдоги, - сказав він нам в ексклюзивному інтерв’ю. - Вони дуже смачні».<br><br>Але юне обдарування надихають не лише хотдоги. «Сподіваюся, мої досягнення подарують лос-зоранджелесцям національну гордість. Наш народ пережив стільки ненависті й страждань. Це неправильно». <i>стор. 2</i>",lh=1.17)
nw+=G(42,583,690,37,"<i>Окупація Яргославії «йде добре»</i>","font-weight:700;letter-spacing:-.5px;white-space:nowrap")+G(47,626,340,14,"ДЖЕЙ ДІ ТЕРМОНД і БЕНДЖАМІН РАССЕЛЛ","font-weight:700")
nw+=G(45,646,320,16.5,"За словами сержанта ZDF Білла Кейлі, окупація Яргославії «йде дуже добре». «Ніяких воєнних злочинів точно немає. Усе просто чудово».<br><br>Справи йдуть добре від самого вторгнення в Яргославію лише місяць тому: війська ZDF швидко захопили її і не скоїли жодного воєнного злочину. На рідкісний випадок (імовірність близька",lh=1.18)
nw+=G(390,646,338,16.5,"до нуля), якщо вони <i>все ж</i> були, Кейлі запевнив, що на те є вагомі причини: наприклад, солдата злегка налякав цивільний.<br><br>Внутрішнє розслідування розвідки Зорана підтвердило: воєнних злочинів не було, хвилюватися нема про що. Брехати незаконно, а отже, цим звітам можна повністю довіряти. <i>стор. 3</i>",lh=1.18)
nw+=G(757,583,285,22,"<i>Приватна пенсійна програма Лос-Зоранджелеса збанкрутувала</i>","font-weight:700",1.05)+G(757,655,285,13,"АДАМ О’ДОННЕЛЛ","font-weight:700")+G(757,672,285,16.5,"Приватна пенсійна програма (<b><i>lzppp.com</i></b>) оголосила сьогодні про банкрутство: їй нічим повернути гроші учасникам. <i>стор. 10</i>",lh=1.12)
nw+='<div style="position:absolute;left:772px;top:749px;width:244px;height:4px;background:#999"></div>'+G(757,755,285,20,"<i>НЕКРОЛОГИ ДНЯ</i>","font-weight:700")+G(757,779,287,16,"Колишнього журналіста «Лос-Зоранджелес Таймс» <b>Джеррі Вебба</b> сьогодні вранці знайдено мертвим. Перед смертю він вів блог <b><i>bigleeks.net</i></b>. <i>стор. 7</i>",lh=1.15)
nw+=G(30,888,1015,37,"<span style='color:#9a9a20'>КНИГИ:</span> Блискучі доводи Чорана про зоранастризм <i style='font-size:28px'>стор. 14</i>","letter-spacing:-1px;white-space:nowrap")
J.append(("news_report@1066x950",bgd("nw.png",1066,950,nw),1066,950))
# cv / resume
pk="color:#d82858"
cv=f"""<div style="width:816px;height:972px;background:#fff;padding:42px 44px;font:500 23px/25px G;-webkit-text-stroke:.3px #000"><table style="border-spacing:0"><tr><td style="width:120px">Ім’я:<td>Zoran PonziScam<tr><td style="vertical-align:top">Адреса:<td>794 Central Park Road<br>New York, New York<tr><td>Дім:<td>(917)-636-1742<tr><td>Офіс:<td>(917)-982-7473</table>
<div style="margin-top:22px;border-bottom:3px solid #000;padding-bottom:6px;font-style:italic">Дякуємо за заявку на вакансію <span style="{pk};font-style:normal">sss.gov/jobs/8495</span>.<br>Нижче напишіть, чому нам варто взяти саме вас.</div>
<div style="margin-top:18px">Коли батько вперше розповів мені, що він і його предки служили одному з надтаємних товариств, які частково керують світом з-за лаштунків, я одразу зрозумів своє покликання: служити законним правителям людства.</div><div style="margin-top:9px">Цьому я і присвятив кар’єру. Я роками вивчав усе про ваш вид і старанно трудився, щоб у кожного з вас було все необхідне, щоб залишатися на вершині тваринного світу.</div><div style="margin-top:9px">Тому я подаю заявку на посаду ТОТАЛІТАРНОГО ДИКТАТОРА: певен, на цій посаді я зможу служити вам найкраще.</div><div style="margin-top:24px">З повагою,</div><div style="margin-top:14px"><i>Zoran PonziScam</i></div></div>"""
J.append(("cv@816x972",cv,816,972))
hd=lambda t,y:f'<div style="position:absolute;left:34px;top:{y}px;width:752px;height:42px;border-top:3px solid #222;border-bottom:3px solid #222;text-align:center;font:600 26px/34px G">{t}</div>'
B_=lambda y,t:G(262,y,520,20,"• "+t).replace("'Liberation Serif'","G")
g=lambda *a,**k:G(*a,**k).replace("'Liberation Serif'","G")
rs='<div style="width:816px;height:972px;background:#fff;position:relative;-webkit-text-stroke:.3px #000">'+g(42,16,400,29,"Zoran PonziScam")+g(42,50,400,21,"794 Central Park Road<br>New York, New York")+g(500,50,284,21,"Дім: (917)-636-1742<br>Офіс: (917)-982-7473","text-align:right")+hd("ПРО СЕБЕ",109)+g(46,160,730,22,"Досвідчений керівник, багато років у вищому управлінні. Глибоко розумію, що потрібно різним видам у повсякденному житті.")
rs+=hd("ДОСВІД РОБОТИ",229)+g(36,286,180,22,"1940 - досі<br><i style='font-size:17px'>New York, New York</i>")+g(224,284,560,25,f"PonziScam - <i style='font-size:21px;{pk}'>ponziscam.com</i>")+g(224,316,560,22,"<i>Генеральний директор</i> <span style='font-size:20px'>(1985 - досі)</span>")+B_(344,"Керував однією з найбільших інвестиційних<br>&nbsp; компаній світу, розширив бізнес на 12%")
rs+=g(228,400,560,22,"<i>Син генерального директора</i> <span style='font-size:20px'>(1940 - 1985)</span>")+B_(430,"З’явився на світ на 30% ефективніше за решту<br>&nbsp; немовлят у пологовому")+B_(480,"Моє перше слово було складнішим, ніж у 99,9%<br>&nbsp; однолітків (<i>«феноменологія»</i>)")+B_(530,"На 300% знизив тривогу родини за те, хто<br>&nbsp; успадкує компанію")
rs+=g(40,592,180,22,"1979 - 1985<br><i style='font-size:17px'>New York, New York</i>")+g(226,588,560,25,f"Pet Pals Clinic - <i style='font-size:21px;{pk}'>petpalsclinic.com</i>")+g(226,621,560,22,"<i>Ветеринар</i> <span style='font-size:20px'>(1979 - 1985)</span>")+B_(650,"Врятував від смерті безліч тварин: їхня тривалість<br>&nbsp; життя зросла мінімум на 10 000% (а то й більше)").replace("20px/1.2","19px/1.25")+B_(700,"Розповідав людям про здоров’я тварин: писав<br>&nbsp; посібники на сайті клініки, зокрема про ваш вид.")+B_(752,"Працював так добре, що одного разу мені довірили<br>&nbsp; лікувати людей!")
rs+=hd("ОСВІТА",818)+g(44,868,700,25,"Академія SSS для обдарованих людей")+g(44,900,700,21,"Бакалавр біології &nbsp; &nbsp; &nbsp; - <i>червень 1975</i>")+g(44,926,740,19,"<i>Премія «Розумна людина» за успіхи в навчанні (1975)</i>")+"</div>"
J.append(("resume@816x972",rs,816,972))
# warrants
WR={2:("841399",f"за обвинуваченням у крадіжці смачного сендвіча, на порушення статті {B('4 LZ MC 9(a)')}, яка забороняє {B('КРАДІЖКУ ОСОБИСТОГО МАЙНА ГРОМАДЯНИНА ЛОС-ЗОРАНДЖЕЛЕСА НА СУМУ ДО ТРЬОХ ДОЛАРІВ.')}"),
3:("841400",f"за обвинуваченням у тому, що людина не звільнила номер готелю вчасно, на порушення статті {B('19 LZ MC 144(c)')}, яка забороняє {B('НЕЗАКОННО ПЕРЕБУВАТИ В ПРИВАТНИХ ВОЛОДІННЯХ ГРОМАДЯНИНА ЛОС-ЗОРАНДЖЕЛЕСА.')}"),
4:("841401",f"за обвинуваченням у тому, що людина поклала ананас на піцу, на порушення {B('GCIV Art. 89')}, яка забороняє {B('ВИКОРИСТОВУВАТИ ЇЖУ ЯК ЗБРОЮ ТЕРОРУ.')}"),
5:("841402",f"за обвинуваченням у тому, що людина не залишила гарний відгук на rateyourdictator.gov, на порушення статті {B('1 LZ MC 1(a)')}, яка забороняє {B('БЕЗПІДСТАВНИЙ НАКЛЕП НА ПОВАЖНОГО ГРОМАДЯНИНА.')}"),
6:("841403",f"за обвинуваченням в убивстві <b style='font-weight:600;font-style:italic'>xCalibur32</b> у The Legends of New Hampshire, на порушення статті {B('158 LZ MC 108(c)')}, яка забороняє {B('УМИСНЕ ВБИВСТВО ВІРТУАЛЬНОГО ПЕРСОНАЖА ГРАВЦЯ.')}"),
7:("841404",f"за обвинуваченням у тому, що людина писала повідомлення під час занять в університеті Лос-Зоранджелеса, на порушення статті {B('189 LZ MC 11(a)')}, яка забороняє {B('ПОРУШУВАТИ СПОКІЙ МОБІЛЬНИМ ТЕЛЕФОНОМ.')}")}
for k,(n,b) in WR.items(): J.append((f"{k}@1024x879",war(n,b),1024,879))
w8=war("316290",f"<div style='line-height:58px'>за обвинуваченням у тому, що людина очолила план обману мільйонів людей за допомогою закритої інформації, на порушення статті {B('936 LZ MC 84(c)')}, яка забороняє {B('ЗМОВУ ЗАРАДИ ВЕЛИКОГО ФІНАНСОВОГО ШАХРАЙСТВА.')}</div>")
J.append(("8@2048x1757",w8,1024,879))
w10=war("01",f"<div style='position:absolute;left:0;top:0;width:406px;text-align:right'>за обвинуваченням, що його гра</div><div style='position:absolute;left:572px;top:0'>, стаття {B('1211 DC CIC 01(a)')}</div><div style='position:absolute;left:0;top:60px;width:900px'>яка забороняє {B('НАОДИНЦІ РОЗРОБЛЯТИ ВІДЕОІГРИ.')}</div>").replace("ФОРМА MC 442 - Ордер на арешт за ДРІБНІ ЗЛОЧИНИ","ФОРМА DC 3950130 - Ордер на арешт за ЦИФРОВІ ЗЛОЧИНИ").replace("ПОЛІЦІЯ ЛОС-ЗОРАНДЖЕЛЕСА","ПОЛІЦІЯ МІСТА БЕЗ ЗЛОЧИННОСТІ").replace("Відділ дрібних злочинів","Відділ цифрових злочинів").replace("ЗА ДРІБНИЙ ЗЛОЧИН","ЗА ЦИФРОВИЙ ЗЛОЧИН")
J.append(("10@1024x879",w10,1024,879))
wm=war("",f"за заявою про те, що він {B('СКОЇВ ЗЛОЧИН.')}").replace("ФОРМА MC 442 - Ордер на арешт за ДРІБНІ ЗЛОЧИНИ","ФОРМА RC 182 - Ордер на арешт за ЗАЯВОЮ").replace("Справа № ","").replace("Відділ дрібних злочинів","Відділ особливих злочинів").replace("ЗА ДРІБНИЙ ЗЛОЧИН","ЗА ЗАЯВОЮ ПРО ЗЛОЧИН")
J.append(("-1@2048x1757",wm,1024,879))
# notepad 9
im=cv2.imread(A+"arrest warrants__9.png")[:,:,:3]; f=im.astype(int); r,g_,b=f[:,:,2],f[:,:,1],f[:,:,0]; k=1.6
z=np.zeros(im.shape[:2],np.uint8); z[int(170*k):int(258*k),int(115*k):int(300*k)]=1; m1=((r-g_)>40)&(z>0); z[:]=0; z[int(265*k):int(500*k),int(90*k):int(530*k)]=1; m2=((g_-r)>10)&((b-r)>60)&(z>0)&(r<120)
m=cv2.dilate((m1|m2).astype(np.uint8),np.ones((7,7),np.uint8)); pap=im[400,1000].tolist(); ys,xs=np.where(m>0); im[ys,xs]=im[ys,75]; cv2.imwrite(A+"n9.png",im)
o9=T(180,276,46,"ІМ’Я: ","#d83c34","N",0)+T(180,356,46,"ПАРОЛЬ:","#d83c34","N",0)+T(130,470,104,"РОЗКРИЙ","#2068b0","N",-5,"-webkit-text-stroke:3px #2068b0")+T(250,590,104,"ПРАВДУ!!!","#2068b0","N",-4,"-webkit-text-stroke:3px #2068b0;border-bottom:8px solid #2068b0")
o9+='<div class=a style="left:60px;top:8px;width:820px;height:44px;background:rgb(%d,%d,%d);font:32px/46px G">ПОЛІЦІЯ ЛОС-ЗОРАНДЖЕЛЕСА</div>'%tuple(pap[::-1])
J.append(("9@1024x879",bgd("n9.png",1024,879,o9),1024,879))
J+=[("0@1024x879",W0,1024,879),("1@1024x879",W1,1024,879),("id_card@700x460",ID,700,460),("clue@700x516",CL,700,516),("victim@512x512",VI,512,512),("submit button@512x58",SUB,512,58)]
render(J,EVIDENCE_CSS,transparent=("submit button@512x58","id_card@700x460"))

# YOU DIED : drawn under the finger
for nm in("screenshot","screenshot - copy"):
    im=cv2.imread(A+E2%(6,nm))[:,:,:3]; f=im.astype(int); r,g_,b=f[:,:,2],f[:,:,1],f[:,:,0]; reg=np.zeros(r.shape,bool); y0,y1=(270,385) if nm=="screenshot" else (180,330); reg[y0:y1,250:]=1
    red=(g_<40)&(b<40)&reg; im[red]=0; lay=Image.new("RGB",(797,558),0); ft=ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",88); ys,xs=np.where((r>90)&(g_<30)&(b<30)&reg)
    ImageDraw.Draw(lay).text(((xs.min()+xs.max())//2,(ys.min()+ys.max())//2),"ТИ ПОМЕР",font=ft,fill=(139,0,0),anchor="mm"); L=np.array(lay)[:,:,::-1]; ok=red; im[ok]=np.maximum(im[ok],L[ok]); cv2.imwrite(OUT+nm+"@797x558.png",im)

# thumbnails
icon(0,"clue@700x516","clue",(6,6,125.7,93.7))
icon(1,"id_card@700x460","id_card",(6,12.3,126.3,87.6),crop=(23,21,681,435))
icon(2,"victim@650x563","victim",(0,0,130,100))
for i,bx in((1,(44,2,91,96)),(2,(44,2,91,96)),(3,(42,2,89,94)),(4,(43.7,2,91,96))): icon(3,f"brochure_{i}@450x900",f"brochure_{i}",bx)
icon(3,"photo_back@1000x556","photo_back",(8,21,124,89)); icon(4,"business_card@695x459","business_card",(6.7,9.7,126,86)); icon(4,"horrible_crime@761x559","horrible_crime",(9,4,126,89)); icon(5,"post_it@700x532","post_it",(9,4,126,89))
icon(6,"screenshot@797x558","screenshot",(9,4.5,128,87)); icon(6,"stolen_weapon@700x664","stolen_weapon",(18,0,115,92))
for i in(1,2,3,4): icon(7,f"texts_page_{i}@600x717",f"texts_page_{i}",(27,0,106,94))
icon(8,"news_report@1066x950","news_report",(15,0,119,94)); icon(9,"cv@816x972","cv",(30,0,102,92)); icon(9,"resume@816x972","resume",(30,0,101,92))
