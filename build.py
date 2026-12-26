# Generates the 10 province/history pages from one template. Run: python build.py
import html
SOCIAL=[("Facebook","f","https://www.facebook.com/"),("Instagram","IG","https://www.instagram.com/"),("YouTube","▶","https://www.youtube.com/")]
P=[
dict(f="cairo",n="Cairo & Giza",hero="cairo-hero.jpg",hh="cairo-history.jpg",sub="Where the last wonder of the ancient world still stands",
intro=["Cairo, Egypt's vast capital, sits beside the Nile at the point where the river opens into its delta. Just west, on the Giza plateau, the pyramids rise as the most recognisable monuments of the Old Kingdom.","The region blends pharaonic, Coptic, Islamic and modern layers in one place. Visitors can move from 4,500-year-old tombs to medieval mosques and busy bazaars in a single day."],
att=[("The Great Pyramids of Giza","Built for the Fourth Dynasty kings Khufu, Khafre and Menkaure, the Great Pyramid is the only surviving wonder of the ancient world.","cairo-1.avif","𓉴"),("The Great Sphinx","A limestone colossus with a lion's body and a human head, carved from the bedrock of the Giza plateau.","cairo-2.jpg","𓃩"),("The Egyptian Museum","Housed in Tahrir Square since 1902, it holds one of the world's largest collections of pharaonic antiquities.","cairo-3.jpg","𓁹")],
hi=["The Cairo and Giza area has been central to Egyptian history for over four millennia. Nearby Memphis was the capital of the Old Kingdom, and the Giza pyramids were raised in the Fourth Dynasty as royal tombs.","The modern city grew later: Fustat after the Arab conquest, then al-Qahira, founded by the Fatimids in 969 CE. Together the layers make the area one of the richest archaeological landscapes on earth."],
facts=[("Khufu's pyramid","The Great Pyramid was built for King Khufu in the Fourth Dynasty, roughly 2600–2500 BCE."),("Carved from rock","The Sphinx was cut from the natural limestone of the Giza plateau and is generally linked to King Khafre."),("Memphis","Memphis, just south of Giza, was the administrative capital of the Old Kingdom."),("Islamic Cairo","Historic Cairo is a UNESCO World Heritage Site, known for its medieval mosques and gates.")],
tl=[("c. 2686–2181 BCE","Old Kingdom: Memphis is the capital and the Giza pyramids are built."),("641 CE","Arab forces take Egypt and found Fustat, a forerunner of Cairo."),("969 CE","The Fatimids found al-Qahira, the walled royal city."),("Late 12th century","Saladin begins the Citadel of Cairo."),("1902","The Egyptian Museum opens its doors in Tahrir Square.")],
gal=["cairo-history.jpg","cairo-1.avif","cairo-2.jpg","cairo-3.jpg"]),
dict(f="luxor",n="Luxor",hero="luxor-hero.jpg",hh="luxor-history.jpg",sub="The world's greatest open-air museum",
intro=["Luxor stands on the site of ancient Thebes, the New Kingdom capital and the home of the god Amun. The Nile divides the city into the East Bank of temples and the West Bank of tombs.","Its colossal temples and royal necropolis make it among the densest concentrations of monuments anywhere. Sunrise balloon flights and felucca rides add a modern layer."],
att=[("Karnak Temple","A vast complex of temples, pylons and obelisks, developed over about two thousand years and dedicated chiefly to Amun-Ra.","luxor1.jpg","𓋹"),("Valley of the Kings","The royal burial ground of New Kingdom pharaohs, cut into the cliffs of the West Bank and including the tomb of Tutankhamun.",None,"𓂀"),("Luxor Temple","Built largely by Amenhotep III and Ramesses II, it stands in the middle of the modern city.",None,"𓏏")],
hi=["Thebes rose to prominence in the Middle Kingdom and became Egypt's religious and political centre in the New Kingdom, when pharaohs such as Hatshepsut, Thutmose III and Ramesses II built on both banks.","Rulers chose hidden rock-cut tombs in the Valley of the Kings instead of pyramids. Ancient Thebes was inscribed as a UNESCO World Heritage Site in 1979."],
facts=[("Capital of Amun","Thebes was the cult centre of Amun, who later merged with Ra as Amun-Ra."),("Layers of Karnak","Karnak was expanded by successive kings over roughly two thousand years."),("Tutankhamun's tomb","Howard Carter discovered it in 1922 in the Valley of the Kings."),("Avenue of Sphinxes","A processional avenue links Karnak and Luxor Temple.")],
tl=[("c. 2055 BCE","Middle Kingdom: Thebes becomes a major power."),("c. 1550–1070 BCE","New Kingdom: Thebes is the capital; Karnak grows and royal tombs are cut in the valley."),("1922","Howard Carter discovers the tomb of Tutankhamun."),("1979","Ancient Thebes is inscribed as a UNESCO World Heritage Site.")],
gal=["luxor-history.jpg","luxor1.jpg"]),
dict(f="aswan",n="Aswan",hero="aswan-hero.jpg",hh="aswan-hero.jpg",sub="Egypt's golden southern gateway on the Nile",
intro=["Aswan, Egypt's southern frontier, lies beside the First Cataract of the Nile, where granite boulders break the river into rapid channels. It was ancient Egypt's gateway to Nubia and Africa.","Today it is known for its calm pace, felucca sailing, and Nubian culture. It is also the base for visiting Abu Simbel."],
att=[("Philae Temple","The temple of Isis, moved to Agilkia Island in the 1970s to save it from the rising waters behind the Aswan dams.","aswan-1.jpg","𓆗"),("Abu Simbel Temples","Two rock-cut temples built by Ramesses II, relocated in the 1960s in a UNESCO-led rescue.","aswan-2.jpg","𓉐"),("Nubian Village","Brightly painted houses and warm hospitality show living Nubian traditions on the Nile's west bank.",None,"𓇳")],
hi=["Ancient Aswan, known as Swenet, was a trading and quarrying hub. Its granite supplied obelisks and statues for monuments across Egypt, and Elephantine Island guarded the southern border.","In the 20th century, the Aswan High Dam (built 1960–1970) created Lake Nasser and led to the international campaign that moved Abu Simbel and Philae."],
facts=[("Granite quarries","Aswan granite was used for obelisks, statues and temple elements. The Unfinished Obelisk remains in its quarry."),("Moved monuments","Abu Simbel was dismantled and rebuilt on higher ground between 1964 and 1968."),("Elephantine","The island was an ancient trading post and frontier town."),("Cult of Isis","Philae was a major centre for the worship of Isis.")],
tl=[("Old Kingdom","Swenet emerges as the southern border town and quarry source."),("c. 1264 BCE","Ramesses II builds the Abu Simbel temples."),("1960–1970","The Aswan High Dam is built."),("1964–1980","Abu Simbel and Philae are relocated by UNESCO-led campaigns.")],
gal=["aswan-1.jpg","aswan-2.jpg"]),
dict(f="alex",n="Alexandria",hero="alex-hero.jpg",hh="alex-hero.jpg",sub="The Mediterranean pearl founded by Alexander the Great",
intro=["Alexandria was founded by Alexander the Great in 331 BCE and became the Ptolemaic capital and a famous centre of learning. It still looks out across the Mediterranean, with a cosmopolitan character.","Visitors find Greco-Roman remains, a medieval fortress, a modern library and seafront cafés, all within one city."],
att=[("Bibliotheca Alexandrina","A modern library and cultural centre opened in 2002, recalling the ancient Library of Alexandria.","alex-1.jpg","𓏞"),("Qaitbay Citadel","A 15th-century fortress built by Sultan Qaitbay on the site of the ancient Pharos lighthouse.","alex-2.jpg","𓉗"),("Pompey's Pillar","A Roman-era granite column about 25 metres tall, erected in honour of Emperor Diocletian.","alex-3.jpg","𓉠")],
hi=["After Alexander's death, the Ptolemies made Alexandria their capital. The Pharos lighthouse, completed in the early 3rd century BCE, and the Library and Mouseion made the city a hub of science and scholarship.","It later became a major Roman and Byzantine port. The sea has covered parts of the ancient royal quarter, and underwater archaeology continues to reveal them."],
facts=[("Pharos lighthouse","One of the Seven Wonders, built in the early 3rd century BCE on Pharos island."),("Great Library","The Ptolemaic Library was part of a research institution, the Mouseion."),("Qaitbay's fortress","Built in 1477 CE using material from the fallen Pharos."),("Sunken city","Remains of ancient buildings lie submerged near the eastern harbour.")],
tl=[("331 BCE","Alexander the Great founds the city."),("c. 280 BCE","The Pharos lighthouse is completed under the early Ptolemies."),("30 BCE","Roman rule begins after Cleopatra VII's death."),("1477 CE","Sultan Qaitbay completes his citadel."),("2002","The Bibliotheca Alexandrina opens.")],
gal=["alex-1.jpg","alex-2.jpg","alex-3.jpg"]),
dict(f="sinai",n="South Sinai",hero="sinai-hero.jpg",hh="sinai-hero.jpg",sub="Where desert peaks meet the Red Sea",
intro=["South Sinai is a landscape of granite mountains, wadis and coral-rich coast. It holds some of the oldest sites of pilgrimage in the world and is sacred to Judaism, Christianity and Islam.","Visitors can climb at dawn, walk through Bedouin valleys and dive some of the Red Sea's most spectacular reefs."],
att=[("Mount Sinai","Traditionally identified as the mountain of Moses, it rises to about 2,285 metres and is famous for dawn climbs.","sinai-1.jpg","𓂧"),("Saint Catherine's Monastery","A fortified monastery founded in the 6th century CE under Emperor Justinian, one of the oldest continuously inhabited monasteries.","sinai-2.jpg","𓉻"),("Ras Mohammed National Park","Egypt's first national park, protecting coral reefs, mangroves and marine life at the tip of the peninsula.","sinai-3.jpg","𓆝")],
hi=["Sinai was a route between Africa and Asia, and the ancient Egyptians mined turquoise and copper there. Its monasteries and pilgrim routes grew over later centuries.","Saint Catherine's was founded in the 6th century CE and holds a renowned library of manuscripts. The area was inscribed by UNESCO in 2002."],
facts=[("Turquoise mines","Egyptians mined turquoise and copper in western Sinai, notably at Serabit el-Khadim."),("Sacred ground","The area has long been tied to Moses in Jewish, Christian and Islamic tradition."),("Manuscript library","Saint Catherine's holds one of the oldest continuously operating libraries of manuscripts."),("Protected reefs","Ras Mohammed became a national park in 1983.")],
tl=[("Pharaonic period","Egyptian expeditions mine turquoise and copper."),("6th century CE","Saint Catherine's Monastery is founded under Justinian."),("1983","Ras Mohammed is declared a national park."),("2002","Saint Catherine Area is inscribed by UNESCO.")],
gal=["sinai-1.jpg","sinai-2.jpg","sinai-3.jpg"]),
]
e=html.escape
def shell(title,body,page,bg=None):
    nav="".join(f'<li><a href="{p["f"]}.html">{e(p["n"])}</a></li>' for p in P)
    soc="".join(f'<a class="fab" href="{u}" target="_blank" rel="noopener noreferrer" aria-label="{n}">{g}</a>' for n,g,u in SOCIAL)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)} | Egypt</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=Amiri&family=Cairo:wght@400;600&family=Cinzel:wght@500;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="css/style.css">
</head>
<body>
{"" if page=="index" else f"""<header class="navbar"><div class="container">
  <a class="logo" href="index.html">EGYPT</a>
  <button class="nav-toggle" aria-label="Toggle menu" aria-expanded="false" aria-controls="nav-links">☰</button>
  <nav aria-label="Main"><ul class="nav-links" id="nav-links">{nav}</ul></nav>
</div></header>"""}
<main>
{body}
</main>
<footer><p>Egypt: a journey through thousands of years of civilization.</p></footer>
<div class="side-actions">
  <button class="fab" id="contact-open" aria-label="Contact us" aria-haspopup="dialog">✉</button>
  {soc}
  <button class="fab" id="music-toggle" aria-label="Play music" aria-pressed="false">♪̸</button>
</div>
<div class="modal-backdrop" id="contact-modal">
 <div class="modal" role="dialog" aria-modal="true" aria-labelledby="contact-title">
  <button class="modal-close" aria-label="Close contact form">×</button>
  <h2 id="contact-title">Contact us</h2>
  <form id="contact-form" novalidate>
   <div class="field"><label for="name">Full name</label><input id="name" required autocomplete="name"><span class="error" id="name-error"></span></div>
   <div class="field"><label for="email">Email address</label><input id="email" type="email" required autocomplete="email"><span class="error" id="email-error"></span></div>
   <div class="field"><label for="subject">Subject</label><input id="subject" required><span class="error" id="subject-error"></span></div>
   <div class="field"><label for="message">Message</label><textarea id="message" rows="4" required></textarea><span class="error" id="message-error"></span></div>
   <button class="btn" type="submit">SEND MESSAGE</button>
   <p id="form-status" role="status"></p>
  </form>
 </div>
</div>
<audio id="background-music" src="audio/oud.mp3" loop preload="auto"></audio>
<script type="module" src="js/main.js"></script>
</body>
</html>'''
def card(a,alt):
    t,d,img,g=a
    m=f'<img src="images/{img}" alt="{e(t)}" loading="lazy">' if img else f'<span aria-hidden="true">{g}</span>'
    return f'<article class="card reveal"><div class="card-media">{m}</div><div class="card-body"><h3>{e(t)}</h3><p>{e(d)}</p></div></article>'
def province(p):
    c="".join(card(a,p["n"]) for a in p["att"])
    body=f'''<section class="hero sub" style="--bg:url('images/{p["hero"]}')"><div class="container"><div class="cartouche"><h1>{e(p["n"])}</h1></div><p class="subtitle">{e(p["sub"])}</p></div></section>
<section><div class="container"><h2 class="section-title reveal">Introduction</h2><div class="divider"></div>
{"".join(f'<p class="lead reveal">{e(x)}</p>' for x in p["intro"])}</div></section>
<section style="background:var(--surface-dark)"><div class="container"><h2 class="section-title reveal">Featured Locations</h2><div class="divider"></div><div class="grid">{c}</div>
<div class="btn-row"><a class="btn" href="{p["f"]}-history.html">EXPLORE HISTORY</a></div></div></section>'''
    return shell(p["n"],body,p["f"])
def history(i,p):
    pv,nx=P[i-1],P[(i+1)%5]
    facts="".join(f'<article class="card fact reveal"><span class="icon" aria-hidden="true">{g}</span><h3>{e(t)}</h3><p>{e(d)}</p></article>' for (t,d),g in zip(p["facts"],"𓋹𓂀𓆣𓏏"))
    tl="".join(f'<div class="t-item reveal"><time>{e(a)}</time><p>{e(b)}</p></div>' for a,b in p["tl"])
    gal="".join(f'<figure class="reveal"><img src="images/{g}" alt="{e(p["n"])} view {k+1}" loading="lazy"></figure>' for k,g in enumerate(p["gal"]))
    body=f'''<section class="hero sub" style="--bg:url('images/{p["hh"]}')"><div class="container"><div class="cartouche"><h1>{e(p["n"])}</h1></div><p class="eyebrow" style="margin-top:20px">HISTORY &amp; RUINS</p></div></section>
<section><div class="container"><h2 class="section-title reveal">Historical Overview</h2><div class="divider"></div>{"".join(f'<p class="lead reveal">{e(x)}</p>' for x in p["hi"])}</div></section>
<section style="background:var(--surface-dark)"><div class="container"><h2 class="section-title reveal">Archaeological Facts</h2><div class="divider"></div><div class="grid">{facts}</div></div></section>
<section><div class="container"><h2 class="section-title reveal">Timeline</h2><div class="divider"></div><div class="timeline">{tl}</div></div></section>
<section style="background:var(--surface-dark)"><div class="container"><h2 class="section-title reveal">Gallery</h2><div class="divider"></div><div class="gallery">{gal}</div>
<div class="btn-row"><a class="btn" href="{pv["f"]}-history.html">PREVIOUS DESTINATION</a><a class="btn" href="{p["f"]}.html">BACK TO {e(p["n"].upper())}</a><a class="btn" href="{nx["f"]}-history.html">NEXT DESTINATION</a></div></div></section>'''
    return shell(p["n"]+" History",body,p["f"])
landing='''<section class="hero full" style="--bg:url('images/home-hero.jpg')"><div class="particles" aria-hidden="true"></div><div class="container">
<p class="eyebrow">DISCOVER THE LAND OF PHARAOHS</p><div class="cartouche" style="margin-top:20px"><h1>EGYPT</h1></div>
<p class="subtitle">Where Ancient Wonders Meet Timeless Beauty</p>
<div class="btn-row"><a class="btn" id="enter-egypt" href="cairo.html">ENTER EGYPT</a></div></div></section>'''
w=lambda f,s:open(f,"w",encoding="utf-8").write(s)
w("index.html",shell("Discover the Land of Civilization",landing,"index"))
for i,p in enumerate(P):
    w(p["f"]+".html",province(p)); w(p["f"]+"-history.html",history(i,p))
print("done")
