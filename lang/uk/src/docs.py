# Secret documents and parlay cards: text laid over the original web site pictures
from playwright.sync_api import sync_playwright
from paths import ART, CHROMIUM, DRAWN, SITE
from sites import css

b=lambda n:f'<span style="background:#000;display:inline-block;height:1.05em;vertical-align:-.18em;width:{n}px"></span>'
T=lambda x,y,w,s,t,st="":f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;font:700 {s}px/1.33 \'Liberation Mono\';letter-spacing:-.06em;color:#111;{st}">{t}</div>'
Q=lambda x,y,w,h,c="#fff":f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{c}"></div>'
head=Q(95,58,165,52)+T(108,68,170,22,"<u>СЕКРЕТНО</u>","transform:rotate(-8deg)")+Q(432,52,290,72)+T(441,70,268,24,"ЦІЛКОМ ТАЄМНО","transform:rotate(7deg);border:3px solid #111;text-align:center;font-size:27px;line-height:36px")+Q(150,124,420,34)+T(120,124,470,25,"ОПЕРАЦІЯ «ГРОШОВИЙ ПОТІК»","text-align:center;white-space:nowrap")+Q(165,184,174,22)+T(150,183,186,19,"УПРАВЛІННЯ","text-align:right")
def doc(intro,st):
    h=head+Q(18,222,738,515)+T(30,228,700,18,intro)+T(28,340,300,18,"<u>ЦІЛІ</u>"); 
    for (y,t),i in zip(st,"123"): h+=T(28,y,90,18,f"Етап {i}:")+T(112,y,630,18,t)
    return h
D={"1279":doc(f"{b(315)} треба підтримати за будь-яку ціну. Знадобляться інші джерела грошей {b(200)} {b(290)}. Ми отримаємо їх у три етапи.",[(372,f"Позичити якомога більше акцій компаній із {b(120)} у {b(250)} і переказати їх на наш рахунок. Одразу ж продати. Позичені акції треба повернути після {b(80)}."),(486,f"Після {b(225)} зачекати кілька днів і викупити стільки акцій, скільки ми позичили. До цього часу {b(190)} подіє на повну силу."),(600,f"Потім кожен агент сам надішле поштою весь прибуток туди, де живе організатор і координатор операції: {b(145)}. Укажіть на посилці своє справжнє ім’я: так ми дізнаємося, що операція вдалася.")]),
"346":doc(f"{b(620)} Знадобляться інші джерела грошей {b(195)} {b(300)}. Ми отримаємо їх у три етапи.",[(372,f"На початковий капітал купити якомога більше акцій цих трьох компаній: {b(50)}, {b(50)}, {b(50)}. Вони мають дати найбільший прибуток. Не купувати все одразу, <u>тримати ціну рівною</u>."),(486,f"Проникнути {b(470)} {b(570)} {b(300)} і продати всі наші акції частинами, щоб не привертати уваги."),(600,f"Кожен агент переведе в готівку й надішле поштою весь прибуток організатору і координатору операції: {b(137)}. Розділити платежі {b(350)} {b(200)}. Указати своє справжнє ім’я {b(330)}")])}
def card(codes):
    R_=lambda x,y,w,s,t,st="":f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;font:500 {s}px/1.12 LF;color:#111;white-space:nowrap;{st}">{t}</div>'
    h=Q(24,68,350,45,"#000")+R_(24,75,350,26,"<b>ЕКСПРЕС (PARLAY)</b>","color:#fff;text-align:center")+Q(28,118,342,30)+R_(24,119,350,25,"<b>ТВОЇ ПРОГНОЗИ</b>","text-align:center")
    x=100 if codes else 68
    for y,t in((157,"Хоча б одна команда за<br>сезон не влучила в кошик"),(207,"Uncles виграють матч більше<br>ніж на 5 очок"),(256,"Жодна команда не набирає<br>понад 35 очок")): h+=Q(x-1 if codes else 67,y-2,370-x,46)+R_(x+2,y+1,270,19.5,t)
    return h+Q(26,312,346,75,"#000")+R_(24,315,350,17,"<b>КОЕФІЦІЄНТИ - НА НАШОМУ САЙТІ</b>","color:#fff;text-align:center")+R_(24,340,350,27,"<b>ТВІЙ ВНЕСОК: <span style='color:#f0ec80'>$250</span></b>","color:#fff;text-align:center")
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
