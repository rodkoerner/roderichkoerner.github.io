#!/usr/bin/env python3
"""Builds the bilingual static site into ../out (GitHub Pages ready)."""
import json, pathlib, html

OUT = pathlib.Path(__file__).resolve().parent
DOMAIN = "https://roderichkoerner.de"
LINKEDIN = "https://www.linkedin.com/in/rodkoerner"
VIANU_URL = "https://vianu247.com"

C = {
 "en": {
  "lang": "en", "other": "de", "other_label": "DE",
  "title": "Roderich Körner-Rehn | Entrepreneur & Innovation Strategist",
  "desc": "Entrepreneur and innovation strategist building businesses at the intersection of technology, entrepreneurship, transformation and innovation.",
  "nav": [("about", "About"), ("ventures", "Ventures"), ("experience", "Experience"), ("insights", "Insights"), ("contact", "Contact")],
  "role": "Entrepreneur. Innovation Strategist.",
  "h1": "Turning ideas into impact.",
  "lead": "I build businesses, challenge conventions and create opportunities at the intersection of entrepreneurship, technology and innovation.",
  "lead2": "From hospitality and business transformation to AI-driven products and new business models, my work has been driven by one question: how can we make things better, and turn that potential into reality?",
  "cta1": "Discover my journey", "cta2": "Explore my ventures",
  "tags": ["Entrepreneurship", "Innovation", "Transformation", "Technology"],
  "intro_h": "Good ideas matter. Making them happen is the work.",
  "intro": [
    "I am an entrepreneur and innovation strategist with a background spanning hospitality, business development, organizational transformation and technology.",
    "Over the years I have worked across different industries, built and developed businesses, led teams and explored new ways of creating value.",
    "My approach combines strategic perspective with operational experience. I want to understand the details, challenge established thinking and turn opportunities into tangible results.",
    "Today my entrepreneurial focus includes AI, digital business models, personalized products and technology-enabled innovation."],
  "about_k": "About", "about_h": "Different industries. One entrepreneurial mindset.",
  "about": [
    "My professional journey began in hospitality, an industry that shows you quickly what business is about. Customers, people, quality, processes and economics stop being abstract when you are responsible for making a business work every single day.",
    "Over more than 25 years in professional gastronomy I learned to understand businesses from the ground up. As owner of WOYTON Rheinland I experienced the challenges and opportunities of operating, developing and growing a business first hand.",
    "My interests then moved beyond hospitality. Business development, strategy, knowledge management and organizational transformation became central themes of my work. I explored how organizations can adapt, how knowledge can be preserved and how established businesses can prepare for the future.",
    "Entrepreneurship brought these experiences together. Through Omega Works and ventures such as VIANU, I continue to explore how technology, creativity and entrepreneurial thinking can create practical solutions."],
  "about_img_alt": "Roderich Körner-Rehn in an elevator",
  "phil_k": "Philosophy", "phil_h": "Think big. Understand the details. Make it happen.",
  "phil_intro": "Good entrepreneurship needs three things.",
  "phil": [("Perspective", "Understanding markets, people, opportunities and the bigger picture."),
           ("Substance", "Knowing the product, the customer, the processes and the details behind the business model."),
           ("Execution", "Making decisions, testing assumptions, learning from setbacks and moving forward.")],
  "phil_out": "The most interesting opportunities often appear where different disciplines meet. That is where I like to work.",
  "vent_k": "Ventures", "vent_h": "Building businesses. Creating new opportunities.",
  "vent_intro": "My entrepreneurial activities span different industries and business models. Each venture is a chapter of my professional journey, tied together by the aim of creating practical value.",
  "ventures": [
    {"name": "VIANU", "tag": "Technology meets human needs.", "status": "Current venture",
     "body": ["VIANU makes personalized foot health solutions more accessible through digital measurement, AI-supported analysis and additive manufacturing.",
              "The idea comes from a problem I met throughout my years in hospitality: people who spend their working lives standing often accept physical discomfort as part of the job. I believe technology can change that.",
              "VIANU explores a new approach to personalized insoles, connecting digital processes with individual products and scalable production."],
     "focus": "AI · Digital health · 3D printing · Personalization · Employee wellbeing",
     "link": (VIANU_URL, "Visit VIANU")},
    {"name": "Omega Works", "tag": "Entrepreneurship and business development.", "status": "Entrepreneurial activities",
     "body": ["Omega Works holds my activities in business consulting and hospitality-related franchise licensing.",
              "It builds on my experience in gastronomy and my understanding of operational business models, entrepreneurship and commercial development."],
     "focus": "Business development · Consulting · Hospitality · Franchise models", "link": None},
    {"name": "WOYTON Rheinland", "tag": "Where my entrepreneurial thinking took shape.", "status": "Entrepreneurial roots",
     "body": ["My years as owner of WOYTON Rheinland shaped my understanding of entrepreneurship.",
              "Hospitality combines customer experience, product quality, operational excellence, people management and commercial responsibility. My involvement went well beyond day-to-day operations. I developed a deep appreciation for the details behind quality, from coffee and barista expertise to processes, teams and customer experience.",
              "That experience still influences how I approach business and innovation."],
     "focus": "Hospitality · Entrepreneurship · Operations · Quality · Customer experience", "link": None}],
  "exp_k": "Experience", "exp_h": "From operational entrepreneurship to technology-driven innovation.",
  "exp_intro": "My professional experience is defined by a willingness to enter new industries, learn new disciplines and build businesses around emerging opportunities.",
  "timeline": [
    ("Since 1996", "Hospitality & Operations", "First restaurant service experience at Meyer & Freemann in Düsseldorf-Kalkum, followed by more than 25 years in professional gastronomy, including entrepreneurial responsibility as owner of WOYTON Rheinland. Coffee expertise, barista and AeroPress competitions, quality standards and team leadership."),
    ("2003–2006", "Studies", "FOM University of Applied Sciences for Economics and Management, International Management and Controlling."),
    ("2020s", "Business Development & Transformation", "Strategy, organizational development, knowledge management and transformation work with established Mittelstand companies, including involvement with Business Markers."),
    ("2021", "Entrepreneurship & Consulting", "Omega Works: consulting and hospitality-related franchise licensing."),
    ("Today", "Technology & Innovation", "Building VIANU around AI-supported digital processes, personalized products and additive manufacturing.")],
  "dev_h": "Professional development",
  "dev": ["Scrum Master", "Enterprise Design Thinking Practitioner (IBM)", "Systemic Organizational Development", "B Leaders Training Germany", "Sustainability fundamentals"],
  "langs": "Languages: German and English (native/bilingual), French (professional proficiency).",
  "ins_k": "Insights", "ins_h": "Ideas are only the beginning.",
  "ins_intro": "I am interested in how businesses evolve, how organizations learn and how entrepreneurial thinking creates new opportunities. My writing covers:",
  "topics": ["Entrepreneurship and business building", "Innovation and emerging technologies", "Business transformation", "Knowledge management", "Leadership and organizational development", "Sustainable business models", "Lessons from hospitality and operational excellence"],
  "ed_h": "Selected editorial work",
  "ed": [("Sherpa Stories", "A newsletter project spanning more than five years, concluding with its final edition in January 2026."),
         ("Die Brücke der Generationen", "Perspectives on knowledge management, generational transition and transformation (March 2024, German)."),
         ("Was der Mittelstand von Gastronomen lernen kann", "What established companies can learn from hospitality (January 2024, German).")],
  "ed_cta": "Read my articles on LinkedIn",
  "con_k": "Contact", "con_h": "Let's create something meaningful.",
  "con": ["I enjoy connecting with entrepreneurs, business leaders, investors, innovators and people who see opportunities where others see obstacles.",
          "Whether you are exploring a business idea, looking for a strategic partner or want to exchange perspectives, I would be glad to hear from you."],
  "con_cta": "Get in touch on LinkedIn",
  "hero_alt": "Roderich Körner-Rehn at Lightroast", "hero_alt3": "Portrait of Roderich Körner-Rehn",
  "imprint": "Legal notice", "privacy": "Privacy", "imprint_slug": "legal.html", "privacy_slug": "privacy.html",
  "rights": "All rights reserved.", "skip": "Skip to content", "menu": "Menu",
 },
 "de": {
  "lang": "de", "other": "en", "other_label": "EN",
  "title": "Roderich Körner-Rehn | Unternehmer & Innovationsstratege",
  "desc": "Unternehmer und Innovationsstratege. Ich baue Unternehmen an der Schnittstelle von Technologie, Unternehmertum, Transformation und Innovation.",
  "nav": [("about", "Über mich"), ("ventures", "Unternehmen"), ("experience", "Erfahrung"), ("insights", "Insights"), ("contact", "Kontakt")],
  "role": "Unternehmer. Innovationsstratege.",
  "h1": "Aus Ideen wird Wirkung.",
  "lead": "Ich entwickle Unternehmen, hinterfrage Konventionen und schaffe neue Perspektiven an der Schnittstelle von Unternehmertum, Technologie und Innovation.",
  "lead2": "Von der Gastronomie über die Unternehmenstransformation bis zu KI-basierten Produkten und neuen Geschäftsmodellen verbindet meine Arbeit eine Frage: Wie können wir Dinge besser machen und aus Möglichkeiten konkrete Realität werden lassen?",
  "cta1": "Meine Geschichte entdecken", "cta2": "Meine Unternehmen kennenlernen",
  "tags": ["Unternehmertum", "Innovation", "Transformation", "Technologie"],
  "intro_h": "Gute Ideen zählen. Sie umzusetzen ist die eigentliche Arbeit.",
  "intro": [
    "Ich bin Unternehmer und Innovationsstratege mit beruflichem Hintergrund in der Gastronomie, Unternehmensentwicklung, Organisationsveränderung und Technologie.",
    "Im Laufe meiner Laufbahn habe ich in unterschiedlichen Branchen gearbeitet, Unternehmen aufgebaut und weiterentwickelt, Teams geführt und neue Wege der Wertschöpfung erkundet.",
    "Mein Ansatz verbindet strategischen Weitblick mit operativer Erfahrung. Ich will die Details verstehen, bestehende Denkmuster hinterfragen und aus Chancen konkrete Ergebnisse machen.",
    "Heute liegen meine unternehmerischen Schwerpunkte unter anderem bei KI, digitalen Geschäftsmodellen, personalisierten Produkten und technologiegetriebener Innovation."],
  "about_k": "Über mich", "about_h": "Unterschiedliche Branchen. Eine unternehmerische Haltung.",
  "about": [
    "Meine berufliche Laufbahn begann in der Gastronomie, einer Branche, die schnell zeigt, worauf es im Geschäftsleben ankommt. Kunden, Menschen, Qualität, Prozesse und Wirtschaftlichkeit sind nicht abstrakt, wenn man täglich dafür verantwortlich ist, dass ein Unternehmen funktioniert.",
    "In mehr als 25 Jahren professioneller Gastronomie habe ich gelernt, Unternehmen von der Basis aus zu verstehen. Als Inhaber von WOYTON Rheinland habe ich die Herausforderungen und Chancen von Betrieb, Weiterentwicklung und Wachstum unmittelbar erlebt.",
    "Mein Interesse ging dann über die Gastronomie hinaus. Unternehmensentwicklung, Strategie, Wissensmanagement und Organisationsentwicklung wurden zentrale Themen. Mich beschäftigte, wie Unternehmen sich verändern, wie Wissen erhalten bleibt und wie sich etablierte Organisationen auf die Zukunft vorbereiten.",
    "Im Unternehmertum kamen diese Erfahrungen zusammen. Mit Omega Works und Projekten wie VIANU beschäftige ich mich damit, wie Technologie, Kreativität und unternehmerisches Denken konkrete Lösungen schaffen."],
  "about_img_alt": "Roderich Körner-Rehn im Aufzug",
  "phil_k": "Philosophie", "phil_h": "Groß denken. Details verstehen. Dinge umsetzen.",
  "phil_intro": "Gutes Unternehmertum braucht drei Dinge.",
  "phil": [("Perspektive", "Märkte, Menschen, Chancen und das große Ganze verstehen."),
           ("Substanz", "Das Produkt, die Kunden, die Prozesse und die Details hinter dem Geschäftsmodell kennen."),
           ("Umsetzung", "Entscheidungen treffen, Annahmen prüfen, aus Rückschlägen lernen und weitergehen.")],
  "phil_out": "Die spannendsten Chancen entstehen oft dort, wo unterschiedliche Disziplinen aufeinandertreffen. Dort arbeite ich am liebsten.",
  "vent_k": "Unternehmen", "vent_h": "Unternehmen aufbauen. Neue Möglichkeiten schaffen.",
  "vent_intro": "Meine unternehmerischen Aktivitäten umfassen unterschiedliche Branchen und Geschäftsmodelle. Jedes Unternehmen ist ein Kapitel meiner Laufbahn, verbunden durch das Ziel, praktischen Mehrwert zu schaffen.",
  "ventures": [
    {"name": "VIANU", "tag": "Wenn Technologie auf menschliche Bedürfnisse trifft.", "status": "Aktuelles Unternehmen",
     "body": ["VIANU macht personalisierte Lösungen für die Fußgesundheit durch digitale Vermessung, KI-gestützte Analyse und additive Fertigung zugänglicher.",
              "Die Idee geht auf ein Problem zurück, das mir in meinen Jahren in der Gastronomie ständig begegnet ist: Menschen, die beruflich viele Stunden stehen, nehmen körperliche Beschwerden oft als Teil des Berufsalltags hin. Ich bin überzeugt, dass Technologie das ändern kann.",
              "VIANU entwickelt einen neuen Ansatz für personalisierte Einlegesohlen und verbindet digitale Prozesse mit individuellen Produkten und skalierbarer Fertigung."],
     "focus": "KI · Digitale Gesundheit · 3D-Druck · Personalisierung · Mitarbeitergesundheit",
     "link": (VIANU_URL, "VIANU besuchen")},
    {"name": "Omega Works", "tag": "Unternehmertum und Unternehmensentwicklung.", "status": "Unternehmerische Aktivitäten",
     "body": ["Omega Works bündelt meine Aktivitäten in der Unternehmensberatung und bei gastronomischen Franchise-Lizenzmodellen.",
              "Das Unternehmen baut auf meiner Erfahrung in der Gastronomie und meinem Verständnis für operative Geschäftsmodelle, Unternehmertum und kommerzielle Entwicklung auf."],
     "focus": "Unternehmensentwicklung · Beratung · Gastronomie · Franchise-Modelle", "link": None},
    {"name": "WOYTON Rheinland", "tag": "Hier hat mein unternehmerisches Denken Form angenommen.", "status": "Unternehmerische Wurzeln",
     "body": ["Meine Jahre als Inhaber von WOYTON Rheinland haben mein Verständnis von Unternehmertum geprägt.",
              "Gastronomie vereint Kundenerlebnis, Produktqualität, operative Exzellenz, Personalführung und wirtschaftliche Verantwortung. Mein Engagement ging weit über das Tagesgeschäft hinaus. Ich habe ein tiefes Verständnis für die Details entwickelt, die Qualität ausmachen, vom Kaffee und der Barista-Expertise bis zu Prozessen, Teams und Kundenerlebnis.",
              "Diese Erfahrung prägt bis heute meinen Blick auf Unternehmen und Innovation."],
     "focus": "Gastronomie · Unternehmertum · Operatives Geschäft · Qualität · Kundenerlebnis", "link": None}],
  "exp_k": "Erfahrung", "exp_h": "Von operativem Unternehmertum zu technologiegetriebener Innovation.",
  "exp_intro": "Meine berufliche Entwicklung ist geprägt von der Bereitschaft, neue Branchen zu erschließen, neue Disziplinen zu lernen und Unternehmen rund um neue Chancen aufzubauen.",
  "timeline": [
    ("Seit 1996", "Gastronomie & Operations", "Erste Erfahrung im Restaurantservice bei Meyer & Freemann in Düsseldorf-Kalkum, danach mehr als 25 Jahre professionelle Gastronomie, einschließlich unternehmerischer Verantwortung als Inhaber von WOYTON Rheinland. Kaffeexpertise, Barista- und AeroPress-Wettbewerbe, Qualitätsstandards und Teamführung."),
    ("2003–2006", "Studium", "FOM Hochschule für Oekonomie & Management, International Management und Controlling."),
    ("2020er", "Unternehmensentwicklung & Transformation", "Strategie, Organisationsentwicklung, Wissensmanagement und Transformation mit etablierten Mittelstandsunternehmen, unter anderem im Umfeld von Business Markers."),
    ("2021", "Unternehmertum & Beratung", "Omega Works: Beratung und gastronomische Franchise-Lizenzmodelle."),
    ("Heute", "Technologie & Innovation", "Aufbau von VIANU mit KI-gestützten digitalen Prozessen, personalisierten Produkten und additiver Fertigung.")],
  "dev_h": "Weiterbildung",
  "dev": ["Scrum Master", "Enterprise Design Thinking Practitioner (IBM)", "Systemische Organisationsentwicklung", "B Leaders Training Germany", "Grundlagen der Nachhaltigkeit"],
  "langs": "Sprachen: Deutsch und Englisch (Muttersprachler bzw. zweisprachig), Französisch (verhandlungssicher).",
  "ins_k": "Insights", "ins_h": "Ideen sind erst der Anfang.",
  "ins_intro": "Mich interessiert, wie sich Unternehmen entwickeln, wie Organisationen lernen und wie unternehmerisches Denken neue Möglichkeiten schafft. Meine Beiträge drehen sich um:",
  "topics": ["Unternehmertum und Unternehmensaufbau", "Innovation und neue Technologien", "Unternehmenstransformation", "Wissensmanagement", "Führung und Organisationsentwicklung", "Nachhaltige Geschäftsmodelle", "Erfahrungen aus der Gastronomie und operativer Exzellenz"],
  "ed_h": "Ausgewählte Veröffentlichungen",
  "ed": [("Sherpa Stories", "Ein Newsletter-Projekt über mehr als fünf Jahre, das im Januar 2026 mit einer letzten Ausgabe abgeschlossen wurde."),
         ("Die Brücke der Generationen", "Gedanken zu Wissensmanagement, Generationenwechsel und Transformation (März 2024)."),
         ("Was der Mittelstand von Gastronomen lernen kann", "Was etablierte Unternehmen von der Gastronomie lernen können (Januar 2024).")],
  "ed_cta": "Meine Artikel auf LinkedIn lesen",
  "con_k": "Kontakt", "con_h": "Lass uns gemeinsam etwas bewegen.",
  "con": ["Ich freue mich über den Austausch mit Unternehmern, Führungskräften, Investoren, Innovatoren und Menschen, die Chancen erkennen, wo andere zunächst Hindernisse sehen.",
          "Ob neue Geschäftsidee, strategische Partnerschaft oder ein Gedankenaustausch: Ich freue mich auf deine Nachricht."],
  "con_cta": "Per LinkedIn Kontakt aufnehmen",
  "hero_alt": "Roderich Körner-Rehn bei Lightroast", "hero_alt3": "Porträt von Roderich Körner-Rehn",
  "imprint": "Impressum", "privacy": "Datenschutz", "imprint_slug": "impressum.html", "privacy_slug": "datenschutz.html",
  "rights": "Alle Rechte vorbehalten.", "skip": "Zum Inhalt springen", "menu": "Menü",
 }}

e = html.escape

def head(c, path_self, path_other, title=None, desc=None, noindex=False, jsonld=False):
    l, o = c["lang"], c["other"]
    t = title or c["title"]; d = desc or c["desc"]
    s = f"""<!DOCTYPE html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t)}</title>
<meta name="description" content="{e(d)}">
<meta name="theme-color" content="#151B23">
{'<meta name="robots" content="noindex">' if noindex else ''}
<link rel="canonical" href="{DOMAIN}{path_self}">
<link rel="alternate" hreflang="{l}" href="{DOMAIN}{path_self}">
<link rel="alternate" hreflang="{o}" href="{DOMAIN}{path_other}">
<link rel="alternate" hreflang="x-default" href="{DOMAIN}/en/">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(t)}">
<meta property="og:description" content="{e(d)}">
<meta property="og:url" content="{DOMAIN}{path_self}">
<meta property="og:image" content="{DOMAIN}/assets/images/hero.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/css/style.css">
"""
    if jsonld:
        ld = {"@context": "https://schema.org", "@type": "Person", "name": "Roderich Körner-Rehn",
              "url": DOMAIN + "/", "jobTitle": "Entrepreneur & Innovation Strategist",
              "sameAs": [LINKEDIN, VIANU_URL],
              "address": {"@type": "PostalAddress", "addressLocality": "Düsseldorf", "addressCountry": "DE"},
              "alumniOf": "FOM University of Applied Sciences for Economics and Management",
              "knowsLanguage": ["de", "en", "fr"]}
        s += '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>\n"
    return s + "</head>\n"

def header(c, base, other_href):
    nav = "".join(f'<a href="{base}#{k}">{e(n)}</a>' for k, n in c["nav"])
    return f"""<body>
<a class="skip" href="#main">{e(c['skip'])}</a>
<header class="site-header">
  <a class="brand" href="{base}">Roderich Körner-Rehn</a>
  <button class="menu-btn" aria-expanded="false" aria-controls="nav">{e(c['menu'])}</button>
  <nav id="nav" aria-label="Main">{nav}
    <a class="lang" href="{other_href}" hreflang="{c['other']}" lang="{c['other']}">{c['other_label']}</a>
  </nav>
</header>
"""

def footer(c):
    l = c["lang"]
    return f"""<footer class="site-footer">
  <p>© 2026 Roderich Körner-Rehn. {e(c['rights'])}</p>
  <p><a href="/{l}/{c['imprint_slug']}">{e(c['imprint'])}</a> · <a href="/{l}/{c['privacy_slug']}">{e(c['privacy'])}</a> · <a href="{LINKEDIN}" rel="noopener">LinkedIn</a></p>
</footer>
<script src="/assets/js/main.js" defer></script>
</body>
</html>
"""

def home(c):
    l = c["lang"]; o = c["other"]
    p = f"/{l}/"; po = f"/{o}/"
    s = head(c, p, po, jsonld=True) + header(c, "", po)
    s += f"""<main id="main">
<section class="hero">
  <div class="hero-text">
    <p class="eyebrow">Roderich Körner-Rehn</p>
    <p class="role">{e(c['role'])}</p>
    <h1>{e(c['h1'])}</h1>
    <p class="lead">{e(c['lead'])}</p>
    <p>{e(c['lead2'])}</p>
    <p class="actions"><a class="btn" href="#about">{e(c['cta1'])}</a> <a class="btn ghost" href="#ventures">{e(c['cta2'])}</a></p>
    <ul class="tags">{''.join(f'<li>{e(t)}</li>' for t in c['tags'])}</ul>
  </div>
  <figure class="hero-img"><img src="/assets/images/hero.jpg" alt="{e(c['hero_alt'])}" width="1200" height="1500" fetchpriority="high"></figure>
</section>

<section class="intro wrap"><h2>{e(c['intro_h'])}</h2>
  <div class="cols">{''.join(f'<p>{e(x)}</p>' for x in c['intro'])}</div></section>

<section id="about" class="wrap about">
  <figure class="about-img"><img src="/assets/images/about.jpg" alt="{e(c['about_img_alt'])}" width="900" height="1200" loading="lazy"></figure>
  <div>
    <p class="kicker">{e(c['about_k'])}</p>
    <h2>{e(c['about_h'])}</h2>
    {''.join(f'<p>{e(x)}</p>' for x in c['about'])}
  </div>
</section>

<section class="philosophy"><div class="wrap">
  <p class="kicker">{e(c['phil_k'])}</p>
  <h2>{e(c['phil_h'])}</h2>
  <p>{e(c['phil_intro'])}</p>
  <div class="pillars">{''.join(f'<div class="pillar"><span>0{i+1}</span><h3>{e(a)}</h3><p>{e(b)}</p></div>' for i,(a,b) in enumerate(c['phil']))}</div>
  <p class="outro">{e(c['phil_out'])}</p>
</div></section>

<section id="ventures" class="wrap">
  <p class="kicker">{e(c['vent_k'])}</p>
  <h2>{e(c['vent_h'])}</h2>
  <p class="sub">{e(c['vent_intro'])}</p>
  <div class="ventures">
"""
    for v in c["ventures"]:
        link = f'<a class="btn small" href="{v["link"][0]}" rel="noopener" target="_blank">{e(v["link"][1])}</a>' if v["link"] else ""
        s += f"""    <article class="venture">
      <p class="status">{e(v['status'])}</p>
      <h3>{e(v['name'])}</h3>
      <p class="vtag">{e(v['tag'])}</p>
      {''.join(f'<p>{e(x)}</p>' for x in v['body'])}
      <p class="focus">{e(v['focus'])}</p>
      {link}
    </article>
"""
    s += f"""  </div>
</section>

<section id="experience" class="wrap">
  <p class="kicker">{e(c['exp_k'])}</p>
  <h2>{e(c['exp_h'])}</h2>
  <p class="sub">{e(c['exp_intro'])}</p>
  <ol class="timeline">{''.join(f'<li><span class="when">{e(w)}</span><div><h3>{e(t)}</h3><p>{e(b)}</p></div></li>' for w,t,b in c['timeline'])}</ol>
  <div class="cols two">
    <div><h3>{e(c['dev_h'])}</h3><ul class="plain">{''.join(f'<li>{e(x)}</li>' for x in c['dev'])}</ul></div>
    <div><p class="langs">{e(c['langs'])}</p></div>
  </div>
</section>

<section id="insights" class="insights"><div class="wrap">
  <p class="kicker">{e(c['ins_k'])}</p>
  <h2>{e(c['ins_h'])}</h2>
  <p class="sub">{e(c['ins_intro'])}</p>
  <ul class="topics">{''.join(f'<li>{e(x)}</li>' for x in c['topics'])}</ul>
  <h3>{e(c['ed_h'])}</h3>
  <div class="editorial">{''.join(f'<article><h4>{e(a)}</h4><p>{e(b)}</p></article>' for a,b in c['ed'])}</div>
  <p><a class="btn" href="{LINKEDIN}/recent-activity/articles/" rel="noopener" target="_blank">{e(c['ed_cta'])}</a></p>
</div></section>

<section id="contact" class="wrap contact">
  <figure class="contact-img"><img src="/assets/images/portrait-03.jpg" alt="{e(c['hero_alt3'])}" width="800" height="1000" loading="lazy"></figure>
  <div>
  <p class="kicker">{e(c['con_k'])}</p>
  <h2>{e(c['con_h'])}</h2>
  {''.join(f'<p>{e(x)}</p>' for x in c['con'])}
  <p><a class="btn" href="{LINKEDIN}" rel="noopener" target="_blank">{e(c['con_cta'])}</a></p>
  </div>
</section>
</main>
""" + footer(c)
    return s

LEGAL = {
 "en": ("Legal notice", "Information pursuant to § 5 DDG",
        ["Roderich Körner-Rehn", "[Address to be completed before publication]", "[Contact email to be completed before publication]"]),
 "de": ("Impressum", "Angaben gemäß § 5 DDG",
        ["Roderich Körner-Rehn", "[Anschrift vor Veröffentlichung ergänzen]", "[Kontakt-E-Mail vor Veröffentlichung ergänzen]"]),
}
PRIV = {
 "en": ("Privacy", ["This website is hosted on GitHub Pages (GitHub, Inc., USA). When you visit, GitHub may process technical data such as your IP address in server logs.",
        "This site sets no cookies, uses no analytics or tracking, and loads no external fonts or scripts. Links to LinkedIn and VIANU lead to third-party sites with their own privacy policies.",
        "[Controller details and data subject rights to be completed and reviewed before publication.]"]),
 "de": ("Datenschutz", ["Diese Website wird über GitHub Pages (GitHub, Inc., USA) bereitgestellt. Beim Besuch kann GitHub technische Daten wie Ihre IP-Adresse in Server-Logfiles verarbeiten.",
        "Diese Seite setzt keine Cookies, nutzt keine Analyse- oder Tracking-Dienste und lädt keine externen Schriftarten oder Skripte. Links zu LinkedIn und VIANU führen zu Drittseiten mit eigenen Datenschutzhinweisen.",
        "[Angaben zum Verantwortlichen und Betroffenenrechte vor Veröffentlichung ergänzen und prüfen.]"]),
}

def legal_page(c, kind):
    l = c["lang"]; o = c["other"]
    slug = c["imprint_slug"] if kind == "imprint" else c["privacy_slug"]
    oslug = C[o]["imprint_slug"] if kind == "imprint" else C[o]["privacy_slug"]
    if kind == "imprint":
        t, sub, lines = LEGAL[l]; body = f"<h2>{e(sub)}</h2>" + "".join(f"<p>{e(x)}</p>" for x in lines)
    else:
        t, ps = PRIV[l]; body = "".join(f"<p>{e(x)}</p>" for x in ps)
    s = head(c, f"/{l}/{slug}", f"/{o}/{oslug}", title=f"{t} | Roderich Körner-Rehn", desc=t, noindex=True)
    s += header(c, f"/{l}/", f"/{o}/{oslug}")
    s += f'<main id="main" class="wrap legal"><h1>{e(t)}</h1>{body}</main>\n' + footer(c)
    return s

def w(rel, text):
    p = OUT / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text, encoding="utf-8")

for l, c in C.items():
    w(f"{l}/index.html", home(c))
    w(f"{l}/{c['imprint_slug']}", legal_page(c, "imprint"))
    w(f"{l}/{c['privacy_slug']}", legal_page(c, "privacy"))

# root: language redirect (browser language, default EN), no external requests
w("index.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Roderich Körner-Rehn</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="canonical" href="{DOMAIN}/en/">
<link rel="alternate" hreflang="en" href="{DOMAIN}/en/"><link rel="alternate" hreflang="de" href="{DOMAIN}/de/">
<link rel="alternate" hreflang="x-default" href="{DOMAIN}/en/">
<meta http-equiv="refresh" content="3; url=/en/">
<script>var l=(navigator.language||'en').slice(0,2).toLowerCase();location.replace(l==='de'?'/de/':'/en/');</script>
<style>body{{font:18px system-ui,sans-serif;background:#151B23;color:#F5F5F2;display:grid;place-items:center;min-height:100vh;margin:0}}a{{color:#7895B2}}</style>
</head><body><p><a href="/en/">English</a> · <a href="/de/">Deutsch</a></p></body></html>
""")

w("404.html", """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>404 | Roderich Körner-Rehn</title>
<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<style>body{font:18px system-ui,sans-serif;background:#151B23;color:#F5F5F2;display:grid;place-items:center;min-height:100vh;margin:0;text-align:center}a{color:#7895B2}</style>
</head><body><p>404<br><a href="/en/">English</a> · <a href="/de/">Deutsch</a></p></body></html>
""")

urls = ["/en/", "/de/"]
w("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' +
  "".join(f'  <url><loc>{DOMAIN}{u}</loc><xhtml:link rel="alternate" hreflang="en" href="{DOMAIN}/en/"/><xhtml:link rel="alternate" hreflang="de" href="{DOMAIN}/de/"/></url>\n' for u in urls) + "</urlset>\n")
w("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
w("CNAME", "roderichkoerner.de\n")
w(".nojekyll", "")
print("built")
