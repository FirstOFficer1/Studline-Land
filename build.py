#!/usr/bin/env python3
"""Generate the Studline landing from the Figma design-context measurements."""
from pathlib import Path

OUT = Path("/agent/landing/index.html")

def box(style, inner, tag="div", attrs=""):
    return f'<{tag} {attrs} style="{style}">{inner}</{tag}>'

def abs_style(**kw):
    parts = ["position:absolute"]
    for k, v in kw.items():
        css = k.replace("_", "-")
        parts.append(f"{css}:{v}")
    return ";".join(parts)

def img(src, fit="cover", extra=""):
    return (
        f'<img alt="" src="assets/{src}" '
        f'style="position:absolute;inset:0;width:100%;height:100%;object-fit:{fit};{extra}">'
    )

def frame(left, top, w, h, src, extra_box="", extra_img="", radius=""):
    r = f"border-radius:{radius};" if radius else ""
    return box(
        abs_style(left=f"{left}px", top=f"{top}px", width=f"{w}px", height=f"{h}px", overflow="hidden")
        + ";" + r + extra_box,
        f'<img alt="" src="assets/{src}" style="position:absolute;{extra_img or "inset:0;width:100%;height:100%;object-fit:cover;"}{r}">',
    )

def text(left, top, w, h, content, css, tag="p", attrs=""):
    style = (
        f"position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{h}px;"
        f"margin:0;display:flex;flex-direction:column;justify-content:flex-end;{css}"
    )
    return f'<{tag} {attrs} style="{style}">{content}</{tag}>'

def photo_rot(left, top, bw, bh, iw, ih, angle, border, color, src):
    return f'''<div style="position:absolute;left:{left}px;top:{top}px;width:{bw}px;height:{bh}px;display:flex;align-items:center;justify-content:center">
  <div style="position:relative;flex:none;width:{iw}px;height:{ih}px;transform:rotate({angle}deg);box-sizing:border-box;border:{border} solid {color}">
    <img alt="" src="assets/{src}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
  </div>
</div>'''

def photo_flat(left, top, w, h, border, color, src):
    return f'''<div style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{h}px;box-sizing:border-box;border:{border} solid {color}">
  <img alt="" src="assets/{src}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
</div>'''

# --- assets ---
A = {
"p9": "36fd5a46-c98a-4ed6-8e97-2548b351ff83.jpg",
"p65": "f28d0ba3-f314-4208-a9aa-d5fc1ee57963.jpg",
"pimg": "e6ad1ec0-828a-4636-a077-e9f1057b31cd.jpg",
"pjdc": "599c9e7a-54a2-4f84-9c7c-52c68bbb8e21.jpg",
"pdsc": "3dfe125b-4f4a-479f-981b-19b07113087d.jpg",
"p00": "0833aeb0-c38b-43a2-8a6b-2a4f469a9cf9.jpg",
"pyg": "fcb41303-056a-49a2-9f32-d21b272e9b6e.jpg",
"pdyz": "ce134d3c-b272-4ecb-8b13-2999199f0d29.jpg",
"pcqp": "4a396f0a-3d27-4dd6-95d4-e3b457f1bce9.jpg",
"paef": "d5935ae8-0650-46e1-a745-bab9bbb73cb4.jpg",
"pht": "6a6d2518-c179-4baa-b192-e772509d0d89.jpg",
"pvwj": "8ec44e07-14a4-40ef-b6b7-34fda8648911.jpg",
"phf": "6328f70c-4f46-4f33-9483-49f44128c2ec.jpg",
"poa": "a77a4e27-2382-43e0-9656-1fe66344b75a.jpg",
"p3041": "8025aab5-e7c1-4bcd-bf3e-529c73157d90.jpg",
"p3171": "3edf2d89-ae10-4929-9169-799274d6ed25.jpg",
"logo": "cb62c520-6a85-4169-95f7-3726bb218bb1.svg",
"arrow": "5dc5cf2b-584d-49e3-947f-bf8a7513d23d.svg",
"s1": "bb51ac68-d8d9-4f7a-be63-388ec9308753.svg",
"s2": "73b4fb81-5ff9-43e1-b144-ff1f2c7c2e2a.svg",
"s3": "b758696d-4d29-4821-9646-f1f6bdc49ab0.svg",
"s4": "9b7ed2cd-40c4-49c6-8a8c-2042ecd5521f.svg",
"s5": "752569e5-05ba-451e-8e69-438a0b2891a1.svg",
"s6": "2b986813-4fc3-4161-804b-998372cdcb3e.svg",
"s7": "94ab1579-01ac-4a9c-8a31-099fbba8b82d.svg",
"burst": "4eee274a-a953-4125-bd28-a84375eac654.svg",
"burst2": "17f34d7c-9659-4b23-98b6-330a8af606a3.svg",
"star3a": "5ead9679-6329-402b-9784-3239c3918c68.svg",
"star3b": "bb867969-4a01-4b42-845e-17ec5e93bc16.svg",
"icons3": "0daa7a96-8476-4c59-8342-3dbcbe474107.svg",
"r3472": "d8f72083-a750-42d3-ad95-51b3c4a0ebe8.jpg",
"r3470": "914fc9b6-92b2-433b-b258-ca3046bfb35e.jpg",
"r3471": "f46fc17d-5670-48ab-aaba-5c8cd104d007.jpg",
"r3496": "199b9288-05aa-4c12-8dcd-d497125f51d8.jpg",
"r3498": "9902f028-8f19-404c-96b8-854493449c9f.jpg",
"r3499": "6304ecf9-f68f-4abb-92a9-86d78a89fc73.jpg",
"r3500": "5d48e9d3-7a94-43ee-b043-eae1f250420d.jpg",
"r3501": "da18bb29-c4f5-4a50-ad4c-7f33cac854cb.jpg",
"r3502": "192ceda0-c57c-49a2-91d0-36d803513e8b.jpg",
"r3503": "ea68d810-8fae-48e6-9109-957354872b1f.jpg",
"r3473": "f36d5db3-b43a-4206-a07a-9c3dc0678bc0.jpg",
"r3384": "c5969349-c670-4cf4-8c59-d27d144ca0d0.jpg",
"r3497": "dd80d74e-a464-4976-8360-6c62288f9650.jpg",
"mic": "d6686e5c-68c0-4728-b1e8-77476843d2e9.svg",
"gclap": "51b3a0da-c4e6-4d71-a774-5fbecd1ce887.svg",
"gcam": "a4139fdd-2af9-402d-80fc-d57ceb659826.svg",
"bangL": "08948fcb-2014-4e34-9a99-48320ee1087a.svg",
"bangR": "e52d725f-8d47-4fc2-87f0-b5f7e08668f6.svg",
"scrib": "a595cf42-a3c4-49cf-b591-5794afd902dc.svg",
"numA": "42b829a1-791d-4547-98c4-54455567d891.svg",
"numB": "f6212661-e70f-4bba-880b-f5840bfeb477.svg",
"numC": "a9427956-3cf9-415b-8a93-0b58d1b9a2c2.svg",
"numD": "b6a407c6-a00c-4113-8aa0-32904b9b5c31.svg",
"ph1": "a8d16b83-0eaa-4f09-84e6-ba591a4189d2.jpg",
"ph2": "39871674-585f-49ae-ba1f-60e53301c1c1.jpg",
"ph3": "72fa1845-08e4-4b5d-b11c-a2b2a9c21f2a.jpg",
"ph4": "a34d8d40-9154-4c03-b754-33dde41aceed.jpg",
"ph5": "f82fb63e-2ee4-476e-b4d8-5e107298769f.jpg",
"ph6": "7af01c96-f755-4f21-95bb-327f81c77fae.jpg",
"ph7": "413387b6-f040-4029-8d04-bfbe3ab2a80a.jpg",
"d10a": "67e723b1-4412-4480-94cf-1846de3111be.svg",
"d10b": "409c6b0c-4cef-4344-9ceb-bd344fd436ad.svg",
"d445a": "b0693932-d5de-46f2-8460-b62f5920983e.svg",
"d445b": "8afd1192-a480-4068-84fa-6476efb0f84b.svg",
"d445c": "1b34a313-96d6-4229-9b96-e366e4d0a06b.svg",
"d249a": "1ad85089-f16d-4c03-a8c3-66ff9b73e3a0.svg",
"d249b": "99ed6e2b-8c7a-46da-8c7d-6d9d072201c1.svg",
"d249c": "7d242f2b-35d8-4460-b7ff-ee10a611d229.svg",
"star5": "1d439b7d-1fed-4d6b-927e-fedc0bf551a7.svg",
"port1": "b6020ee6-fd8d-4173-a037-448d10d60bc4.jpg",
"port2": "073716e0-68ec-48ce-a70b-fb5bf864905c.jpg",
"port3": "82cf660a-2617-403a-b895-712848f8650e.jpg",
"port4": "d5fc6d29-e24d-4a15-8d8b-0d274f6d82d3.jpg",
"port5": "7227564d-96f1-4e47-9ef4-ee9721a8e9d1.jpg",
"v1356": "05dbdc66-e71f-44a7-bfe0-3a978e217efa.svg",
"v1357": "c48db56e-e37d-4a76-9b8f-dacb1218f858.svg",
"star6": "0b17d62d-52c9-4298-bc5b-66c1262e8c07.svg",
"c1": "676270e4-131e-4149-b28a-fc1f68e043f0.jpg",
"c2": "74d99092-19b8-4a5c-85a3-222ca9318b77.jpg",
"c3": "7f932015-6f89-4efc-bad0-c3fbb07154a2.jpg",
"c4": "13ae056a-8ffd-4217-bb57-5f56ec00f644.jpg",
"c5": "e3a926a1-3664-49a5-9c4f-39c1184eade4.jpg",
"c6": "0e68ae62-4871-4d34-8d4d-d82b89fc4492.jpg",
"c7": "2033c48e-f92c-4dfa-a2cb-9cbbfafd54ec.jpg",
"c8": "84aa7583-b2b9-40b0-9562-8419d5b93c88.jpg",
"star7": "a136a8e7-e467-4738-9957-83457917b104.svg",
"starF": "975f737c-bfcf-4c2f-8e4c-560392cce64a.svg",
"starF2": "2d88234f-ea7c-441e-9cab-3b9f7e972d79.svg",
}

missing = [k for k,v in A.items() if not (Path("/agent/landing/assets")/v).exists()]
if missing:
    raise SystemExit("missing assets " + ",".join(missing))

parts = []

# hero photos (metadata boxes). cropped ones use the design offsets.
parts.append(frame(-53.87, 90, 384.76, 256.56, A["pdyz"]))
parts.append(frame(331, 90, 389, 261, A["paef"], extra_img="left:-0.04%;top:0;width:100.09%;height:111.88%;max-width:none;"))
parts.append(frame(715.65, 90, 256.56, 384.76, A["pvwj"]))
parts.append(frame(915.38, 90, 577.01, 384.75, A["pimg"]))
parts.append(frame(-53.87, 351.22, 384.76, 288.57, A["pht"]))
parts.append(frame(330.89, 330.47, 384.76, 274.74, A["p65"]))
parts.append(frame(1148, 443, 381.58, 254.62, A["pjdc"]))
parts.append(frame(612.25, 476.86, 278.99, 186.04, A["pdsc"]))
parts.append(frame(891.2, 476.86, 384.76, 256.56, A["pyg"]))
parts.append(frame(227, 550, 384.76, 240.48, A["p9"]))
parts.append(frame(855, 540, 293, 183, A["p00"]))
parts.append(frame(-53.87, 644.45, 384.76, 256.56, A["pcqp"]))
parts.append(frame(612, 648, 272, 417, A["phf"], extra_img="left:-11.46%;top:-9.11%;width:111.52%;height:109.11%;max-width:none;"))
parts.append(frame(888, 708, 602, 329, A["p3171"], extra_img="left:0;top:-21.91%;width:100.01%;height:122.07%;max-width:none;"))
parts.append(frame(258, 778, 364, 246, A["poa"], extra_img="left:-5.49%;top:-11.79%;width:113.32%;height:111.81%;max-width:none;"))
parts.append(frame(-54, 826, 361, 254, A["p3041"], radius="20px", extra_img="inset:0;width:100%;height:100%;object-fit:cover;border-radius:20px;"))

parts.append('<div style="position:absolute;left:0;top:282px;width:1440px;height:587px;background:linear-gradient(180deg, rgba(0,0,0,0) 0%, #000 100%)"></div>')
parts.append('<div style="position:absolute;left:-41px;top:66px;width:1531px;height:967px;background:rgba(47,45,36,0.4);filter:blur(2px)"></div>')
parts.append('<div style="position:absolute;left:-41px;top:66px;width:1531px;height:967px;background:radial-gradient(61.22% 61.22% at 50% 50%, rgba(47,45,36,0) 48.56%, rgba(47,45,36,0.64) 100%);filter:blur(2px)"></div>')
# decorative S + brackets
marks = [
    (76, 645, 81, 72.03, -17.9, "#C0EAE8", A["s1"]),
    (140.29, 146.19, 81, 72.03, -8.38, "#FA4C41", A["s2"]),
    (266.54, 461.85, 65.66, 58.38, -0.71, "#D40436", A["s3"]),
    (930.51, 223.82, 65.66, 58.38, 10.69, "#FCFBF4", A["s4"]),
    (1067.44, 568.75, 65.66, 58.38, -31.44, "#FA4C41", A["s5"]),
    (1252.66, 178.43, 97.59, 86.78, 8.01, "#C0EAE8", A["s6"]),
    (1280.32, 729.84, 97.59, 86.78, 20.86, "#D40436", A["s7"]),
]
for left, top, w, h, rot, color, src in marks:
    parts.append(f'''<div class="mark" style="left:{left}px;top:{top}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);--c:{color}">
      <i class="c tl"></i><i class="c tr"></i><i class="c bl"></i><i class="c br"></i>
      <img alt="" src="assets/{src}">
    </div>''')

# hero type. Lead uses the doc sentence.
parts.append(text(435, 350, 546, 240, "STUDLINE",
    "font-family:'Bebas Neue Pro','Bebas Neue','Oswald',sans-serif;font-weight:400;font-size:200px;line-height:1.2;letter-spacing:-4px;color:#FCFBF4;text-align:center;align-items:center;"))
parts.append(text(455, 492, 505, 156, "медиацентр",
    "font-family:'Bebas Neue Pro','Bebas Neue','Oswald',sans-serif;font-weight:400;font-size:130px;line-height:1.2;letter-spacing:-2.6px;color:#FA4C41;text-align:center;align-items:center;transform:scaleX(0.844);transform-origin:center center;"))
parts.append(text(227, 604, 986, 139,
    "Мы студенческий медиацентр, который освещает мероприятия внутри университета, даёт возможность студентам развиваться в интересующих их сферах и помогает отвлечься от серых будней.",
    "font-family:Lato,sans-serif;font-weight:400;font-size:32px;line-height:1.2;letter-spacing:-0.64px;color:#FCFBF4;text-align:center;align-items:center;"))

# fixed top nav lives outside #page (see html shell below)
nav_bits = ['<header id="topnav" aria-label="Основная навигация">']
nav_bits.append('<div style="position:absolute;left:0;top:0;width:1440px;height:94px;background:#D40436"></div>')
nav = [
    ("О нас", 379, 61, "#tasks"),
    ("Направления", 482, 142, "#directions"),
    ("Репортажи", 680, 120, "#reports"),
    ("Команда", 850, 96, "#team"),
    ("Connect", 992, 87, "#connect"),
]
for label, left, w, href in nav:
    nav_bits.append(
        f'<a href="{href}" style="position:absolute;left:{left}px;top:32px;width:{w}px;height:29px;display:flex;align-items:flex-end;'
        f'font-family:Lato,sans-serif;font-size:24px;line-height:1.2;letter-spacing:-0.48px;color:#FCFBF4;text-decoration:none;white-space:nowrap">{label}</a>'
    )
nav_bits.append(f'''<a href="#contacts" style="position:absolute;left:1171px;top:21px;width:188px;height:52px;text-decoration:none">
  <span style="position:absolute;inset:0;background:#FCFBF4;border:0.955px solid #D40436;border-radius:22.915px;box-sizing:border-box"></span>
  <span style="position:absolute;left:29px;top:11px;width:105px;height:29px;display:flex;align-items:flex-end;font-family:Lato,sans-serif;font-size:24px;line-height:1.2;letter-spacing:-0.48px;color:#D40436">Контакты</span>
  <img alt="" src="assets/{A["arrow"]}" style="position:absolute;left:149px;top:18px;width:17px;height:16.5px;transform:rotate(180deg)">
</a>''')
nav_bits.append(f'''<a class="nav-home" href="/" title="Наверх" aria-label="studline — наверх" style="position:absolute;left:119px;top:32px;width:166.64px;height:29px;display:block">
  <img alt="studline" src="assets/{A["logo"]}" style="position:absolute;left:-1.64%;top:0;width:103.28%;height:124.64%">
</a>''')
nav_bits.append('</header>')
nav_html = "\n".join(nav_bits)

# BLOCK 2
parts.append('<div id="tasks" style="position:absolute;left:0;top:857px;width:1px;height:1px"></div>')
parts.append('<div style="position:absolute;left:-4px;top:857px;width:1444px;height:268px;background:#FCFBF4"></div>')
parts.append(text(102, 888, 980, 156, "Чем мы занимаемся?",
    "font-family:'Bebas Neue Pro','Bebas Neue','Oswald',sans-serif;font-size:130px;line-height:1.2;letter-spacing:-2.6px;color:#D40436;text-align:left;align-items:flex-start;white-space:nowrap;transform:scaleX(0.82);transform-origin:left center;"))
parts.append(text(1096, 902, 240, 38, "СПЕКТР ЗАДАЧ",
    "font-family:Actay,Inter,sans-serif;font-size:32px;line-height:1.2;letter-spacing:-0.64px;color:#FA4C41;"))
for top in (1087, 1300, 1515):
    parts.append(f'<div style="position:absolute;left:102px;top:{top}px;width:1236px;height:3px;background:#D40436"></div>')
parts.append('<div style="position:absolute;left:493px;top:1087px;width:3px;height:429px;background:#D40436"></div>')
parts.append('<div style="position:absolute;left:923px;top:1087px;width:3px;height:429px;background:#D40436"></div>')

cells = [
    (0, 0, "Фото<br>и видеорепортажи", False),
    (410, 0, "SMM-сопровождение сообществ вуза", False),
    (820, 0, "Дизайн<br>и видеопродакшн мероприятий", False),
    (0, 313.33, "Творческие и промо видео-проекты", True),
    (410, 313.33, "Проведение и запись интервью", True),
    (820, 313.33, "Помощь факультетам&nbsp;&nbsp;в контенте", True),
]
for x, y, html, short in cells:
    h = 101.67 if short else 203.33
    parts.append(
        f'<p style="position:absolute;left:{122+x}px;top:{1092+y}px;width:376px;height:{h}px;margin:0;display:flex;flex-direction:column;justify-content:flex-end;'
        f'font-family:Actay,Inter,sans-serif;font-size:32px;line-height:1.2;letter-spacing:-0.64px;color:#2F2D24">{html}</p>'
    )
labels = [
    (122, 1099, 134, "01 / съёмка"),
    (523, 1099, 126, "02 / SMM"),
    (961, 1099, 165, "03 / события"),
    (122, 1317, 180, "04 / продакшн"),
    (523, 1317, 154, "05 /истории"),
    (961, 1317, 194, "06 / поддержка"),
]
for x, y, w, label in labels:
    parts.append(text(x, y, w, 38, label,
        "font-family:Andy,'Segoe Script',cursive;font-weight:700;font-size:32px;line-height:1.2;letter-spacing:-0.64px;color:#FA4C41;white-space:nowrap;"))
parts.append(f'<img alt="" src="assets/{A["burst"]}" style="position:absolute;left:-26px;top:1481px;width:226px;height:183px">')
parts.append(f'<img alt="" src="assets/{A["burst2"]}" style="position:absolute;left:1239px;top:1481px;width:226px;height:183px;transform:scaleX(-1)">')

# BLOCK 3
parts.append('<div id="directions" style="position:absolute;left:0;top:1650px;width:1440px;height:1169px;background:#2F2D24"></div>')
parts.append(text(1101, 1690, 242, 38, "НАПРАВЛЕНИЯ",
    "font-family:Actay,Inter,sans-serif;font-size:32px;line-height:1.2;letter-spacing:-0.64px;color:#FA4C41;"))
parts.append(f'''<div style="position:absolute;left:-154px;top:1939px;width:495.156px;height:521.17px;display:flex;align-items:center;justify-content:center">
  <img alt="" src="assets/{A["star3b"]}" style="width:408.702px;height:330.94px;transform:rotate(58.68deg)">
</div>''')
parts.append(f'''<div style="position:absolute;left:1096px;top:2272px;width:495.156px;height:521.17px;display:flex;align-items:center;justify-content:center">
  <img alt="" src="assets/{A["star3a"]}" style="width:408.702px;height:330.94px;transform:scaleY(-1) rotate(121.32deg)">
</div>''')
# stacked titles, coral on top
for color in ("#D40436", "#FA4C41"):
    parts.append(text(116, 1747, 1043, 156, "НАЙДИ СВОЕ НАПРАВЛЕНИЕ",
        f"font-family:'Bebas Neue Pro','Bebas Neue','Oswald',sans-serif;font-size:130px;line-height:1.2;letter-spacing:-2.6px;color:{color};text-align:center;align-items:center;white-space:nowrap;transform:scaleX(0.746);transform-origin:center center;"))
parts.append(text(156, 1903, 693, 100, "Шесть способов рассказать историю. Выбирай тот, который ближе тебе",
    "font-family:Actay,Inter,sans-serif;font-size:32px;line-height:1.2;letter-spacing:-0.64px;color:#FCFBF4;"))
cards = [
    (122, 2050, 383, "#C0EAE8"),
    (527, 2050, 385, "#FFE4E9"),
    (935, 2050, 383, "#C0EAE8"),
    (122, 2381, 383, "#FFE4E9"),
    (527, 2381, 385, "#C0EAE8"),
    (935, 2381, 383, "#FFE4E9"),
]
for x, y, w, bg in cards:
    parts.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:312px;background:{bg};border-radius:20px"></div>')
kickers = [
    (156, 2085, 163, "#345856", "01 / ВИДЕТЬ"),
    (567, 2085, 188, "#D40436", "02 / СНИМАТЬ"),
    (973, 2085, 223, "#345856", "03 / СОЗДАВАТЬ"),
    (156, 2409, 203, "#D40436", "04 / ОЖИВЛЯТЬ"),
    (567, 2409, 320, "#345856", "05 / РАССКАЗЫВАТЬ"),
    (973, 2409, 198, "#D40436", "06 / ГОВОРИТЬ"),
]
for x, y, w, color, label in kickers:
    parts.append(text(x, y, w, 38, label,
        f"font-family:Andy,'Segoe Script',cursive;font-weight:700;font-size:32px;line-height:1.2;letter-spacing:-0.64px;color:{color};white-space:nowrap;"))
titles = [
    (156, 2259, 100, 77, "1.2", "center", "ФОТО"),
    (567, 2259, 123, 77, "1.2", "center", "ВИДЕО"),
    (973, 2259, 147, 77, "1.2", "center", "ДИЗАЙН"),
    (156, 2581, 300, 77, "1.2", "center", "МОУШН-ДИЗАЙН"),
    (567, 2547, 250, 96, "0.85", "left", "SMM И КОПИРАЙТИНГ"),
    (973, 2546, 200, 96, "0.85", "left", "ПОДКАСТЫ И РЕПОРТЁРСТВО"),
]
for x, y, w, h, lh, align, label in titles:
    align_items = "center" if align == "center" else "flex-start"
    parts.append(text(x, y, w, h, label,
        f"font-family:'Bebas Neue Pro','Bebas Neue','Oswald',sans-serif;font-size:64px;line-height:{lh};letter-spacing:-1.28px;color:#2F2D24;text-align:{align};align-items:{align_items};text-transform:lowercase;"))
parts.append(f'<img alt="" src="assets/{A["icons3"]}" style="position:absolute;left:359px;top:2119px;width:957.85px;height:456.6px">')

# BLOCK 4
parts.append('<div id="reports" style="position:absolute;left:0;top:2819px;width:1440px;height:1153px;background:#2F2D24"></div>')
parts.append(photo_rot(1115.57, 2872.51, 271.464, 355.265, 236.732, 331.425, 6.26, "6.041px", "#FA4C41", A["r3472"]))
parts.append(photo_rot(15, 2912, 281.67, 393.446, 247.689, 371.727, -5.42, "5.909px", "#FA4C41", A["r3470"]))
parts.append(photo_rot(58, 3255, 311.623, 242.49, 297.098, 222.708, 3.92, "6.966px", "#FA4C41", A["r3471"]))
parts.append(photo_rot(53.63, 3501.55, 236.883, 329.26, 206.534, 309.922, -5.82, "11px", "#C0EAE8", A["r3496"]))
parts.append(photo_flat(239.84, 3549.66, 366.985, 244.705, "11px", "#C0EAE8", A["r3498"]))
parts.append(photo_flat(555, 3666, 347.683, 231.834, "11px", "#C0EAE8", A["r3499"]))
parts.append(photo_flat(1061, 3066, 334, 251, "11px", "#C0EAE8", A["r3500"]))
parts.append(photo_flat(870.14, 3443.56, 223.577, 312.934, "11px", "#C0EAE8", A["r3501"]))
parts.append(photo_flat(1233.07, 3254.57, 206.929, 310.333, "11px", "#C0EAE8", A["r3502"]))
parts.append(photo_flat(1115.52, 3537.56, 235.53, 314.04, "11px", "#C0EAE8", A["r3503"]))
parts.append(photo_rot(297, 2839, 380.6, 281.967, 366.514, 261.857, -3.21, "6.238px", "#FA4C41", A["r3473"]))
parts.append(photo_rot(682.76, 2926.17, 378.548, 272.641, 361.835, 247.489, 4.09, "6.966px", "#FA4C41", A["r3384"]))
parts.append(photo_flat(222, 2991, 168.417, 235.728, "11px", "#C0EAE8", A["r3497"]))
parts.append(f'<img alt="" src="assets/{A["mic"]}" style="position:absolute;left:729px;top:2827px;width:51.21px;height:75.85px">')
parts.append(f'<img alt="" src="assets/{A["gclap"]}" style="position:absolute;left:282px;top:3830px;width:86.99px;height:82.18px">')
parts.append(f'<img alt="" src="assets/{A["gcam"]}" style="position:absolute;left:1059px;top:3356px;width:121.87px;height:107.21px">')
parts.append(f'''<div style="position:absolute;left:54.27px;top:2764.54px;width:68.47px;height:98.89px;display:flex;align-items:center;justify-content:center">
  <img alt="" src="assets/{A["bangL"]}" style="width:27px;height:97.3px;transform:rotate(-27.18deg)">
</div>''')
parts.append(f'''<div style="position:absolute;left:1101.65px;top:2852px;width:64.3px;height:99.86px;display:flex;align-items:center;justify-content:center">
  <img alt="" src="assets/{A["bangR"]}" style="width:27px;height:97.3px;transform:rotate(24.05deg)">
</div>''')
parts.append(f'''<div style="position:absolute;left:906.34px;top:3619px;width:152.37px;height:129.94px;display:flex;align-items:center;justify-content:center">
  <img alt="" src="assets/{A["scrib"]}" style="width:131.92px;height:76.38px;transform:rotate(28.41deg)">
</div>''')
parts.append('<div style="position:absolute;left:0;top:3012px;width:1432px;height:818px;background:radial-gradient(50% 50% at 50% 50%, #2F2D24 0%, rgba(47,45,36,0) 100%)"></div>')
parts.append('<div style="position:absolute;left:306px;top:3347px;width:826px;height:609px;background:radial-gradient(50% 50% at 50% 50%, #2F2D24 0%, rgba(47,45,36,0) 100%)"></div>')
parts.append('<div style="position:absolute;left:220px;top:3140px;width:1000px;height:300px;background:radial-gradient(48% 58% at 50% 48%, rgba(47,45,36,0.97) 0%, rgba(47,45,36,0.88) 38%, rgba(47,45,36,0.35) 68%, rgba(47,45,36,0) 100%);pointer-events:none;z-index:1"></div>')
parts.append('<div style="position:absolute;left:288px;top:3419px;width:856px;height:192px;background:#FCFBF4;border-radius:35px;box-shadow:0 4px 8.1px rgba(0,0,0,0.25);z-index:2"></div>')
parts.append(text(310, 3435, 812, 58,
    "Мы поймали тебя! В нашей группе в вк ты можешь найти себя на фотографиях, видео и репортажках с прошедших мероприятий.",
    "font-family:Actay,Inter,sans-serif;font-size:24px;line-height:1.2;letter-spacing:-0.48px;color:#2F2D24;text-align:center;align-items:center;z-index:3;"))
parts.append(text(369, 3524, 694, 58,
    "Мы освещаем не только Перловку, ДДН, Студвесну,<br>но и самые маленькие мероприятия.",
    "font-family:Actay,Inter,sans-serif;font-style:italic;font-size:24px;line-height:1.2;letter-spacing:-0.48px;color:#FA4C41;text-align:center;align-items:center;z-index:3;"))
parts.append(text(360, 3233, 712, 84, "МЫ ТАМ, ГДЕ ПРОИСХОДИТ",
    "font-family:'Bebas Neue Pro','Bebas Neue','Oswald',sans-serif;font-size:84.251px;line-height:1;letter-spacing:-1.685px;color:#D40436;text-align:center;align-items:center;white-space:nowrap;transform:scaleX(0.821);transform-origin:center center;z-index:3;"))
parts.append(text(360, 3318, 712, 84, "ГЛАВНОЕ",
    "font-family:'Bebas Neue Pro','Bebas Neue','Oswald',sans-serif;font-size:84.251px;line-height:1;letter-spacing:-1.685px;color:#FCFBF4;text-align:center;align-items:center;white-space:nowrap;z-index:3;"))
parts.append(text(1128, 2789, 210, 38, "репортажи",
    "font-family:Actay,Inter,sans-serif;font-size:32px;line-height:1.2;letter-spacing:-0.64px;color:#FA4C41;text-transform:uppercase;"))
parts.append('''<button type="button" style="position:absolute;left:578px;top:3646px;width:275px;height:80px;background:#FA4C41;border:0;border-radius:23px;padding:0;cursor:default;z-index:3">
  <span style="position:absolute;left:54px;top:21px;width:166px;height:38px;display:flex;align-items:flex-end;justify-content:center;font-family:Actay,Inter,sans-serif;font-size:32px;line-height:1.2;letter-spacing:-0.64px;color:#FCFBF4">Найти нас</span>
</button>''')

# BLOCK 5
parts.append(text(1103, 4032, 237, 38, "достижения",
    "font-family:Actay,Inter,sans-serif;font-size:32px;line-height:1.2;letter-spacing:-0.64px;color:#FA4C41;text-transform:uppercase;"))
parts.append('<div style="position:absolute;left:102px;top:4115px;width:608px;height:238.959px;background:#FA4C41;border-radius:20px"></div>')
parts.append('<div style="position:absolute;left:1095px;top:4115px;width:242px;height:238.959px;background:#C0EAE8;border-radius:20px"></div>')
parts.append(text(132, 4168, 500, 160, "Studline<br>в цифрах",
    "font-family:'Bebas Neue Pro','Bebas Neue','Oswald',sans-serif;font-size:96px;line-height:1.05;letter-spacing:-1.92px;color:#FCFBF4;text-transform:uppercase;justify-content:center;"))
# subscriber glyphs
for src, x, y, w, h in [
    (A["numD"], 1118.0, 4210.2, 41.1, 71.5),
    (A["numA"], 1158.9, 4210.2, 43.5, 73.0),
    (A["numB"], 1199.7, 4210.2, 43.5, 73.0),
    (A["numC"], 1243.3, 4209.5, 43.5, 73.0),
]:
    parts.append(f'<img alt="" src="assets/{src}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px">')
parts.append(text(1114, 4298.74, 211, 26, "подписчиков",
    "font-family:Actay,Inter,sans-serif;font-size:22px;line-height:1.2;letter-spacing:-0.44px;color:#171717;"))
# masked photos
parts.append(f'''<div style="position:absolute;left:729px;top:4115px;width:346px;height:238.959px;border-radius:20px;overflow:hidden;background:#D9D9D9">
  <img alt="" src="assets/{A["ph1"]}" style="position:absolute;left:-9px;top:-0.26px;width:364px;height:238px;object-fit:cover;border-radius:20px">
</div>''')
parts.append(f'''<div style="position:absolute;left:832px;top:4374.53px;width:506px;height:384.881px;border-radius:20px;overflow:hidden;background:#D9D9D9">
  <img alt="" src="assets/{A["ph2"]}" style="position:absolute;left:-69px;top:-7.79px;width:625px;height:411px;object-fit:cover;border-radius:22px">
</div>''')
for x, y, w in [(102, 4374.53, 224), (345, 4573.33, 223), (587, 4374.53, 224)]:
    parts.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:186.075px;background:#C0EAE8;border-radius:20px"></div>')
parts.append(f'''<div style="position:absolute;left:345px;top:4374.53px;width:223px;height:186.075px;border-radius:20px;overflow:hidden;background:#D9D9D9">
  <img alt="" src="assets/{A["ph3"]}" style="position:absolute;left:-39px;top:0.21px;width:280px;height:186px;object-fit:cover">
  <img alt="" src="assets/{A["ph4"]}" style="position:absolute;left:-10px;top:-2.79px;width:259px;height:189px;object-fit:cover">
</div>''')
parts.append(f'''<div style="position:absolute;left:102px;top:4573.33px;width:224px;height:186.075px;border-radius:20px;overflow:hidden;background:#D9D9D9">
  <img alt="" src="assets/{A["ph5"]}" style="position:absolute;left:-59px;top:-12.59px;width:326px;height:239px;object-fit:cover">
  <img alt="" src="assets/{A["ph6"]}" style="position:absolute;left:-37px;top:-74.59px;width:295px;height:328px;object-fit:cover">
</div>''')
parts.append(f'''<div style="position:absolute;left:587px;top:4573.33px;width:224px;height:186.075px;border-radius:20px;overflow:hidden;background:#FA4C41">
  <img alt="" src="assets/{A["ph7"]}" style="position:absolute;left:-33px;top:-6.59px;width:288px;height:193px;object-fit:cover">
</div>''')
# digit artwork, positions from the design insets
for src, x, y, w, h in [
    (A["d445c"], 122.0, 4433.5, 34.3, 71.6),
    (A["d445b"], 163.9, 4433.5, 34.1, 71.6),
    (A["d445a"], 211.5, 4432.8, 42.6, 74.5),
    (A["d10b"], 613.0, 4412.6, 43.3, 75.2),
    (A["d10a"], 671.0, 4409.0, 49.0, 81.7),
    (A["d249b"], 368.9, 4631.6, 38.2, 58.6),
    (A["d249c"], 414.6, 4631.6, 29.5, 62.2),
    (A["d249a"], 447.8, 4631.6, 37.2, 63.6),
]:
    parts.append(f'<img alt="" src="assets/{src}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px">')
# The number 249 is the vector artwork above. The text node sits on the same digits.
parts.append(text(116, 4506.74, 271, 37.21, "фоторепортажей",
    "font-family:Actay,Inter,sans-serif;font-size:22px;line-height:1.2;letter-spacing:-0.44px;color:#171717;"))
parts.append(text(605, 4498, 188, 62, "документальных<br>фильмов",
    "font-family:Actay,Inter,sans-serif;font-size:16px;line-height:1.25;letter-spacing:-0.32px;color:#171717;box-sizing:border-box;padding:0 8px 20px 0;justify-content:flex-end;"))
parts.append(text(861, 4402.74, 429, 26, "Гран-при — Учитель нашего времени",
    "font-family:Actay,Inter,sans-serif;font-size:22px;line-height:1.2;letter-spacing:-0.44px;color:#C0EAE8;"))
parts.append(text(102, 4788.74, 466, 38, "Истории, которые заметили",
    "font-family:Actay,Inter,sans-serif;font-size:32px;line-height:1.2;letter-spacing:-0.64px;color:#2F2D24;"))
parts.append(text(361, 4695.74, 191, 37.21, "видеоработ",
    "font-family:Actay,Inter,sans-serif;font-size:22px;line-height:1.2;letter-spacing:-0.44px;color:#171717;"))
parts.append(f'<img alt="" src="assets/{A["star5"]}" style="position:absolute;left:1171px;top:4681px;width:267.35px;height:228.69px">')
# dark band that also sits under connect; painted before later sections
parts.append('<div style="position:absolute;left:0;top:5859.74px;width:1440px;height:1112px;background:#2F2D24"></div>')

# BLOCK 6
parts.append('<div id="team" style="position:absolute;left:0;top:4855px;width:1px;height:1px"></div>')
parts.append(f'<img alt="" src="assets/{A["star6"]}" style="position:absolute;left:-86px;top:4855px;width:267.35px;height:228.69px">')
parts.append(text(98, 4857, 160, 38, "команда",
    "font-family:Actay,Inter,sans-serif;font-size:32px;line-height:1.2;letter-spacing:-0.64px;color:#FA4C41;text-transform:uppercase;z-index:2;"))
parts.append(text(300, 4910, 840, 220, "НАШИ<br>ЗВЕЗДОЧКИ",
    "font-family:'Bebas Neue Pro','Bebas Neue','Oswald',sans-serif;font-size:120px;line-height:0.92;letter-spacing:-2.4px;color:#D40436;text-align:center;align-items:center;justify-content:flex-start;"))
parts.append(f'<img alt="" src="assets/{A["v1356"]}" style="position:absolute;left:16px;top:5051.5px;width:357.5px;height:585.5px">')
parts.append(f'''<div style="position:absolute;left:663px;top:5131px;width:673.788px;height:658.271px;display:flex;align-items:center;justify-content:center">
  <img alt="" src="assets/{A["v1357"]}" style="width:357.5px;height:585.5px;transform:rotate(132.24deg)">
</div>''')
parts.append(text(367, 5140, 770, 90,
    "Это ребята, которые делают Studline.<br>Наши руководители и кураторы, которые всегда помогут и ответят на любые вопросы.",
    "font-family:Actay,Inter,sans-serif;font-size:32px;line-height:1.2;letter-spacing:-0.64px;color:#2F2D24;text-align:center;align-items:center;justify-content:flex-start;"))
for src, x in [(A["port1"], 66), (A["port2"], 332), (A["port3"], 598), (A["port4"], 864), (A["port5"], 1130)]:
    parts.append(frame(x, 5230, 242, 322, src))
names = [
    (66, 5560, 238, 38, "Инга Егорова"),
    (332, 5560, 277, 76, "Айсылу<br>Ильясова"),
    (600, 5561, 232, 76, "Кристина<br>Михайловна"),
    (864, 5560, 245, 76, "Дарья<br>Емельянова"),
    (1135, 5561, 223, 38, "Ксения Рижак"),
]
for x, y, w, h, name in names:
    parts.append(text(x, y, w, h, name,
        "font-family:Actay,Inter,sans-serif;font-size:32px;line-height:1.2;letter-spacing:-0.64px;color:#2F2D24;"))
roles = [
    (66, 5622, 238, 48, "Основатель медиацентра Studline"),
    (332, 5644, 277, 96, "Руководитель медиацентра<br>и куратор направления «Видео»"),
    (598, 5644, 232, 48, "Куратор направления «SMM»"),
    (864, 5643, 226, 48, "Куратор направления «Фото»"),
    (1130, 5518, 259, 152, "Куратор направления «Дизайн»"),
]
for x, y, w, h, role in roles:
    parts.append(text(x, y, w, h, role,
        "font-family:Actay,Inter,sans-serif;font-size:20px;line-height:1.2;letter-spacing:-0.4px;color:#2F2D24;"))

# BLOCK 7
parts.append('<div id="connect" style="position:absolute;left:0;top:5859px;width:1px;height:1px"></div>')
collage = [
    (-12, 5859, 698, 433, A["c5"], "bottom"),
    (686, 5861, 754, 503, A["c1"], "cover"),
    (-12, 6292, 457, 640, A["c6"], "cover"),
    (373, 6241, 476, 339, A["c7"], "cover"),
    (669, 6303, 788, 463, A["c2"], "bottom"),
    (332, 6580, 558, 372, A["c4"], "cover"),
    (924, 6682, 516, 344, A["c3"], "bottom"),
    (762, 6737, 324, 215, A["c8"], "cover"),
]
for x, y, w, h, src, fit in collage:
    parts.append(frame(x, y, w, h, src, extra_img=f"inset:0;width:100%;height:100%;object-fit:{'cover' if fit=='cover' else 'cover'};object-position:{'center bottom' if fit=='bottom' else 'center'};"))
for x, y in [(-16, 6652), (529, 5899), (1182, 6650)]:
    parts.append(f'<img alt="" src="assets/{A["star7"]}" style="position:absolute;left:{x}px;top:{y}px;width:267.35px;height:228.69px">')
parts.append('<div style="position:absolute;left:0;top:5859px;width:1440px;height:1113px;background:rgba(47,45,36,0.6)"></div>')
parts.append(text(96, 5917, 504, 392, "Твой<br><br>начинается здесь",
    "font-family:'Bebas Neue Pro','Bebas Neue','Oswald',sans-serif;font-size:130px;line-height:0.75;letter-spacing:-2.6px;color:#FCFBF4;"))
parts.append(text(102, 6025, 362, 101, "CONNECT",
    "font-family:'Bebas Neue Pro','Bebas Neue','Oswald',sans-serif;font-size:134.457px;line-height:0.75;letter-spacing:-2.689px;color:#FA4C41;"))
parts.append(text(105, 6375, 809, 114,
    "Мечтал попробовать себя в репортерстве или просто хорошо пишешь тексты? Стань частичкой нашей тёплой команды медийщиков)",
    "font-family:Actay,Inter,sans-serif;font-size:32px;line-height:1.2;letter-spacing:-0.64px;color:#F2F0F1;"))
parts.append('''<button type="button" style="position:absolute;left:102px;top:6541px;width:275.647px;height:71px;background:#FA4C41;border:0;border-radius:27.565px;padding:0;cursor:default">
  <span style="position:absolute;left:29.24px;top:20.05px;width:217px;height:32px;display:flex;align-items:flex-end;font-family:Actay,Inter,sans-serif;font-size:26.729px;line-height:1.2;letter-spacing:-0.535px;color:#FFFFFF">узнать о наборе</span>
</button>''')
parts.append(text(1177, 5910, 156, 38, "connect",
    "font-family:Actay,Inter,sans-serif;font-size:32px;line-height:1.2;letter-spacing:-0.64px;color:#FCFBF4;text-transform:uppercase;"))

# footer
parts.append('<div style="position:absolute;left:0;top:6802px;width:1440px;height:427px;background:#C0EAE8"></div>')
parts.append(text(96, 6845, 356, 202, "НА<br>СВЯЗИ",
    "font-family:'Bebas Neue Pro',Oswald,'Bebas Neue',sans-serif;font-weight:500;font-size:134.457px;line-height:1.2;letter-spacing:-0.02em;color:#D40436;white-space:nowrap;transform:none;overflow:visible;justify-content:flex-start;align-items:flex-start;z-index:5;width:max-content;height:auto;",
    tag="h2", attrs='id="contacts"'))
parts.append(text(560, 6971, 628, 76,
    "Есть идея проекта или хочешь присоединиться к команде? Давай создавать истории вместе.",
    "font-family:Actay,Inter,sans-serif;font-size:32px;line-height:1.2;letter-spacing:-0.64px;color:#201F19;z-index:5;"))
parts.append(f'<img alt="" src="assets/{A["starF"]}" style="position:absolute;left:-31px;top:7167px;width:267.35px;height:228.69px;z-index:1;pointer-events:none">')
parts.append(f'<img alt="" src="assets/{A["starF2"]}" style="position:absolute;left:1221px;top:6729px;width:256.69px;height:265.4px">')

html = f'''<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>STUDLINE</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&amp;family=Oswald:wght@500;700&amp;family=Lato:ital,wght@0,400;1,400&amp;display=swap">
<style>
  html {{
    scroll-behavior: smooth;
    scroll-padding-top: 94px;
    background: #FCFBF4;
  }}
  body {{
    margin: 0;
    background: #FCFBF4;
    overflow-x: hidden;
    min-height: 100vh;
  }}
  #stage {{
    width: 100%;
    overflow: clip;
    background: #FCFBF4;
    min-height: 100%;
  }}
  #page {{
    position: relative;
    width: 1440px;
    height: 7229px;
    margin: 0 auto;
    /* clip (not hidden): overflow:hidden still allows hash-nav to scroll #page
       when absolute children (footer doodle) extend past 7229 → cream underfold */
    overflow: clip;
    background: #FCFBF4;
    transform-origin: top left;
  }}
  #topnav {{
    position: fixed;
    top: 0;
    left: 0;
    width: 1440px;
    height: 94px;
    z-index: 1000;
    pointer-events: none;
    transform-origin: top left;
  }}
  #topnav > * {{ pointer-events: auto; }}
  #mnav {{
    display: none;
    position: fixed;
    top: 0; left: 0; right: 0;
    z-index: 1100;
    background: #D40436;
    color: #FCFBF4;
    font-family: Lato, sans-serif;
  }}
  #mnav .mnav-bar {{
    display: flex; align-items: center; justify-content: space-between;
    height: 56px; padding: 0 14px; gap: 12px;
  }}
  #mnav .mnav-logo {{ color: #FCFBF4; text-decoration: none; font-size: 20px; letter-spacing: 0.04em; font-weight: 700; }}
  #mnav-toggle {{
    border: 1px solid #FCFBF4; background: transparent; color: #FCFBF4;
    border-radius: 999px; padding: 8px 14px; font-size: 14px; cursor: pointer;
  }}
  #mnav-panel {{
    display: none; flex-direction: column; padding: 8px 14px 16px;
    background: #D40436; border-top: 1px solid rgba(252,251,244,0.25);
  }}
  #mnav-panel.open {{ display: flex; }}
  #mnav-panel a {{
    color: #FCFBF4; text-decoration: none; font-size: 18px; padding: 12px 0;
    border-bottom: 1px solid rgba(252,251,244,0.15);
  }}
  #mnav-panel a:last-child {{ border-bottom: 0; }}
  .mark {{ position: absolute; }}
  .mark img {{ position: absolute; left: 18%; top: 16%; width: 64%; height: 68%; object-fit: contain; }}
  .mark .c {{ position: absolute; width: 22%; height: 26%; }}
  .mark .c::before, .mark .c::after {{ content: ""; position: absolute; background: var(--c); }}
  .mark .c::before {{ width: 3.4px; height: 100%; left: 0; top: 0; }}
  .mark .c::after {{ height: 3.6px; width: 100%; left: 0; top: 0; }}
  .mark .tl {{ left: 0; top: 0; }}
  .mark .tr {{ right: 0; top: 0; transform: scaleX(-1); }}
  .mark .bl {{ left: 0; bottom: 0; transform: scaleY(-1); }}
  .mark .br {{ right: 0; bottom: 0; transform: scale(-1); }}
  button, a {{ font: inherit; }}
  @media (max-width: 900px) {{
    html {{ scroll-padding-top: 56px; }}
    #topnav {{ display: none; }}
    #mnav {{ display: block; }}
    #stage {{ margin-top: 56px; }}
  }}
</style>
</head>
<body>
<header id="mnav" aria-label="Мобильная навигация">
  <div class="mnav-bar">
    <a class="mnav-logo nav-home" href="/" title="Наверх">studline</a>
    <button type="button" id="mnav-toggle" aria-expanded="false" aria-controls="mnav-panel">Меню</button>
  </div>
  <nav id="mnav-panel">
    <a href="#tasks">О нас</a>
    <a href="#directions">Направления</a>
    <a href="#reports">Репортажи</a>
    <a href="#team">Команда</a>
    <a href="#connect">Connect</a>
    <a href="#contacts">Контакты</a>
  </nav>
</header>
{nav_html}
<div id="stage">
<main id="page">
{chr(10).join(parts)}
</main>
</div>
<script>
(function () {{
  var PAGE_H = 7229;
  var page = document.getElementById('page');
  var stage = document.getElementById('stage');
  var toggle = document.getElementById('mnav-toggle');
  var panel = document.getElementById('mnav-panel');
  function lockPageScroll() {{
    if (page && page.scrollTop) page.scrollTop = 0;
  }}
  function clearHash() {{
    if (!location.hash) return;
    history.replaceState(null, '', location.pathname + location.search);
  }}
  function goHome(e) {{
    if (e) e.preventDefault();
    lockPageScroll();
    clearHash();
    var root = document.documentElement;
    var prev = root.style.scrollBehavior;
    root.style.scrollBehavior = 'auto';
    window.scrollTo(0, 0);
    root.style.scrollBehavior = prev;
    clearHash();
    if (panel) {{
      panel.classList.remove('open');
      if (toggle) toggle.setAttribute('aria-expanded', 'false');
    }}
  }}
  function clearHashIfTop() {{
    if ((window.scrollY || window.pageYOffset || 0) < 2) clearHash();
  }}
  function fit() {{
    var cw = document.documentElement.clientWidth || window.innerWidth;
    // Always match viewport width: scale down on mobile, scale up on >1440
    // so large screens (1920/2560) have no cream/white side letterboxing.
    var s = cw / 1440;
    var topnav = document.getElementById('topnav');
    page.style.transformOrigin = 'top left';
    page.style.transform = 'scale(' + s + ')';
    page.style.marginLeft = '0';
    stage.style.height = Math.ceil(PAGE_H * s) + 'px';
    if (topnav) {{
      topnav.style.transform = 'scale(' + s + ')';
      topnav.style.left = '0';
    }}
    if (cw > 900) {{
      document.documentElement.style.scrollPaddingTop = Math.round(94 * s) + 'px';
    }} else {{
      document.documentElement.style.scrollPaddingTop = '';
    }}
    lockPageScroll();
  }}
  fit();
  window.addEventListener('resize', fit);
  window.addEventListener('hashchange', lockPageScroll);
  window.addEventListener('scroll', function () {{
    lockPageScroll();
    clearHashIfTop();
  }}, {{passive: true}});
  document.querySelectorAll('.nav-home').forEach(function (a) {{
    a.addEventListener('click', goHome);
  }});
  document.querySelectorAll('#topnav a[href^="#"], #mnav-panel a[href^="#"]').forEach(function (a) {{
    a.addEventListener('click', function () {{
      lockPageScroll();
      requestAnimationFrame(lockPageScroll);
      setTimeout(lockPageScroll, 0);
      setTimeout(lockPageScroll, 100);
      setTimeout(lockPageScroll, 400);
      setTimeout(lockPageScroll, 900);
    }});
  }});
  if (toggle && panel) {{
    toggle.addEventListener('click', function () {{
      var open = panel.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    }});
    panel.querySelectorAll('a').forEach(function (a) {{
      a.addEventListener('click', function () {{
        panel.classList.remove('open');
        toggle.setAttribute('aria-expanded', 'false');
      }});
    }});
  }}
}})();
</script>
</body>
</html>
'''
OUT.write_text(html)
print("wrote", OUT, "bytes", OUT.stat().st_size)
