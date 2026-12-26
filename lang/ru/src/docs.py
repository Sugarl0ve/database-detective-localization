# Secret documents and parlay cards: text laid over the original web site pictures
from playwright.sync_api import sync_playwright
from paths import ART, CHROMIUM, DRAWN, SITE
from sites import css

b=lambda n:f'<span style="background:#000;display:inline-block;height:1.05em;vertical-align:-.18em;width:{n}px"></span>'
T=lambda x,y,w,s,t,st="":f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;font:700 {s}px/1.33 \'Liberation Mono\';letter-spacing:-.06em;color:#111;{st}">{t}</div>'
Q=lambda x,y,w,h,c="#fff":f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{c}"></div>'
head=Q(95,58,165,52)+T(108,68,170,22,"<u>СЕКРЕТНО</u>","transform:rotate(-8deg)")+Q(432,52,290,72)+T(441,70,268,24,"СОВ. СЕКРЕТНО","transform:rotate(7deg);border:3px solid #111;text-align:center;font-size:27px;line-height:36px")+Q(150,124,420,34)+T(120,124,470,25,"ОПЕРАЦИЯ «ДЕНЕЖНЫЙ ПОТОК»","text-align:center;white-space:nowrap")+Q(165,184,174,22)+T(150,183,186,19,"УПРАВЛЕНИЕ","text-align:right")
def doc(intro,st):
    h=head+Q(18,222,738,515)+T(30,228,700,18,intro)+T(28,340,300,18,"<u>ЦЕЛИ</u>"); 
    for (y,t),i in zip(st,"123"): h+=T(28,y,90,18,f"Этап {i}:")+T(112,y,630,18,t)
    return h
D={"1279":doc(f"{b(315)} нужно поддержать любой ценой. Понадобятся другие источники денег {b(200)} {b(290)}. Мы получим их в три этапа.",[(372,f"Занять как можно больше акций компаний из {b(120)} у {b(250)} и перевести их на наш счёт. Сразу же продать. Занятые акции нужно вернуть после {b(80)}."),(486,f"После {b(225)} подождать несколько дней и выкупить столько акций, сколько мы заняли. К этому времени {b(190)} подействует в полную силу."),(600,f"Затем каждый агент сам отправит по почте всю прибыль туда, где живёт организатор и координатор операции: {b(145)}. Укажите на посылке своё настоящее имя: так мы узнаем, что операция удалась.")]),
"346":doc(f"{b(620)} Понадобятся другие источники денег {b(195)} {b(300)}. Мы получим их в три этапа.",[(372,f"На начальный капитал купить как можно больше акций этих трёх компаний: {b(50)}, {b(50)}, {b(50)}. Они должны дать самую большую прибыль. Не покупать всё сразу, <u>держать цену ровной</u>."),(486,f"Внедриться {b(470)} {b(570)} {b(300)} и продать все наши акции по частям, чтобы не привлекать внимания."),(600,f"Каждый агент обналичит и отправит почтой всю прибыль организатору и координатору операции: {b(137)}. Разделить платежи {b(350)} {b(200)}. Указать своё настоящее имя {b(330)}")])}
def card(codes):
    R_=lambda x,y,w,s,t,st="":f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;font:500 {s}px/1.12 LF;color:#111;white-space:nowrap;{st}">{t}</div>'
    h=Q(24,68,350,45,"#000")+R_(24,75,350,26,"<b>ЭКСПРЕСС (PARLAY)</b>","color:#fff;text-align:center")+Q(28,118,342,30)+R_(24,119,350,25,"<b>ТВОИ ПРОГНОЗЫ</b>","text-align:center")
    x=100 if codes else 68
    for y,t in((157,"Хотя бы одна команда за<br>сезон не попала в корзину"),(207,"Uncles выиграют матч больше<br>чем на 5 очков"),(256,"Ни одна команда не набирает<br>больше 35 очков")): h+=Q(x-1 if codes else 67,y-2,370-x,46)+R_(x+2,y+1,270,19.5,t)
    return h+Q(26,312,346,75,"#000")+R_(24,315,350,17,"<b>КОЭФФИЦИЕНТЫ - НА НАШЕМ САЙТЕ</b>","color:#fff;text-align:center")+R_(24,340,350,27,"<b>ТВОЙ ВЗНОС: <span style='color:#f0ec80'>$250</span></b>","color:#fff;text-align:center")
C={"809":card(1),"480":card(0)}

DRAWN.mkdir(parents=True,exist_ok=True)
with sync_playwright() as p:
    browser=p.chromium.launch(**CHROMIUM)
    def shot(texture,w,h,html):
        """w x h: size the html is laid out for; the picture comes out 1.5 times larger."""
        page=browser.new_page(viewport={"width":w,"height":h},device_scale_factor=1.5)
        (ART/"_d.html").write_text(f"<!doctype html><meta charset=utf8>{css}<body style=\"background:url('{(SITE/f"{texture}.png").as_uri()}') 0 0/{w}px {h}px no-repeat\">"+html,encoding="utf8")
        page.goto((ART/"_d.html").as_uri()); page.evaluate("document.fonts.ready")
        page.screenshot(path=DRAWN/f"{texture}.png",omit_background=True); page.close()
    for texture,html in D.items(): shot(texture,760,870,html)
    for texture,html in C.items(): shot(texture,400,421,html)
