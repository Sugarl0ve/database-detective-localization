# Evidence pictures, arrest warrants and their thumbnails
from draw import *

def war(no,body): return f"""<div style="background:#fff;width:1024px;height:879px;font:27px/60px G;position:relative">
<div class=a style="left:62px;top:28px;font:20px/28px G">ФОРМА MC 442 - Ордер на арест за МЕЛКИЕ ПРЕСТУПЛЕНИЯ</div><div class=a style="right:55px;top:28px;font:20px/28px G">Дело № {no}</div>
<div class=a style="left:62px;top:56px;width:909px;height:7px;border-top:3px solid #000;border-bottom:2px solid #000"></div>
<div class=a style="left:0;width:1024px;text-align:center;top:80px;font:36px/42px G">ПОЛИЦИЯ ЛОС-ЗОРАНХЕЛЕСА</div><div class=a style="left:0;width:1024px;text-align:center;top:142px;font:32px/42px G">Отдел мелких преступлений</div>
<div class=a style="left:0;width:1024px;text-align:center;top:226px;font:600 46px/54px G">ОРДЕР НА АРЕСТ</div><div class=a style="left:0;width:1024px;text-align:center;top:278px;font:600 27px/34px G">ЗА МЕЛКОЕ ПРЕСТУПЛЕНИЕ</div>
<div class=a style="left:72px;top:378px;font-size:29px"><span style="font-weight:600">ПРИКАЗЫВАЕМ</span> арестовать</div><div style="position:absolute;left:72px;top:438px;width:900px">{body}</div>
<div class=a style="left:66px;top:675px;width:909px;height:7px;border-top:2px solid #000;border-bottom:3px solid #000"></div></div>"""
B=lambda s:f'<span style="font-weight:600">{s}</span>'
W0=war("841397",f"по обвинению в том, что на тротуаре на углу Бликер-стрит и Сентрал-Парк-роуд остались капли синей краски, в нарушение статьи {B('48 LZ MC 447(b)')}, которая запрещает {B('ВАНДАЛИЗМ В ШТАТЕ ЛОС-ЗОРАНХЕЛЕС.')}")
W1=war("841398",f"по обвинению в том, что рядом с начальной школой Лос-Зоранхелеса были брошены личные вещи, в нарушение статьи {B('48 LZ MC 447(a)')}, которая запрещает {B('МУСОРИТЬ НА ТЕРРИТОРИИ ШТАТА ЛОС-ЗОРАНХЕЛЕС.')}")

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
{f(56,32,340,34,"Начальная школа",33)}{f(56,66,340,35,"Лос-Зоранхелеса",33)}{f(260,122,74,22,"Имя:",18)}
{f(260,151,250,24,f"Район: <span style='color:{rd}'>Залив Бедности</span>",18)}{f(260,177,260,29,f"Достаток: <span style='color:{rd}'>крайне бедная</span>",18)}{f(260,207,260,28,f"Оценка доброты: <span style='color:{rd}'>10/10</span>",18)}
{f(260,256,300,24,f"Принята на работу: <span style='color:{rd}'>1980 10 24</span>",18)}{f(260,282,300,24,f"Дата рождения: <span style='color:{rd}'>1926 06 17</span>",18)}
<div class=a style='left:58px;top:101px;width:481px;height:6px;background:#eab308'></div><div class=a style='left:58px;top:107px;width:481px;height:6px;background:#e3dbab'></div>{f(320,325,330,23,"ГЛАЗА <span style='color:#111'>GRN (зелёные)</span>",18)}{f(320,349,330,23,"ВЕС <span style='color:#111'>110 фунтов</span> &nbsp; РОСТ <span style='color:#111'>61 дюйм</span>",18)}
{f(54,350,206,24,"Воспитательница",18,al="center")}{f(380,392,288,32,"КАРТА УЧИТЕЛЯ",28,al="right")}</div>"""
CL=f"""<div style="width:700px;height:516px;background:url(clue_bg.png);position:relative;color:#e03a08;font-family:N"><div class=a style="left:62px;top:16px;font-size:84px;line-height:84px;transform:rotate(-4deg);-webkit-text-stroke:3px #e03a08">ВАНДАЛИЗМ!!!</div><div class=a style="left:318px;top:402px;font-size:74px;line-height:72px;transform:rotate(-8deg);-webkit-text-stroke:3px #e03a08;border-bottom:7px solid #e03a08">НЕЗАКОННО!!!</div></div>"""
VI=f"""<div style="width:512px;height:512px;background:url(victim_bg.png);position:relative;color:#fff;font-family:N"><div class=a style="left:44px;top:38px;font-size:54px;line-height:54px;transform:rotate(-14deg);-webkit-text-stroke:2px #fff">ЗЕМЛЯ</div><div class=a style="left:192px;top:20px;font-size:21px;transform:rotate(-12deg)">(после мусора)</div><div class=a style="left:326px;top:28px;font-size:27px;line-height:30px;transform:rotate(-6deg)">СЛЁЗЫ из-за<br><span style="font-size:37px;line-height:38px;border-bottom:3px solid #fff">МУСОРА!!</span></div></div>"""
SUB=f"""<div style="width:512px;height:58px;position:relative;background:transparent"><div class=a style="left:2px;top:2px;width:508px;height:54px;border:4px solid #fff;color:#fff;text-align:center;font:600 29px/44px G">ОТПРАВИТЬ ОРДЕР НА АРЕСТ</div></div>"""

# ---- cases 3 to 10
J=[]
dark=lambda r,g,b:(r+g+b)<330
E2="evidence__%s__clues__%s.png"
# case 3: gravestone
clean(E2%(2,"victim"),"v2.png",[(228,102,420,134)],lambda r,g,b:(r+g+b)<330,3,3)
J.append(("victim@650x563",bgd("v2.png",650,563,T(236,106,24,"~ до новых обедов ~","#111","N",-2,w=180,al="center")),650,563))
# brochure 1
W="#fff";BL="#5365aa";q=lambda x,y,w,h,c=BL:f'<div class=a style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{c}"></div>'
br1=q(0,112,450,38,W)+T(0,112,25,"ПРАЗДНИК БЮРОКРАТИИ","#4a62c8","PF",st="font-weight:700",w=450,al="center")
br1+=q(5,198,268,72)+q(5,270,298,55)+q(5,318,325,27)+q(5,353,440,67)+T(8,200,24,"ОСОБЫЙ ГОСТЬ",W,"PF",st="font-weight:700")+T(20,236,25,"Джим <i>(сотрудник DMV)</i>",W)
br1+=T(12,272,19,"• Послушайте его захватывающие<br>&nbsp; рассказы о том, как он разбирает<br>&nbsp; акты об изъятии и регистрации судов.",W)+T(12,350,19,"• Вы не поверите, как он сортирует<br>&nbsp; отчёты о списанных автомобилях!",W)+T(350,396,14,"(по алфавиту)",W)
br1+=q(105,430,340,40)+q(140,470,310,95)+T(150,434,24,"В ПРОГРАММЕ",W,"PF",st="font-weight:700")+T(150,470,24,"стояние в очереди<br>стояние в очереди <span style='font-size:16px'>(снова)</span><br>стояние в очереди <span style='font-size:16px'>(в третий раз)</span>",W,lh=1.27)
br1+=q(232,580,215,75)+T(215,584,19,"ЗНАКОМСТВО<br>С ФАНАТАМИ<br>БЛАНКОВ!!!",W,"PF",st="font-weight:700",w=228,al="right")
br1+=q(0,716,450,82,W)+T(0,722,27,"узнайте, что такое<br><b>настоящая бюрократия</b>.","#4a62c8",w=450,al="center")
br1+=q(0,802,450,95)+T(0,808,18,"29 ИЮНЯ 13:00-16:00 / HSUCENTER, КОМНАТА 112",W,w=450,al="center")+T(0,833,23,"<i>принеси больше всех бланков<br>и получи шанс подписать документы.</i>",W,w=450,al="center")
J.append(("brochure_1@450x900",bgd(E2%(3,"brochure_1"),450,900,br1),450,900))
# brochure 2 : rebuild gradient, keep the lamps
im=cv2.imread(A+E2%(3,"brochure_2"))[:,:,:3]; bg=np.repeat(im[882:883],900,0).copy()
for x0,y0,x1,y1 in [(20,10,445,232),(45,360,165,500),(45,500,150,520),(280,570,410,722),(130,424,216,486),(230,577,296,622)]: bg[y0:y1,x0:x1]=im[y0:y1,x0:x1]
cv2.imwrite(A+"b2.png",bg); gl="color:#e8f040;font-style:italic;font-weight:700;text-shadow:0 0 8px #ffff90,0 0 3px #ff8"
b2=T(0,232,22,"<i>29 июня с 14 до 17, HsuCenter 111</i>",W,w=450,al="center")+T(22,268,29,"смотри, как <span style='font-family:R;%s'>ГОРЯЧИЕ</span> лампы"%gl,W)+T(150,303,31,"НЕ ГАСНУТ",W,"R",st=gl)
b2+=T(205,386,30,"какие",W)+T(225,421,31,"ИЗГИБЫ!",W,"R",st=gl)+T(165,496,28,"<i>с ароматом клубники</i>","#ffb0c8",st="letter-spacing:-.5px")+T(28,592,30,"какой",W)+T(20,630,29,"БОЛЬШОЙ ВЕРХ!",W,"R",st=gl+";letter-spacing:-1px")
b2+=T(40,716,28,"<i>лёгкий вкус малины</i>","#b0b8ff")+T(0,786,22,"принеси больше всех ламп и получи<br>шанс забрать домой одну из красоток*.",W,w=450,al="center",lh=1.3)
J.append(("brochure_2@450x900",bgd("b2.png",450,900,b2),450,900))
# brochure 3
grn=lambda r,g,b:((g-r)>25)&(g<175)
im=cv2.imread(A+E2%(3,"brochure_3"))[:,:,:3]; cream=im[60,440].tolist()
clean(E2%(3,"brochure_3"),"b3.png",[(128,150,446,184),(276,262,300,300),(298,238,398,324),(398,272,424,329),(125,380,300,420),(125,622,308,668),(5,782,442,885)],lambda r,g,b:(r+g+b)<420,5,4)
im=cv2.imread(A+"b3.png"); im[198:290,8:174]=im[190,150]; im[290:318,8:158]=im[190,150]; cv2.imwrite(A+"b3.png",im)
b3=T(150,150,27,"<i>гладкая кожа навсегда</i>","#111")+T(14,198,24,"29 июня<br><i>с 12 до 15</i><br>HsuCenter<br><i>комната 113</i>","#3f8a58",lh=1.18)+T(296,250,23,"<i>старикам<br>натирание<br>бесплатно!</i>","#111",rot=9,w=125,al="center",lh=1.0)
b3+=T(130,392,27,"будь влажным","#111",rot=-2,w=175,al="center")+T(128,632,27,"будь счастлив","#111",rot=-2,w=180,al="center")+T(6,784,25,"Принёс <i>больше всех лосьона?</i>","#111")+T(60,816,25,"Выиграй ощущение","#111")+T(110,848,26,"<i>временного счастья!!!</i>","#111")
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
b4+=T(28,338,54,"DUMBCON",Y,"R",30,R7)+T(32,404,28,"HSUCENTER 114",Y,"R",31,R7)+T(12,440,27,"29 ИЮНЯ 15:00-18:00",Y,"R",31,R7+";letter-spacing:-1.5px")
b4+=T(238,592,19,"ПРИНЕСИ БОЛЬШЕ<br>ВСЕХ ГАНТЕЛЕЙ<br>И ВЫИГРАЙ ПРИЗ",Y,"R",-38,R7,lh=1.12)
b4+=T(6,722,21,"узнай, как Пэт<br>ИЗМЕНИЛСЯ","#000","R",-37,"font-weight:700;font-style:italic;letter-spacing:-1px")+T(300,660,17,"Всего 12 лет<br>по нашей простой<br>программе из<br>7340 шагов!","#000","R",-9,"font-weight:700;font-style:italic;letter-spacing:-.6px")+T(344,848,19,"вода<br>бесплатно!","#000","R",0,"font-weight:700;font-style:italic;letter-spacing:-.8px")
J.append(("brochure_4@450x900",bgd("b4.png",450,900,b4),450,900))
# diary
clean(E2%(3,"suspect_diary"),"dy.png",[(100,45,470,130),(100,130,545,205),(100,190,722,372),(100,375,722,600),(100,600,490,745),(490,600,548,628),(605,620,716,716),(515,540,563,582)],lambda r,g,b:(r+g+b<640)&~((r>200)&(g>150)&(b<200)),5,3,(253,254,254))
im=cv2.imread(A+"dy.png"); o=cv2.imread(A+E2%(3,"suspect_diary"))[:,:,:3]; im[520:606,564:640]=o[520:606,564:640]; im[632:745,490:626]=o[632:745,490:626]; im[622:671,603:640]=(254,254,253); im[50:165,540:665]=o[50:165,540:665]; cv2.imwrite(A+"dy.png",im)
d=T(112,58,54,"дорогой дневник.","#111","N",-1,"-webkit-text-stroke:1px #111")+T(112,136,37,"сегодня мне было грустно.","#111","N",-1.5)+T(112,204,37,"Я не выиграл <u>ни одного</u> конкурса!","#111","N",-1.5)
d+=T(112,270,35,"Один я <u>мог</u> бы выиграть, но пришёл<br>слишком поздно и <u>не попал туда</u>!","#111","N",-1.5,lh=1.3)
d+=T(112,396,33,"а на другом съезде было битком!<br>Я даже не смог <u>ВОЙТИ</u>! Я глянул:<br>там было больше 300 человек!!!","#111","N",-1.5,lh=1.28)+T(112,546,34,"Это <span style='color:#f02020'>ОПАСНО ПРИ ПОЖАРЕ</span>!!!","#111","N",-1.5)
d+=T(112,604,32,"Зато на двух съездах, где я<br>побывал, было весело.","#111","N",-1,lh=1.25)+T(114,694,31,"и ещё умерла моя песчанка","#111","N",-1)+T(642,626,24,"Дороти<br>R.I.P. :(","#111","N",28)
J.append(("suspect_diary@800x825",bgd("dy.png",800,825,d),800,825))
# photo back
clean(E2%(3,"photo_back"),"pb.png",[(70,90,805,342),(70,340,520,400),(672,315,815,412)],lambda r,g,b:(r+g+b)<640,7,5)
pb=T(84,236,46,"я со всеми вещами со съездов,<br>кроме гантелей: их у меня было<br>ровно столько, сколько в среднем~","#4a4c4a","N",-11,lh=1.18)+T(680,350,28,"столько<br>вещей!!","#4a4c4a","N",-14,lh=1.05)
J.append(("photo_back@1000x556",bgd("pb.png",1000,556,pb),1000,556))
# business card
clean(E2%(4,"business_card"),"bc.png",[(22,24,122,178),(554,18,664,126)],dark,7,5)
bc=T(24,28,24,"ФРУКТЫ<br>И ПИЦЦА<br>В ОДНОМ<br>МЕСТЕ.","#111","N",-2,"-webkit-text-stroke:.8px #111",lh=1.35)+T(556,22,21,"САЛФЕТКИ И<br>ТРУБОЧКИ<br>БЕСПЛАТНО","#111","N",2,"-webkit-text-stroke:.8px #111",w=112,al="center",lh=1.4)
J.append(("business_card@695x459",bgd("bc.png",695,459,bc),695,459))
# crime photo
clean(E2%(4,"horrible_crime"),"hc.png",[(538,8,761,84),(560,84,761,196)],lambda r,g,b:(r+g+b)<230,7,5)
im=cv2.imread(A+"hc.png"); im[0:200,751:761]=255; im[0:10]=255; cv2.imwrite(A+"hc.png",im)
hc=T(566,24,50,"МЕНЯ НЕ<br>ОСТАНО-<br>ВИТЬ","#111","N",-6,"-webkit-text-stroke:2px #111",lh=1.0)
J.append(("horrible_crime@761x559",bgd("hc.png",761,559,hc),761,559))
# post-it
clean(E2%(5,"post_it"),"pi.png",[(180,130,362,224),(190,240,475,332)],lambda r,g,b:(r-g>60)&(r>170),7,5)
pi=T(226,156,30,"имя:","#e0401c","N",-4)+T(226,190,30,"пароль:","#e0401c","N",-4)+T(196,256,37,"НИКОМУ НЕ ГОВОРИ","#e0401c","N",-4,"border-bottom:4px solid #e0401c;letter-spacing:-.5px")
J.append(("post_it@700x532",bgd("pi.png",700,532,pi),700,532))
# weapon drawing
clean(E2%(6,"stolen_weapon"),"sw.png",[(372,5,700,126),(372,126,470,132),(470,120,700,155),(384,262,480,312),(440,290,700,475)],lambda r,g,b:(r+g+b)<700,5,3,(255,255,255))
sw=T(385,40,52,"МОЁ<br>&nbsp; ОРУЖИЕ","#111","CV",8,lh=.9)+T(415,290,64,"ВОР!!","#111","CV",24)
J.append(("stolen_weapon@700x664",bgd("sw.png",700,664,sw),700,664))
# phone messages
def ph(rows):
    h='<div style="width:600px;height:717px;background:#fff;position:relative;font:500 32px/30px PX;letter-spacing:.5px"><div style="position:absolute;left:0;top:0;width:600px;height:77px;overflow:hidden;background:url(\'evidence__7__clues__texts_page_1.png\')"><div class=a style="left:130px;top:10px;width:350px;height:60px;background:#000;color:#fff;font:700 38px/56px PX;text-align:center">Сообщения</div></div><div style="padding:0 16px;position:absolute;top:84px;left:0;width:600px">'
    for k,t in rows:
        if k=="d": h+=f'<div style="text-align:center;margin:4px 0 3px">—— {t} ——</div>'
        elif k=="w": h+=f'<div style="color:#b01010;font-weight:700;margin-top:3px">чудик из группы</div><div>{t}</div>'
        else: h+=f'<div style="text-align:right"><div style="color:#2040d8;font-weight:700">я</div>{t}</div>'
    return h+'</div><div style="position:absolute;left:0;top:647px;width:600px;height:70px;background:#000;color:#fff;font:700 40px/64px PX;padding:0 16px;display:flex;justify-content:space-between"><span>Ответить</span><span>Назад</span></div></div>'
pg4=[[("d","2 МАЯ"),("w","Привет, а у нас в этом семестре<br>два общих предмета, ха-ха"),("m","С ума сойти<br>ну у меня дел полно"),("w","ого, ну ладно :P"),("d","5 МАЯ"),("w","Слушай, а страница, где смотреть<br>предметы, поменялась?"),("m","Вроде нет<br>всё там же, LZU.edu")],
[("d","27 МАЯ"),("w","Привет, что ты нарисовала<br>для проекта"),("m","WTF, зачем тебе"),("w","просто ищу вдохновение :)"),("m","kys"),("w","Спасибо за совет"),("d","1 ИЮНЯ"),("w","WYA<br>НА ГЛАВНОЙ СТРАНИЦЕ?!?")],
[("d","28 ИЮНЯ"),("w","у тебя в домашке вышло A, C, B?"),("m","Да, у меня так же"),("w","круто, у человека, который сидит<br>рядом в моём ряду, так же.<br>У неё балл за тест больше,<br>чем у нас ВМЕСТЕ ВЗЯТЫХ!!"),("m","Это не так уж трудно<br>Особенно с твоим баллом"),("w","Эй, я был МЕНЬШЕ ЧЕМ НА ПОЛОВИНЕ<br>занятий. отстань от меня!!")],
[("d","30 ИЮНЯ"),("w","asdf"),("m","погоди, ты это отправил<br>прямо во время занятия?<br>ты в курсе, что это незаконно?!?"),("w","а?<br>о нет<br>НЕТ СТОЙ<br>ПРОСТИ<br>ЭТО СЛУЧАЙНО<br>ПОЖАЛУЙСТА НЕ СДАВАЙ МЕНЯ<br>Я СДЕЛАЮ ЧТО УГОДНО<br>НЕ НАДО!!<br>I LMAO!! PLZ")]]
for i,p in enumerate(pg4): J.append((f"texts_page_{i+1}@600x717",ph(p),600,717))
# newspaper
G=lambda x,y,w,s,t,st="",lh=1.2: f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;font:{s}px/{lh} \'Liberation Serif\';{st}">{t}</div>'
im=cv2.imread(A+E2%(8,"news_report"))[:,:,:3]; o=im.copy(); im[112:142,30:1045]=255; im[156:560,30:388]=255; im[156:213,30:1045]=255; im[582:866,30:733]=255; im[582:866,745:1045]=255; im[884:948,20:1050]=255; im[650:850,370:378]=o[700,374]; cv2.imwrite(A+"nw.png",im)
nw=G(40,113,300,24,"<i>$2.75</i> № 329")+G(735,115,300,24,"<i>6 ДЕКАБРЯ 1993</i>","text-align:right")+G(34,152,1004,53,"<i>ПОБИТ РЕКОРД ПО ПОЕДАНИЮ ХОТ-ДОГОВ</i>","letter-spacing:-2.6px;white-space:nowrap;transform:scaleY(1.1)")
nw+=G(45,214,340,14,"НОРМ ЧОМПСКИЙ и РИЧАРД РОДЕРИК","font-weight:700")+G(44,234,336,17,"Грэм Фергюсон установил новый рекорд: он чудом проглотил шестьдесят два хот-дога всего за восемь минут. Прежний рекорд, шестьдесят, тоже был его.<br><br>Коренной лос-зоранхелесец Грэм ест хот-доги с трёх лет. «Я просто люблю хот-доги, - сказал он нам в эксклюзивном интервью. - Они очень вкусные».<br><br>Но юное дарование вдохновляют не только хот-доги. «Надеюсь, мои достижения подарят лос-зоранхелесцам национальную гордость. Наш народ пережил столько ненависти и страданий. Это неправильно». <i>стр. 2</i>",lh=1.17)
nw+=G(42,583,690,37,"<i>Оккупация Яргославии «идёт хорошо»</i>","font-weight:700;letter-spacing:-.5px;white-space:nowrap")+G(47,626,340,14,"ДЖЕЙ ДИ ТЁРМОНД и БЕНДЖАМИН РАССЕЛ","font-weight:700")
nw+=G(45,646,320,16.5,"По словам сержанта ZDF Билла Кейли, оккупация Яргославии «идёт очень хорошо». «Никаких военных преступлений точно нет. Всё просто прекрасно».<br><br>Дела идут хорошо с самого вторжения в Яргославию всего месяц назад: войска ZDF быстро захватили её и не совершили ни одного военного преступления. На редкий случай (вероятность близка",lh=1.18)
nw+=G(390,646,338,16.5,"к нулю), если они <i>всё же</i> были, Кейли заверил, что на то есть веские причины: например, солдат слегка напугал гражданский.<br><br>Внутреннее расследование разведки Зорана подтвердило: военных преступлений не было, беспокоиться не о чем. Врать незаконно, а значит, этим отчётам можно полностью доверять. <i>стр. 3</i>",lh=1.18)
nw+=G(757,583,285,22,"<i>Частная пенсионная программа Лос-Зоранхелеса обанкротилась</i>","font-weight:700",1.05)+G(757,655,285,13,"АДАМ О’ДОННЕЛЛ","font-weight:700")+G(757,672,285,16.5,"Частная пенсионная программа (<b><i>lzppp.com</i></b>) объявила сегодня о банкротстве: ей нечем вернуть деньги участникам. <i>стр. 10</i>",lh=1.12)
nw+='<div style="position:absolute;left:772px;top:749px;width:244px;height:4px;background:#999"></div>'+G(757,755,285,20,"<i>НЕКРОЛОГИ ДНЯ</i>","font-weight:700")+G(757,779,287,16,"Бывший журналист «Лос-Зоранхелес Таймс» <b>Джерри Уэбб</b> сегодня утром найден мёртвым. Перед смертью он вёл блог <b><i>bigleeks.net</i></b>. <i>стр. 7</i>",lh=1.15)
nw+=G(30,888,1015,37,"<span style='color:#9a9a20'>КНИГИ:</span> Блестящие доводы Чорана о зоранастризме <i style='font-size:28px'>стр. 14</i>","letter-spacing:-1px;white-space:nowrap")
J.append(("news_report@1066x950",bgd("nw.png",1066,950,nw),1066,950))
# cv / resume
pk="color:#d82858"
cv=f"""<div style="width:816px;height:972px;background:#fff;padding:42px 44px;font:500 23px/25px G;-webkit-text-stroke:.3px #000"><table style="border-spacing:0"><tr><td style="width:120px">Имя:<td>Zoran PonziScam<tr><td style="vertical-align:top">Адрес:<td>794 Central Park Road<br>New York, New York<tr><td>Дом:<td>(917)-636-1742<tr><td>Офис:<td>(917)-982-7473</table>
<div style="margin-top:22px;border-bottom:3px solid #000;padding-bottom:6px;font-style:italic">Спасибо за заявку на вакансию <span style="{pk};font-style:normal">sss.gov/jobs/8495</span>.<br>Ниже напишите, почему нам стоит взять именно вас.</div>
<div style="margin-top:18px">Когда отец впервые рассказал мне, что он и его предки служили одному из сверхтайных обществ, которые частично управляют миром из-за кулис, я сразу понял своё призвание: служить законным правителям человечества.</div><div style="margin-top:9px">Этому я и посвятил карьеру. Я годами изучал всё о вашем виде и усердно трудился, чтобы у каждого из вас было всё необходимое, чтобы оставаться на вершине животного мира.</div><div style="margin-top:9px">Поэтому я подаю заявку на должность ТОТАЛИТАРНОГО ДИКТАТОРА: уверен, на этом посту я смогу служить вам лучше всего.</div><div style="margin-top:24px">С уважением,</div><div style="margin-top:14px"><i>Zoran PonziScam</i></div></div>"""
J.append(("cv@816x972",cv,816,972))
hd=lambda t,y:f'<div style="position:absolute;left:34px;top:{y}px;width:752px;height:42px;border-top:3px solid #222;border-bottom:3px solid #222;text-align:center;font:600 26px/34px G">{t}</div>'
B_=lambda y,t:G(262,y,520,20,"• "+t).replace("'Liberation Serif'","G")
g=lambda *a,**k:G(*a,**k).replace("'Liberation Serif'","G")
rs='<div style="width:816px;height:972px;background:#fff;position:relative;-webkit-text-stroke:.3px #000">'+g(42,16,400,29,"Zoran PonziScam")+g(42,50,400,21,"794 Central Park Road<br>New York, New York")+g(500,50,284,21,"Дом: (917)-636-1742<br>Офис: (917)-982-7473","text-align:right")+hd("О СЕБЕ",109)+g(46,160,730,22,"Опытный руководитель, много лет в высшем управлении. Глубоко понимаю, что нужно разным видам в повседневной жизни.")
rs+=hd("ОПЫТ РАБОТЫ",229)+g(36,286,180,22,"1940 - сейчас<br><i style='font-size:17px'>New York, New York</i>")+g(224,284,560,25,f"PonziScam - <i style='font-size:21px;{pk}'>ponziscam.com</i>")+g(224,316,560,22,"<i>Генеральный директор</i> <span style='font-size:20px'>(1985 - сейчас)</span>")+B_(344,"Руководил одной из крупнейших инвестиционных<br>&nbsp; компаний мира, расширил бизнес на 12%")
rs+=g(228,400,560,22,"<i>Сын генерального директора</i> <span style='font-size:20px'>(1940 - 1985)</span>")+B_(430,"Появился на свет на 30% эффективнее остальных<br>&nbsp; младенцев в роддоме")+B_(480,"Моё первое слово было сложнее, чем у 99,9%<br>&nbsp; ровесников (<i>«феноменология»</i>)")+B_(530,"На 300% снизил тревогу семьи за то, кто<br>&nbsp; унаследует компанию")
rs+=g(40,592,180,22,"1979 - 1985<br><i style='font-size:17px'>New York, New York</i>")+g(226,588,560,25,f"Pet Pals Clinic - <i style='font-size:21px;{pk}'>petpalsclinic.com</i>")+g(226,621,560,22,"<i>Ветеринар</i> <span style='font-size:20px'>(1979 - 1985)</span>")+B_(650,"Спас от смерти множество животных: их продолжительность<br>&nbsp; жизни выросла минимум на 10 000% (а то и больше)").replace("20px/1.2","19px/1.25")+B_(700,"Рассказывал людям о здоровье животных: писал<br>&nbsp; руководства на сайте клиники, в том числе о вашем виде.")+B_(752,"Работал так хорошо, что однажды мне доверили<br>&nbsp; лечить людей!")
rs+=hd("ОБРАЗОВАНИЕ",818)+g(44,868,700,25,"Академия SSS для одарённых людей")+g(44,900,700,21,"Бакалавр биологии &nbsp; &nbsp; &nbsp; - <i>июнь 1975</i>")+g(44,926,740,19,"<i>Премия «Умный человек» за успехи в учёбе (1975)</i>")+"</div>"
J.append(("resume@816x972",rs,816,972))
# warrants
WR={2:("841399",f"по обвинению в краже вкусного сэндвича, в нарушение статьи {B('4 LZ MC 9(a)')}, которая запрещает {B('КРАЖУ ЛИЧНОГО ИМУЩЕСТВА ГРАЖДАНИНА ЛОС-ЗОРАНХЕЛЕСА НА СУММУ ДО ТРЁХ ДОЛЛАРОВ.')}"),
3:("841400",f"по обвинению в том, что человек не освободил номер гостиницы вовремя, в нарушение статьи {B('19 LZ MC 144(c)')}, которая запрещает {B('НЕЗАКОННО НАХОДИТЬСЯ В ЧАСТНЫХ ВЛАДЕНИЯХ ГРАЖДАНИНА ЛОС-ЗОРАНХЕЛЕСА.')}"),
4:("841401",f"по обвинению в том, что человек положил ананас на пиццу, в нарушение {B('GCIV Art. 89')}, которая запрещает {B('ИСПОЛЬЗОВАТЬ ЕДУ КАК ОРУЖИЕ ТЕРРОРА.')}"),
5:("841402",f"по обвинению в том, что человек не оставил хороший отзыв на rateyourdictator.gov, в нарушение статьи {B('1 LZ MC 1(a)')}, которая запрещает {B('БЕСПОЧВЕННУЮ КЛЕВЕТУ НА УВАЖАЕМОГО ГРАЖДАНИНА.')}"),
6:("841403",f"по обвинению в убийстве <b style='font-weight:600;font-style:italic'>xCalibur32</b> в The Legends of New Hampshire, в нарушение статьи {B('158 LZ MC 108(c)')}, которая запрещает {B('УМЫШЛЕННОЕ УБИЙСТВО ВИРТУАЛЬНОГО ПЕРСОНАЖА ИГРОКА.')}"),
7:("841404",f"по обвинению в том, что человек писал сообщения во время занятий в университете Лос-Зоранхелеса, в нарушение статьи {B('189 LZ MC 11(a)')}, которая запрещает {B('НАРУШАТЬ ПОКОЙ МОБИЛЬНЫМ ТЕЛЕФОНОМ.')}")}
for k,(n,b) in WR.items(): J.append((f"{k}@1024x879",war(n,b),1024,879))
w8=war("316290",f"<div style='line-height:58px'>по обвинению в том, что человек возглавил план обмана миллионов людей с помощью закрытой информации, в нарушение статьи {B('936 LZ MC 84(c)')}, которая запрещает {B('СГОВОР РАДИ КРУПНОГО ФИНАНСОВОГО МОШЕННИЧЕСТВА.')}</div>")
J.append(("8@2048x1757",w8,1024,879))
w10=war("01",f"<div style='position:absolute;left:0;top:0;width:406px;text-align:right'>по обвинению в том, что его игра</div><div style='position:absolute;left:572px;top:0'>, статья {B('1211 DC CIC 01(a)')}</div><div style='position:absolute;left:0;top:60px;width:900px'>которая запрещает {B('В ОДИНОЧКУ РАЗРАБАТЫВАТЬ ВИДЕОИГРЫ.')}</div>").replace("ФОРМА MC 442 - Ордер на арест за МЕЛКИЕ ПРЕСТУПЛЕНИЯ","ФОРМА DC 3950130 - Ордер на арест за ЦИФРОВЫЕ ПРЕСТУПЛЕНИЯ").replace("ПОЛИЦИЯ ЛОС-ЗОРАНХЕЛЕСА","ПОЛИЦИЯ ГОРОДА БЕЗ ПРЕСТУПНОСТИ").replace("Отдел мелких преступлений","Отдел цифровых преступлений").replace("ЗА МЕЛКОЕ ПРЕСТУПЛЕНИЕ","ЗА ЦИФРОВОЕ ПРЕСТУПЛЕНИЕ")
J.append(("10@1024x879",w10,1024,879))
wm=war("",f"по заявлению о том, что он {B('СОВЕРШИЛ ПРЕСТУПЛЕНИЕ.')}").replace("ФОРМА MC 442 - Ордер на арест за МЕЛКИЕ ПРЕСТУПЛЕНИЯ","ФОРМА RC 182 - Ордер на арест по ЗАЯВЛЕНИЮ").replace("Дело № ","").replace("Отдел мелких преступлений","Отдел особых преступлений").replace("ЗА МЕЛКОЕ ПРЕСТУПЛЕНИЕ","ПО ЗАЯВЛЕНИЮ О ПРЕСТУПЛЕНИИ")
J.append(("-1@2048x1757",wm,1024,879))
# notepad 9
im=cv2.imread(A+"arrest warrants__9.png")[:,:,:3]; f=im.astype(int); r,g_,b=f[:,:,2],f[:,:,1],f[:,:,0]; k=1.6
z=np.zeros(im.shape[:2],np.uint8); z[int(170*k):int(258*k),int(115*k):int(300*k)]=1; m1=((r-g_)>40)&(z>0); z[:]=0; z[int(265*k):int(500*k),int(90*k):int(530*k)]=1; m2=((g_-r)>10)&((b-r)>60)&(z>0)&(r<120)
m=cv2.dilate((m1|m2).astype(np.uint8),np.ones((7,7),np.uint8)); pap=im[400,1000].tolist(); ys,xs=np.where(m>0); im[ys,xs]=im[ys,75]; cv2.imwrite(A+"n9.png",im)
o9=T(180,276,46,"ИМЯ: ","#d83c34","N",0)+T(180,356,46,"ПАРОЛЬ:","#d83c34","N",0)+T(130,470,104,"РАСКРОЙ","#2068b0","N",-5,"-webkit-text-stroke:3px #2068b0")+T(250,590,104,"ПРАВДУ!!!","#2068b0","N",-4,"-webkit-text-stroke:3px #2068b0;border-bottom:8px solid #2068b0")
o9+='<div class=a style="left:60px;top:8px;width:820px;height:44px;background:rgb(%d,%d,%d);font:32px/46px G">ПОЛИЦИЯ ЛОС-ЗОРАНХЕЛЕСА</div>'%tuple(pap[::-1])
J.append(("9@1024x879",bgd("n9.png",1024,879,o9),1024,879))
J+=[("0@1024x879",W0,1024,879),("1@1024x879",W1,1024,879),("id_card@700x460",ID,700,460),("clue@700x516",CL,700,516),("victim@512x512",VI,512,512),("submit button@512x58",SUB,512,58)]
render(J,EVIDENCE_CSS,transparent=("submit button@512x58","id_card@700x460"))

# YOU DIED : drawn under the finger
for nm in("screenshot","screenshot - copy"):
    im=cv2.imread(A+E2%(6,nm))[:,:,:3]; f=im.astype(int); r,g_,b=f[:,:,2],f[:,:,1],f[:,:,0]; reg=np.zeros(r.shape,bool); y0,y1=(270,385) if nm=="screenshot" else (180,330); reg[y0:y1,250:]=1
    red=(g_<40)&(b<40)&reg; im[red]=0; lay=Image.new("RGB",(797,558),0); ft=ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",88); ys,xs=np.where((r>90)&(g_<30)&(b<30)&reg)
    ImageDraw.Draw(lay).text(((xs.min()+xs.max())//2,(ys.min()+ys.max())//2),"ТЫ УМЕР",font=ft,fill=(139,0,0),anchor="mm"); L=np.array(lay)[:,:,::-1]; ok=red; im[ok]=np.maximum(im[ok],L[ok]); cv2.imwrite(OUT+nm+"@797x558.png",im)

# thumbnails
icon(0,"clue@700x516","clue",(6,6,125.7,93.7))
icon(1,"id_card@700x460","id_card",(6,12.3,126.3,87.6),crop=(23,21,681,435))
icon(2,"victim@650x563","victim",(0,0,130,100))
for i,bx in((1,(44,2,91,96)),(2,(44,2,91,96)),(3,(42,2,89,94)),(4,(43.7,2,91,96))): icon(3,f"brochure_{i}@450x900",f"brochure_{i}",bx)
icon(3,"photo_back@1000x556","photo_back",(8,21,124,89)); icon(4,"business_card@695x459","business_card",(6.7,9.7,126,86)); icon(4,"horrible_crime@761x559","horrible_crime",(9,4,126,89)); icon(5,"post_it@700x532","post_it",(9,4,126,89))
icon(6,"screenshot@797x558","screenshot",(9,4.5,128,87)); icon(6,"stolen_weapon@700x664","stolen_weapon",(18,0,115,92))
for i in(1,2,3,4): icon(7,f"texts_page_{i}@600x717",f"texts_page_{i}",(27,0,106,94))
icon(8,"news_report@1066x950","news_report",(15,0,119,94)); icon(9,"cv@816x972","cv",(30,0,102,92)); icon(9,"resume@816x972","resume",(30,0,101,92))
