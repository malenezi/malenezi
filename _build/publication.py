#!/usr/bin/env python3
"""Publication layer: Markdown content -> article, collection and index pages.

Content lives in _content/<lang>/<slug>.md (see _docs/CONTENT-GUIDE.md). Collections are
defined in data/collections.json and research records come from data/publications.json.
Nothing here is specific to one essay or one collection: adding a Markdown file or a
collection entry is enough to grow the site.

Run:  python3 _build/publication.py              -> writes a preview under _preview/
      python3 _build/publication.py --publish    -> writes into the site root (launch only)
      python3 _build/publication.py --samples    -> also renders _content/_samples (template checks)
"""
import html, json, os, re, sys
from datetime import date, datetime

import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://malenezi.github.io/malenezi/"   # the GitHub Pages address stays (owner, 21 Dec 2026); keep in step with build.py
GOATCOUNTER = "malenezi"                        # same counter as build.py; empty string turns analytics off
AUTHOR = {"en": "Mamdouh Alenezi", "ar": "ممدوح العنزي"}
PERSON = {}                                      # the Person record from build.py, filled in build()
PERSON_ID = SITE + "#person"                     # one identity for the author on every page
WEBSITE_ID = SITE + "#website"
CARD = SITE + "images/social-card.png"
TITLE_MAX, DESC_MAX = 65, 160                    # what search results show before cutting


def person_node():
    """The author, the same on every page, so that search and answer engines read one person."""
    n = {"@type": "Person", "@id": PERSON_ID, "name": AUTHOR["en"], "alternateName": AUTHOR["ar"], "url": SITE}
    for k in ("honorificPrefix", "jobTitle", "image", "sameAs"):
        if PERSON.get(k):
            n[k] = PERSON[k]
    n.setdefault("sameAs", ["https://orcid.org/0000-0001-6852-1206"])
    return n


def website_node(lang):
    return {"@type": "WebSite", "@id": WEBSITE_ID, "name": AUTHOR["en"], "alternateName": AUTHOR["ar"], "url": SITE}


def enrich(ld, lang, canonical, title, description):
    """Complete each page's structured data: one author identity, publisher, image, page and site."""
    out = []
    for x in (ld or []):
        x = dict(x)
        kind = x.get("@type")
        if kind in ("Article", "ScholarlyArticle", "Chapter"):
            x.setdefault("mainEntityOfPage", canonical)
            if description:
                x.setdefault("description", description)
            x.setdefault("dateModified", x.get("datePublished"))
            x.setdefault("image", CARD)
            if kind == "Article":
                x["author"] = person_node()
                x["publisher"] = {"@id": PERSON_ID}
                x["isPartOf"] = {"@id": WEBSITE_ID}
            elif isinstance(x.get("author"), list):
                x["author"] = [person_node() if a.get("name", "").replace("-", " ").lower() in ("mamdouh alenezi", "m. alenezi")
                               else a for a in x["author"]]
        out.append(x)
    if not out:
        out = [{"@context": "https://schema.org", "@type": "CollectionPage" if canonical.endswith("/") else "WebPage",
                "name": title, "description": description or "", "url": canonical, "inLanguage": lang,
                "isPartOf": website_node(lang), "author": person_node()}]
    return out


def breadcrumb(lang, page, canonical, title):
    """The page's place in the site as structured data: home, its section where there is one, the page."""
    t = L[lang]
    if page == t["home"] + "index.html":
        return None
    sections = dict(t["nav"] + [t["nav_cases"], t["nav_search"]])
    rest = page[len(t["home"]):]
    sec = t["home"] + ("ideas/" if rest.startswith("collections/") else rest.split("/")[0] + "/")
    trail = [(t["home_label"], SITE + t["home"])]
    if sec in sections and page != sec + "index.html":
        trail.append((sections[sec], SITE + sec))
    name = title
    for author in AUTHOR.values():
        if name.endswith(" — " + author):
            name = name[:-len(" — " + author)]
    trail.append((name, canonical))
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": u} for i, (n, u) in enumerate(trail, 1)]}


def clip(text, limit):
    """Cut at a word so that a search result does not end mid-word."""
    text = (text or "").strip()
    if len(text) <= limit:
        return text
    cut = text[:limit - 1].rsplit(" ", 1)[0].rstrip(" ,;:،؛.-—")
    return cut + "…"
CONTENT = os.path.join(ROOT, "_content")
# Sections that exist in code but are not public yet. Set in data/site.json under "live".
LIVE = {"cases": False, "subscribe": False, "pillars": False}
import agenda   # the 2027 pillar layer, the evidence card and the working registries (additive; see _build/agenda.py)
# The Cases pages list the cases in this order (Case 1 to Case 5); a case not named here follows them.
CASE_ORDER = ["case-university-enterprise-digital-architecture", "case-institutional-quality-strategy-measurement",
              "case-enterprise-technology-governance-ai-readiness", "case-national-ai-academy-capability-development",
              "case-leadership-philosophy-institutional-capability"]
CASES = {}   # language -> published case pieces; the Cases page and its navigation entry exist only where there are cases

L = {
    "en": dict(
        dir="ltr", locale="en_US", home="", brand="Mamdouh Alenezi", skip="Skip to content", menu="Menu", nav_label="Primary", h_case="Read the case",
        nav=[("ideas/", "Ideas"), ("research/", "Research"), ("ai-strategy/", "AI Strategy"),
             ("about.html", "About")], nav_cases=("cases/", "Cases"), nav_search=("search/", "Search"),
        q_title="Search", q_lede="Search the essays, the research record and the reference pages on this site.",
        q_label="Search this site", q_hint="Type two or more characters. Results update as you type.",
        q_loading="Loading the index…", q_failed="The search index could not be loaded. Reload the page to try again.",
        q_none="No results for", q_one="1 result", q_many="{n} results", q_capped="Showing the first {n} of {total} results",
        q_noscript="Search needs JavaScript. You can browse the Ideas and Research pages instead.",
        q_kinds={"page": "Page", "collection": "Collection", "journal": "Journal article",
                 "conference": "Conference paper", "chapter": "Book chapter", "preprint": "Working paper"},
        q_external="on", q_other="",
        switch="العربية", switch_lang="ar", switch_label="العربية: النسخة العربية",
        types={"essay": "Essay", "cornerstone": "Cornerstone", "perspective": "Perspective",
               "executive-seat": "Executive seat", "brief": "Research brief", "case": "Case",
               "foresight": "Foresight", "data-insight": "Data insight"},
        evidence={"peer-reviewed": "Peer-reviewed", "working-paper": "Working paper",
                  "practitioner-analysis": "Practitioner analysis", "opinion": "Opinion",
                  "case": "Case from experience"},
        first="First published", venue_on="on", updated="Updated", research="Research behind this",
        next="Next in this collection", collection="Collection", all_ideas="All ideas",
        other_have="Also available in Arabic", other_none="This piece is available in English only.",
        other_alt="Related reading in Arabic", cite="Cite this piece", merged="Developed from",
        subscribe="Subscribe for a monthly selection of new essays and research.", subscribe_link="Subscribe",
        ideas="Ideas", ideas_lede="Essays, perspectives and research briefs, organized around a few ideas.",
        collections="Collections", cornerstone="Start with", path="Reading path", in_other="In Arabic",
        pubs="Research", empty="Pieces in this collection are being prepared.", essays="Essays",
        cornerstones="Cornerstones", perspectives="Perspectives", foresight="Foresight and data insights", contact="Contact", feed="Feed",
        peer="Peer-reviewed", working="Working paper", home_label="Home",
        h_collections="Collections", h_featured="Featured collection", h_start="Start with", h_selected="Selected writing",
        h_research="Research", h_research_lede="A research record in software engineering, now centered on AI-native and agentic software engineering.",
        h_pubs="peer-reviewed publications", h_hindex="h-index, Google Scholar", h_working="working papers and preprints, not peer-reviewed",
        h_all_pubs="All publications", h_themes="Research themes", h_impact="Experience and impact", h_about="Executive profile and experience",
        h_reference="Executive reference", h_reference_name="AI Strategy", h_open="Open the reference",
        h_engage="Work with me", h_routes=[("advisory", "Executive and advisory"), ("speaking", "Speaking and media"),
                                           ("research", "Research and academic collaboration"), ("partnerships", "Institutional partnerships"),
                                           ("general", "General contact")],
        h_soon="The first pieces are being prepared.",
        on_venue="on", direct="Direct evidence", background="Background", archive="Earlier writing on Medium and LinkedIn",
        r_title="Research", r_lede="A record of peer-reviewed research in software engineering, organized by theme. Working papers are listed separately and are not peer-reviewed.",
        r_program="Current program", r_selected="Recent peer-reviewed publications", r_wp="Working papers (not peer-reviewed)",
        r_all="Full searchable list of publications", r_count="peer-reviewed", r_wcount="working papers", r_related="Related collections",
        c_title="Cases", c_lede="Transformation cases from professional experience, written as leadership perspectives. Each separates my own contribution from the work of teams and institutions, and leaves out confidential detail.",
        c_soon="The first cases are being prepared.",
        s_title="Subscribe", s_lede="A monthly selection of new essays, research and updates to the AI Strategy reference.",
        s_soon="Email subscription is being set up. Until it opens, the feed carries every new piece.", s_feed="Subscribe to the feed",
        ref_contents="Contents", kinds={"evidence": "Evidence", "concept": "Concept", "recommendation": "Recommendation", "tool": "Tool"}),
    "ar": dict(
        dir="rtl", locale="ar_SA", home="ar/", brand="ممدوح العنزي", skip="انتقل إلى المحتوى", menu="القائمة", nav_label="التنقل الرئيسي", h_case="اقرأ الحالة",
        nav=[("ar/ideas/", "أفكار"), ("ar/research/", "أبحاث"), ("ar/ai-strategy/", "استراتيجية الذكاء الاصطناعي"),
             ("ar/about/", "عن الكاتب")], nav_cases=("ar/cases/", "حالات"), nav_search=("ar/search/", "بحث"),
        q_title="بحث", q_lede="ابحث في المقالات والسجل البحثي والصفحات المرجعية في هذا الموقع.",
        q_label="ابحث في الموقع", q_hint="اكتب حرفين أو أكثر. تظهر النتائج أثناء الكتابة.",
        q_loading="جارٍ تحميل الفهرس…", q_failed="تعذّر تحميل فهرس البحث. أعد تحميل الصفحة للمحاولة مجدداً.",
        q_none="لا نتائج عن", q_one="نتيجة واحدة", q_many="عدد النتائج: {n}", q_capped="تُعرض أول {n} من {total} نتيجة",
        q_noscript="يحتاج البحث إلى JavaScript. يمكنك تصفّح صفحتَي الأفكار والأبحاث.",
        q_kinds={"page": "صفحة", "collection": "مجموعة فكرية", "journal": "مقال في مجلة محكّمة",
                 "conference": "ورقة مؤتمر", "chapter": "فصل في كتاب", "preprint": "ورقة عمل"},
        q_external="في", q_other="بالإنجليزية",
        switch="English", switch_lang="en", switch_label="English edition",
        types={"essay": "مقال", "cornerstone": "مقال مرجعي", "perspective": "رؤى وتأملات",
               "executive-seat": "من مقعد القيادة", "brief": "موجز بحثي", "case": "حالة",
               "foresight": "استشراف", "data-insight": "قراءة في البيانات"},
        evidence={"peer-reviewed": "بحث محكّم", "working-paper": "ورقة عمل",
                  "practitioner-analysis": "تحليل ممارس", "opinion": "رأي", "case": "حالة من التجربة"},
        first="نُشر أول مرة", venue_on="في", updated="حُدّث", research="الأبحاث التي يستند إليها المقال",
        next="التالي في هذه المجموعة", collection="المجموعة", all_ideas="جميع الأفكار",
        other_have="متاح أيضاً بالإنجليزية", other_none="هذا المقال متاح بالعربية فقط.",
        other_alt="قراءات ذات صلة بالإنجليزية", cite="للاستشهاد بهذا المقال", merged="طُوّر هذا المقال عن",
        subscribe="اشترك لتصلك مختارات شهرية من المقالات والأبحاث الجديدة.", subscribe_link="اشترك",
        ideas="أفكار", ideas_lede="مقالات ورؤى وموجزات بحثية، تنتظمها أفكارٌ معدودة.",
        ideas_meta="مقالات ورؤى وموجزات بحثية لممدوح العنزي في حوكمة الذكاء الاصطناعي والقيادة التقنية وبناء القدرات المؤسسية، مرتّبة في مجموعات فكرية.",   # search description only; the page shows ideas_lede
        collections="المجموعات الفكرية", cornerstone="ابدأ من هنا", path="مسار القراءة", in_other="بالإنجليزية",
        pubs="الأبحاث", empty="موادّ هذه المجموعة قيد الإعداد.", essays="مقالات",
        cornerstones="مقالات مرجعية", perspectives="رؤى وتأملات", foresight="استشراف وقراءات في البيانات", contact="تواصل", feed="الخلاصة",
        peer="بحث محكّم", working="ورقة عمل", home_label="الرئيسية",
        h_collections="المجموعات الفكرية", h_featured="المجموعة المختارة", h_start="ابدأ بمقال", h_selected="مختارات",
        h_research="الأبحاث", h_research_lede="سجلّ بحثي في هندسة البرمجيات، يتركّز اليوم على هندسة البرمجيات في عصر الذكاء الاصطناعي والوكلاء.",
        h_pubs="بحثاً علمياً محكّماً", h_hindex="مؤشر هيرش في Google Scholar", h_working="ورقة عمل ومسوّدة بحثية غير محكّمة",
        h_all_pubs="جميع المنشورات", h_themes="المحاور البحثية", h_impact="الخبرة والأثر", h_about="السيرة التنفيذية والخبرات",
        h_reference="مرجع تنفيذي", h_reference_name="استراتيجية الذكاء الاصطناعي", h_open="افتح المرجع",
        h_engage="للتواصل والعمل المشترك", h_routes=[("advisory", "المناصب التنفيذية والاستشارات"), ("speaking", "المحاضرات والإعلام"),
                                                  ("research", "التعاون البحثي والأكاديمي"), ("partnerships", "الشراكات المؤسسية"),
                                                  ("general", "تواصل عام")],
        h_soon="الموادّ الأولى قيد الإعداد.",
        on_venue="في", direct="أدلّة مباشرة", background="خلفية ذات صلة", archive="كتابات سابقة في Medium وLinkedIn",
        r_title="الأبحاث", r_lede="سجلّ من الأبحاث المحكّمة في هندسة البرمجيات، مرتّبٌ بحسب المحاور. أوراق العمل مُدرجة على حدة، وهي غير محكّمة.",
        r_program="البرنامج الحالي", r_selected="أحدث الأبحاث المحكّمة", r_wp="أوراق العمل (غير محكّمة)",
        r_all="القائمة الكاملة للمنشورات مع البحث", r_count="بحثاً محكّماً", r_wcount="ورقة عمل", r_related="مجموعات ذات صلة",
        c_title="حالات", c_lede="حالات تحوّل من التجربة المهنية، مكتوبة من منظور القيادة. تميّز كل حالة بين إسهامي الشخصي وعمل الفرق والمؤسسات، وتخلو من التفاصيل السرّية.",
        c_soon="الحالات الأولى قيد الإعداد.",
        s_title="اشترك", s_lede="مختارات شهرية من المقالات والأبحاث الجديدة، وما يستجدّ في مرجع استراتيجية الذكاء الاصطناعي.",
        s_soon="الاشتراك بالبريد الإلكتروني قيد الإعداد. وإلى أن يُفتح، تجد كل جديد في الخلاصة.", s_feed="اشترك في الخلاصة",
        ref_contents="المحتويات", kinds={"evidence": "دليل", "concept": "مفهوم", "recommendation": "توصية", "tool": "أداة"}),
}
AR_MONTHS = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]
esc = html.escape


# --------------------------------------------------------------------------- content
def parse_value(v):
    v = re.sub(r"\s+#.*$", "", v).strip()
    if v == "":
        return None
    if v.startswith("[") and v.endswith("]"):
        return [x.strip().strip("\"'") for x in v[1:-1].split(",") if x.strip()]
    return v.strip("\"'")


def parse(path):
    """One Markdown file with a '---' header of 'key: value' lines."""
    text = open(path, encoding="utf-8").read()
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", text, re.S)
    if not m:
        raise ValueError("%s: missing '---' header" % path)
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.lstrip().startswith("#"):
            k, v = line.split(":", 1)
            meta[k.strip()] = parse_value(v)
    for k in ("title", "slug", "language", "type", "first_published"):
        if not meta.get(k):
            raise ValueError("%s: header needs '%s'" % (path, k))
    for k in ("research", "merged_from", "pillars"):
        meta[k] = meta.get(k) or []
    md = markdown.Markdown(extensions=["extra", "sane_lists", "smarty", "toc"], output_format="html5")
    meta["html"] = md.convert(agenda.evidence_cards(m.group(2), meta["language"]))
    meta["words"] = len(re.sub(r"<[^>]+>", " ", meta["html"]).split())
    meta["path"] = ("ar/" if meta["language"] == "ar" else "") + "ideas/%s/" % meta["slug"]
    return meta


def load_pieces(samples=False, drafts=False):
    pieces = {}
    folders = [(lang, os.path.join(CONTENT, lang)) for lang in ("en", "ar")]
    if drafts:      # manuscripts awaiting approval; a preview build can show them, a published build never reads them
        folders += [(lang, os.path.join(CONTENT, "_drafts", lang)) for lang in ("en", "ar")]
    if samples:
        folders += [(lang, os.path.join(CONTENT, "_samples", lang)) for lang in ("en", "ar")]
    for lang, folder in folders:
        if not os.path.isdir(folder):
            continue
        for name in sorted(os.listdir(folder)):
            if name.endswith(".md"):
                p = parse(os.path.join(folder, name))
                if p["language"] != lang:
                    raise ValueError("%s: language header does not match its folder" % name)
                pieces[(lang, p["slug"])] = p
    return pieces


TYPE_KEYS = {"Cornerstone": "cornerstone", "Essay": "essay", "Perspective": "perspective"}


def load_external(pieces):
    """Manifest items that are approved for migration but not migrated yet.

    They appear in collections and indexes as links to their original venue, so the
    structure is complete before the texts move. A Markdown file with the same language
    and slug replaces the external entry."""
    out = {}
    items = load_json("manifest.json")["items"]
    # Several originals can feed one future site piece (same slug). Each stays visible on its own
    # until the merged text exists; the cornerstone original takes the slug so collections can lead with it.
    for it in sorted(items, key=lambda it: it["type"] != "Cornerstone"):
        key = (it["language"], it.get("slug"))
        if not it.get("new_url") or not it.get("original_url") or key in pieces:
            continue
        if key in out:
            key = (it["language"], "%s#%s" % (it["slug"], it["id"]))
        try:
            iso = datetime.strptime(it["first_published"], "%B %d, %Y").date().isoformat()
        except (TypeError, ValueError):
            continue
        out[key] = dict(title=it["title"], slug=it["slug"], language=it["language"],
                        type=TYPE_KEYS.get(it["type"], "essay"), first_published=iso, collection=it.get("collection"),
                        summary="", research=[], external=it["original_url"], venue=it["original_host"],
                        wave=it["migration_status"], path=None)
    return out


def load_json(name):
    with open(os.path.join(ROOT, "data", name), encoding="utf-8") as f:
        return json.load(f)


def fmt_date(iso, lang):
    d = datetime.strptime(str(iso), "%Y-%m-%d").date()
    if lang == "ar":
        return "%d %s %d" % (d.day, AR_MONTHS[d.month - 1], d.year)
    return "%s %d, %d" % (d.strftime("%B"), d.day, d.year)


# --------------------------------------------------------------------------- shell
class Site:
    """Knows where pages are written and how to link between them."""

    def __init__(self, out):
        self.out = os.path.join(ROOT, out) if out else ROOT
        self.written = []

    def rel(self, page, target_root):
        here = os.path.dirname(os.path.join(self.out, page))
        r = os.path.relpath(target_root, here).replace(os.sep, "/")
        return "" if r == "." else r + "/"

    def write(self, page, text):
        full = os.path.join(self.out, page)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        self.written.append(page)


def shell(site, lang, page, title, description, body, register="read", alternates=None, ld=None, og_type="website"):
    t = L[lang]
    pub = site.rel(page, site.out)        # to the root the publication pages are written under
    root = site.rel(page, ROOT)           # to the repository root: assets and the existing pages
    canonical = SITE + (page[:-len("index.html")] if page.endswith("index.html") else page)
    alt = "".join('\n<link rel="alternate" hreflang="%s" href="%s">' % (k, SITE + v) for k, v in (alternates or []))
    nav = "".join('<li><a href="%s%s"%s>%s</a></li>' % (
        pub, h, ' aria-current="page"' if page.startswith(h) and h not in ("", "ar/") else "", esc(label)) for h, label in (t["nav"][:-1] + ([t["nav_cases"]] if CASES.get(lang) else []) + t["nav"][-1:] + [t["nav_search"]]))
    other = L[t["switch_lang"]]
    switch_href = pub + dict(alternates or []).get(t["switch_lang"], other["home"])
    head_title = title
    for name in AUTHOR.values():                  # a long title drops the author's name, which the page still carries
        if len(head_title) > TITLE_MAX and head_title.endswith(" — " + name):
            head_title = head_title[:-len(" — " + name)]
    ld_tags = "\n".join('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False)
                        for x in enrich(ld, lang, canonical, title, description) + [c for c in [breadcrumb(lang, page, canonical, title)] if c])
    return """<!DOCTYPE html>
<html lang="{lang}" dir="{dir}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{head_title}</title>
<meta name="description" content="{meta_desc}">
<meta name="author" content="Mamdouh Alenezi">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#101820">
<link rel="canonical" href="{canonical}">{alt}
<link rel="alternate" type="application/atom+xml" href="{site}{home}feed.xml" title="{brand}">
<link rel="icon" href="{root}images/favicon.ico" sizes="any">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{brand}">
<meta property="og:locale" content="{locale}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{site}images/social-card.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{root}assets/site.css">
<link rel="stylesheet" href="{root}assets/publication.css">
{ld}
</head>
<body class="publication publication--{register}">
<a class="skip" href="#main">{skip}</a>
<header class="site-head">
  <div class="site-head__in">
    <a class="brand" href="{pub}{home}">{brand}</a>
    <a class="lang-quick" href="{switch_href}" hreflang="{sl}" lang="{sl}" aria-label="{switch_label}">{switch}</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="primary-nav" aria-label="{menu}">
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
    </button>
    <nav class="nav-wrap" aria-label="{nav_label}">
    <ul class="nav" id="primary-nav">
      {nav}
      <li class="nav-util"><a class="nav-lang" href="{switch_href}" hreflang="{sl}" lang="{sl}" aria-label="{switch_label}">{switch}</a></li>
    </ul>
    </nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="pub-foot">
  <div class="pub-foot__in">
{subscribe_line}    <p class="pub-foot__meta"><a href="{pub}{home}feed.xml">{feed}</a> · <a href="{root}contact.html">{contact}</a> · &copy; {year} {brand}</p>
  </div>
</footer>
{analytics}<script src="{root}assets/site.js" defer></script>
</body>
</html>
""".format(lang=lang, dir=t["dir"], title=esc(title), head_title=esc(head_title), meta_desc=esc(clip(description, DESC_MAX)), desc=esc(description or ""), canonical=canonical, alt=alt,
           analytics=('<script data-goatcounter="https://%s.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>\n' % GOATCOUNTER) if GOATCOUNTER else "",
           site=SITE, home=t["home"], brand=esc(t["brand"]), root=root, pub=pub, og_type=og_type,
           locale=t["locale"], ld=ld_tags, register=register, skip=t["skip"], menu=t["menu"], nav_label=t["nav_label"],
           nav=nav, switch_href=switch_href, sl=t["switch_lang"], switch_label=t["switch_label"],
           switch=t["switch"], body=body,
           subscribe_line=('    <p>%s <a href="%s%ssubscribe/">%s</a></p>\n' % (t["subscribe"], pub, t["home"], t["subscribe_link"])) if LIVE["subscribe"] else "",
           feed=t["feed"], contact=t["contact"], year=date.today().year)


# --------------------------------------------------------------------------- pieces of pages
def pub_record(pubs, ref):
    # A paper is named by its site ref (P-01), its DOI, or its arXiv number.
    for p in pubs:
        doi = (p.get("doi") or "").replace("https://doi.org/", "")
        if ref and (p.get("ref") == ref or doi == ref.replace("https://doi.org/", "")
                    or (p.get("url") or "").endswith("/abs/" + ref)):
            return p
    raise ValueError("research ref %r is not in data/publications.json" % ref)


def pub_item(p, t, root=""):
    status = t["working"] if p["kind"] == "preprint" else t["peer"]
    link = p.get("doi") or p.get("url") or ""
    if link and not link.startswith("http"):
        link = "https://doi.org/" + link
    title = '<a href="%s">%s</a>' % (esc(link), esc(p["title"])) if link else esc(p["title"])
    pdf = p.get("pdf") or ""
    if pdf and not pdf.startswith("http"):
        pdf = root + pdf          # open-access copies are stored in the repository under pdfs/
    pdf = ' · <a href="%s">PDF</a>' % esc(pdf) if pdf else ""
    return ('<li><span class="label" dir="auto">%s</span><span class="pub-ref" dir="ltr" lang="en">%s. %s. '
            '<i>%s</i>, %s%s</span></li>' % (status, esc(p["authors"]), title, esc(p["venue"]), p["year"], pdf))


def labels(piece, coll, t, pub):
    out = []
    if coll:
        out.append('<a href="%s%scollections/%s/">%s</a>' % (pub, t["home"], coll["slug"], esc(coll[piece["language"]]["name"])))
    out.append(t["types"].get(piece["type"], piece["type"]))
    if piece.get("evidence"):
        out.append(t["evidence"].get(piece["evidence"], piece["evidence"]))
    return '<p class="label-row">%s</p>' % "<span>·</span>".join("<span>%s</span>" % x for x in out)


def card(piece, t, pub, other=False):
    lang = piece["language"]
    kind = t["types"].get(piece["type"], piece["type"])
    tag = ' <span class="label">%s</span>' % (t["in_other"]) if other else ""
    href = piece.get("external") or (pub + piece["path"])
    venue = " · %s %s" % (t["on_venue"], esc(piece["venue"])) if piece.get("external") else ""
    summary = '<p dir="auto" lang="%s">%s</p>' % (lang, esc(piece["summary"])) if piece.get("summary") else ""
    return ('<li class="entry"><a href="{href}" lang="{lang}" dir="auto"><b>{title}</b></a>'
            '{summary}<p class="label">{kind} · {date}{venue}{tag}</p></li>').format(
                href=esc(href), lang=lang, title=esc(piece["title"]), summary=summary, kind=kind,
                date=fmt_date(piece["first_published"], t is L["ar"] and "ar" or "en"), venue=venue, tag=tag)


def article(site, piece, pieces, colls, pubs):
    lang, t = piece["language"], L[piece["language"]]
    page = piece["path"] + "index.html"
    pub = site.rel(page, site.out)
    other_lang = t["switch_lang"]
    coll = colls.get(piece.get("collection"))
    counterpart = pieces.get((other_lang, piece.get("counterpart_slug") or ""))
    alternates = None
    if counterpart:
        alternates = [(lang, piece["path"]), (other_lang, counterpart["path"]), ("x-default", (piece if lang == "en" else counterpart)["path"])]

    by = "%s %s" % (t["first"], fmt_date(piece["first_published"], lang))
    if piece.get("original_venue") and piece.get("original_url"):
        by += ' %s <a href="%s">%s</a>' % (t["venue_on"], esc(piece["original_url"]), esc(piece["original_venue"]))
    if piece.get("updated"):
        by += " · %s %s" % (t["updated"], fmt_date(piece["updated"], lang))

    blocks = []
    if piece["research"]:
        blocks.append('<section class="aside"><h2>%s</h2><ul class="pub-list">%s</ul></section>' % (
            t["research"], "".join(pub_item(pub_record(pubs, r), t, site.rel(page, ROOT)) for r in piece["research"])))
    if coll:
        same = [p for p in sorted(pieces.values(), key=lambda p: str(p["first_published"]), reverse=True)
                if p["language"] == lang and p.get("collection") == coll["slug"] and p is not piece]
        if same:
            blocks.append('<section class="aside"><h2>%s</h2><ul class="entries">%s</ul><p><a href="%s%scollections/%s/">%s: %s</a></p></section>' % (
                t["next"], card(same[0], t, pub), pub, t["home"], coll["slug"], t["collection"], esc(coll[lang]["name"])))
    if LIVE["pillars"]:
        ref = agenda.pillar_links(piece, pub, t["home"])
        if ref:
            blocks.append(ref)
    if counterpart:
        blocks.append('<p class="notice">%s: <a href="%s%s" lang="%s" dir="auto">%s</a></p>' % (
            t["other_have"], pub, counterpart["path"], other_lang, esc(counterpart["title"])))
    else:
        alt = L[other_lang]["home"] + ("collections/%s/" % coll["slug"] if coll else "ideas/")
        blocks.append('<p class="notice">%s <a href="%s%s">%s</a></p>' % (t["other_none"], pub, alt, t["other_alt"]))
    year = str(piece["first_published"])[:4]
    blocks.append('<p class="cite"><span class="label">%s</span> <span dir="auto">%s (%s). %s. %s</span></p>' % (
        t["cite"], AUTHOR[lang], year, esc(piece["title"]), SITE + piece["path"]))

    body = """<article class="read">
  <header class="read__head">
    {labels}
    <h1>{title}</h1>
    <p class="standfirst">{summary}</p>
    <p class="byline">{by}</p>
  </header>
  <div class="prose">
{html}
  </div>
  <footer class="read__foot">
{blocks}
  </footer>
</article>""".format(labels=labels(piece, coll, t, pub), title=esc(piece["title"]), summary=esc(piece.get("summary") or ""),
                     by=by, html=piece["html"], blocks="\n".join(blocks))
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": piece["title"],
           "inLanguage": lang, "datePublished": str(piece["first_published"]),
           "dateModified": str(piece.get("updated") or piece["first_published"]),
           "author": {"@type": "Person", "name": "Mamdouh Alenezi", "url": SITE},
           "mainEntityOfPage": SITE + piece["path"], "description": piece.get("summary") or ""}]
    if piece.get("theme"):
        ld[0]["keywords"] = piece["theme"]
    if coll:
        ld[0]["articleSection"] = coll[lang]["name"]
    site.write(page, shell(site, lang, page, "%s — %s" % (piece["title"], AUTHOR[lang]), piece.get("summary"),
                           body, "read", alternates, ld, "article"))


def collection(site, coll, lang, pieces, pubs):
    t = L[lang]
    page = t["home"] + "collections/%s/index.html" % coll["slug"]
    pub = site.rel(page, site.out)
    mine = sorted((p for p in pieces.values() if p.get("collection") == coll["slug"]),
                  key=lambda p: str(p["first_published"]), reverse=True)
    here = [p for p in mine if p["language"] == lang]
    there = [p for p in mine if p["language"] != lang]
    lead = pieces.get((lang, coll["cornerstone"].get(lang) or ""))
    parts = []
    if lead:
        parts.append('<section><h2 class="label">%s</h2><ul class="entries entries--lead">%s</ul></section>' % (
            t["cornerstone"], card(lead, t, pub)))
    rest = [p for p in here if p is not lead]
    if rest:
        parts.append('<section><h2 class="label">%s</h2><ol class="entries entries--path">%s</ol></section>' % (
            t["path"], "".join(card(p, t, pub) for p in rest)))
    if there:
        parts.append('<section><h2 class="label">%s</h2><ul class="entries">%s</ul></section>' % (
            t["in_other"], "".join(card(p, t, pub, other=True) for p in there)))
    res = coll.get("research") or {}
    direct = list(res.get("direct") or [])
    for p in mine:
        direct += [r for r in p["research"] if r not in direct]
    background = [r for r in (res.get("background") or []) if r not in direct]
    for label, refs in ((t["direct"], direct), (t["background"], background)):
        if refs:
            parts.append('<section><h2 class="label">%s · %s</h2><ul class="pub-list">%s</ul></section>' % (
                t["pubs"], label, "".join(pub_item(pub_record(pubs, r), t, site.rel(page, ROOT)) for r in refs)))
    if not parts:
        parts.append('<p class="notice">%s</p>' % t["empty"])
    other = L[t["switch_lang"]]
    alternates = [(lang, t["home"] + "collections/%s/" % coll["slug"]),
                  (t["switch_lang"], other["home"] + "collections/%s/" % coll["slug"]),
                  ("x-default", "collections/%s/" % coll["slug"])]
    body = """<div class="coll">
  <header class="coll__head">
    <p class="label-row"><span><a href="{pub}{home}ideas/">{ideas}</a></span><span>·</span><span>{collection}</span></p>
    <h1>{name}</h1>
    <p class="standfirst">{thesis}</p>
  </header>
  {parts}
</div>""".format(pub=pub, home=t["home"], ideas=t["ideas"], collection=t["collection"],
                 name=esc(coll[lang]["name"]), thesis=esc(coll[lang]["thesis"]), parts="\n  ".join(parts))
    site.write(page, shell(site, lang, page, "%s — %s" % (coll[lang]["name"], AUTHOR[lang]), coll[lang]["thesis"],
                           body, "read", alternates))


def ideas_index(site, lang, pieces, colls):
    t = L[lang]
    page = t["home"] + "ideas/index.html"
    pub = site.rel(page, site.out)
    mine = sorted((p for p in pieces.values() if p["language"] == lang),
                  key=lambda p: str(p["first_published"]), reverse=True)
    rows = "".join('<li class="entry"><a href="%s%scollections/%s/"><b>%s</b></a><p>%s</p></li>' % (
        pub, t["home"], c["slug"], esc(c[lang]["name"]), esc(c[lang]["thesis"])) for c in colls.values())
    parts = ['<section><h2 class="label">%s</h2><ol class="entries entries--path">%s</ol></section>' % (t["collections"], rows)]
    if LIVE["pillars"]:      # the five pillars sit above the six collections; off until the owner approves the texts
        parts.insert(0, agenda.research_agenda(lang, colls, pub, t["home"], bool(CASES.get(lang))))
    parts += [x for x in [project_entries(lang, pub)] if x]
    groups = [(t["cornerstones"], ("cornerstone",)), (t["essays"], ("essay", "executive-seat", "brief", "case")),
              (t["foresight"], ("foresight", "data-insight")), (t["perspectives"], ("perspective",))]
    for name, kinds in groups:
        items = [p for p in mine if p["type"] in kinds]
        if items:
            parts.append('<section><h2 class="label">%s</h2><ul class="entries">%s</ul></section>' % (
                name, "".join(card(p, t, pub) for p in items)))
    parts.append('<p class="notice"><a href="%smyblog/">%s</a></p>' % (site.rel(page, ROOT), t["archive"]))
    other = L[t["switch_lang"]]
    alternates = [(lang, t["home"] + "ideas/"), (t["switch_lang"], other["home"] + "ideas/"), ("x-default", "ideas/")]
    body = """<div class="coll">
  <header class="coll__head">
    <h1>{ideas}</h1>
    <p class="standfirst">{lede}</p>
  </header>
  {parts}
</div>""".format(ideas=t["ideas"], lede=t["ideas_lede"], parts="\n  ".join(parts))
    site.write(page, shell(site, lang, page, "%s — %s" % (t["ideas"], AUTHOR[lang]), t.get("ideas_meta") or t["ideas_lede"], body, "read", alternates))


def home(site, lang, pieces, colls, pubs, cfg, person_ld=None):
    """Home page in the executive register. Selections come from data/site.json, per language."""
    t, c = L[lang], cfg[lang]
    page = t["home"] + "index.html"
    pub, root = site.rel(page, site.out), site.rel(page, ROOT)
    mine = sorted((p for p in pieces.values() if p["language"] == lang),
                  key=lambda p: str(p["first_published"]), reverse=True)
    dup = {x for grp in load_json("research-records.json")["same_work"] for x in grp[1:]}   # one work, counted once
    n_peer = sum(1 for p in pubs if p["kind"] != "preprint" and pid(p) not in dup)
    n_work = sum(1 for p in pubs if p["kind"] == "preprint")

    feat = colls[c["featured_collection"]]
    lead = pieces.get((lang, feat["cornerstone"].get(lang) or ""))
    start = ('<p class="home-start">%s: <a href="%s" lang="%s" dir="auto">%s</a></p>' % (
        t["h_start"], esc(lead.get("external") or pub + lead["path"]), lang, esc(lead["title"]))) if lead else ""
    others = "".join('<a class="home-coll" href="%s%scollections/%s/"><b>%s</b><span>%s</span></a>' % (
        pub, t["home"], x["slug"], esc(x[lang]["name"]), esc(x[lang]["thesis"])) for x in colls.values() if x is not feat)

    first = [p for p in mine if p.get("wave", "Wave 1") == "Wave 1"]
    first.sort(key=lambda p: (p["type"] != "cornerstone", ), )
    chosen = [pieces[(lang, s)] for s in c["selected"] if (lang, s) in pieces] or first[:5]
    selected = ('<ul class="entries">%s</ul>' % "".join(card(p, t, pub) for p in chosen)) if chosen else '<p class="notice">%s</p>' % t["h_soon"]
    themes = "".join('<li><a href="%s%sresearch/%s/">%s</a></li>' % (pub, t["home"], slug, esc(name)) for slug, name in c["themes"])
    def impact_item(row):
        # Optional third element: slug of the published case that documents the item.
        case = pieces.get((lang, row[2])) if len(row) > 2 else None
        more = '<p class="home-impact__more"><a href="%s">%s</a></p>' % (esc(pub + case["path"]), t["h_case"]) if case else ""
        return '<li><span class="label" dir="ltr">%s</span><p>%s</p>%s</li>' % (esc(row[0]), esc(row[1]), more)
    impact = "".join(impact_item(row) for row in c["impact"])
    about = pub + (t["nav"][-1][0])
    # Optional: one line under the impact items that points to the executive profile (text, link label).
    note = c.get("impact_note")
    impact_note = '<p class="home-impact__note">%s <a href="%s">%s</a></p>' % (esc(note[0]), esc(about), esc(note[1])) if note else ""
    # Optional: the leadership sequence from the cross-institution case, linked to that case.
    ap = c.get("approach")
    ap_case = pieces.get((lang, ap["case"])) if ap else None
    approach = ('<div class="home-approach"><p class="label label--bronze">%s</p><ol class="home-stages">%s</ol>'
                '<p>%s <a href="%s">%s</a></p></div>' % (
                    esc(ap["label"]), "".join("<li>%s</li>" % esc(x) for x in ap["stages"]), esc(ap["line"]),
                    esc(pub + ap_case["path"]), t["h_case"])) if ap_case else ""
    # Optional: one line under each contact route saying what to include in the message.
    cues = c.get("route_cues", {})
    routes = "".join('<li><a href="%scontact.html#%s">%s</a>%s</li>' % (
        root, k, esc(v), '<p class="home-routes__cue">%s</p>' % esc(cues[k]) if k in cues else "") for k, v in t["h_routes"])
    other = L[t["switch_lang"]]
    alternates = [(lang, t["home"]), (t["switch_lang"], other["home"]), ("x-default", "")]
    body = """<section class="hero-x">
  <div class="hero-x__in">
    <div class="hero-x__main">
      <p class="hero-x__desc">{desc}</p>
      <h1>{headline}</h1>
      <p class="hero-x__statement">{statement}</p>
    </div>
    <dl class="cred">
      <div><dt dir="ltr">{n_peer}</dt><dd>{l_pubs}</dd></div>
      <div><dt dir="ltr">{h}</dt><dd>{l_h}</dd></div>
      <p>{roles}</p>
    </dl>
  </div>
</section>
<div class="home">
<section class="home-sec">
  <header class="home-sec__head"><h2 class="label"><span dir="ltr">01</span> / {l_coll}</h2><a href="{pub}{home}ideas/">{l_all}</a></header>
  <div class="home-colls">
    <div class="home-feature">
      <p class="label label--bronze">{l_feat}</p>
      <h3><a href="{pub}{home}collections/{fslug}/">{fname}</a></h3>
      <p>{fthesis}</p>
      {start}
    </div>
    <div class="home-colls__rest">{others}</div>
  </div>
</section>
<section class="home-sec">
  <header class="home-sec__head"><h2 class="label"><span dir="ltr">02</span> / {l_sel}</h2><a href="{pub}{home}ideas/">{l_all}</a></header>
  {selected}
</section>
{projects}
<section class="home-sec home-two">
  <div>
    <header class="home-sec__head"><h2 class="label"><span dir="ltr">03</span> / {l_res}</h2><a href="{root}publications.html">{l_allpubs}</a></header>
    <p class="home-lede">{l_res_lede}</p>
    <ul class="home-figs">
      <li><b dir="ltr">{n_peer}</b><span>{l_pubs}</span></li>
      <li><b dir="ltr">{n_work}</b><span>{l_work}</span></li>
    </ul>
  </div>
  <div>
    <header class="home-sec__head"><h2 class="label">{l_themes}</h2></header>
    <ol class="home-list">{themes}</ol>
  </div>
</section>
<section class="home-sec">
  <header class="home-sec__head"><h2 class="label"><span dir="ltr">04</span> / {l_impact}</h2><a href="{about}">{l_about}</a></header>
  <ul class="home-impact">{impact}</ul>
  {impact_note}
  {approach}
</section>
<section class="home-sec home-ref">
  <p class="label label--bronze">{l_ref}</p>
  <h3>{l_refname}</h3>
  <p>{ai}</p>
  <p><a class="home-link" href="{root}{ref_path}">{l_open}</a></p>
</section>
<section class="home-sec">
  <header class="home-sec__head"><h2 class="label"><span dir="ltr">05</span> / {l_engage}</h2></header>
  <ul class="home-routes">{routes}</ul>
</section>
</div>""".format(desc=esc(c["descriptor"]), headline=esc(c["headline"]), statement=esc(c["statement"]), roles=esc(c["roles"]),
                 n_peer=n_peer, n_work=n_work, h=cfg["h_index"], l_pubs=t["h_pubs"], l_h=t["h_hindex"], l_work=t["h_working"],
                 pub=pub, root=root, home=t["home"], l_coll=t["h_collections"], l_all=t["all_ideas"], l_feat=t["h_featured"],
                 fslug=feat["slug"], fname=esc(feat[lang]["name"]), fthesis=esc(feat[lang]["thesis"]), start=start, others=others,
                 l_sel=t["h_selected"], selected=selected, projects=project_feature(lang, pub), l_res=t["h_research"], l_allpubs=t["h_all_pubs"],
                 l_res_lede=t["h_research_lede"], l_themes=t["h_themes"], themes=themes, l_impact=t["h_impact"],
                 about=about, l_about=t["h_about"], impact=impact, impact_note=impact_note, approach=approach, l_ref=t["h_reference"], l_refname=t["h_reference_name"],
                 ai=esc(c["ai_strategy"]), ref_path=t["home"] + "ai-strategy/", l_open=t["h_open"], l_engage=t["h_engage"], routes=routes)
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "url": SITE + t["home"], "name": t["brand"],
           "alternateName": AUTHOR["ar" if lang == "en" else "en"], "inLanguage": lang}]
    if lang == "en":
        ld[0]["@id"] = WEBSITE_ID
    if person_ld:
        ld = [person_ld, {"@context": "https://schema.org", "@type": "ProfilePage", "url": SITE + t["home"],
                          "inLanguage": lang, "mainEntity": {"@id": person_ld.get("@id")}}] + ld
    site.write(page, shell(site, lang, page, "%s — %s" % (AUTHOR[lang], c["descriptor"]), c.get("meta_description") or c["statement"], body,
                           "home", alternates, ld, "profile"))


def theme_of(p, themes, overrides):
    if p["title"] in overrides:
        return overrides[p["title"]]
    for th in themes:
        if p["kind"] == "preprint" and th.get("lead"):
            return th["slug"]
        if th.get("from_year") and p["year"] < th["from_year"]:
            continue
        if re.search(th["match"], p["title"], re.I):
            return th["slug"]
    return themes[-1]["slug"]


KIND_ID = {"journal": "J", "conference": "C", "chapter": "BC", "preprint": "P"}

RL = {
    "en": dict(
        lede="Research in software engineering since 2013, now centered on how the discipline changes when AI systems write, review and operate code.",
        ov="Overview and academic contribution",
        ov_body=["The record begins with empirical software engineering: mining open-source repositories to study how quality, architecture and defects evolve, and building models that predict where vulnerabilities will appear.",
                 "A second strand studies how engineers and institutions build capability, through curricula, program evaluation, quality assurance and the digital transformation of universities.",
                 "Since 2023 the work has turned to AI-native and agentic software engineering: specification, verification, governance, and the education of engineers who direct and supervise autonomous systems."],
        n_peer="peer-reviewed works", n_work="working papers and preprints", verified="Verified",
        themes="Research themes", selected="Selected publications", inventory="Full publication inventory",
        inv_lede="Every peer-reviewed work, newest first. Each entry opens its own record.",
        inv_link="Open the inventory", searchable="Searchable list with filters",
        briefs="Research briefs", briefs_lede="Short readings of selected papers for decision-makers: what the paper found, what to do about it, and how far the evidence goes.",
        wp="Working papers and preprints", wp_lede="Working papers are not peer-reviewed. They are listed apart from the peer-reviewed record and never counted with it.",
        wp_link="All working papers", kinds={"journal": "Journal article", "conference": "Conference paper", "chapter": "Book chapter", "preprint": "Working paper"},
        peer_note="Peer-reviewed", wp_note="Working paper. Not peer-reviewed.", authors="Authors", venue="Published in", theme="Theme", also="Also relevant to",
        contribution="Research contribution", method="Method", abstract="Abstract",
        abs_lic={"arxiv": "Author's abstract, from the arXiv record.", "cc": "Abstract reproduced under the article's Creative Commons license (%s).", "open-access": "Author's abstract. The article is open access at the publisher."},
        abs_none="The abstract is available with the publisher's record.", links="Links", doi="DOI", arxiv="arXiv record", pdf="Open-access PDF", publisher="Publisher's record",
        related="Related records", same="The same work, also published as", rel="Shares substantial content with", cite="Cite", also_as="Also published as",
        by_type="By type", recent="Recent peer-reviewed publications", all_in_theme="All records in this theme are in the inventory.", record_lang=""),
    "ar": dict(
        lede="أبحاث في هندسة البرمجيات منذ عام 2013، يتركّز اهتمامها اليوم على ما يتغيّر في هذا الحقل حين تكتب أنظمة الذكاء الاصطناعي الشيفرة وتراجعها وتشغّلها.",
        ov="نظرة عامة والإسهام العلمي",
        ov_body=["بدأ هذا السجلّ بهندسة البرمجيات التجريبية: تحليل مستودعات البرمجيات المفتوحة لدراسة تطوّر الجودة والمعمارية والعيوب، وبناء نماذج تتنبأ بمواضع الثغرات قبل ظهورها.",
                 "ويتناول مسارٌ ثانٍ كيف يبني المهندسون والمؤسسات قدراتهم، عبر المناهج وتقويم البرامج وضمان الجودة والتحوّل الرقمي في الجامعات.",
                 "ومنذ عام 2023 اتجه العمل إلى هندسة البرمجيات في عصر الذكاء الاصطناعي والوكلاء: المواصفات والتحقق والحوكمة، وإعداد المهندس الذي يوجّه الأنظمة المستقلة ويشرف عليها."],
        n_peer="عملاً علمياً محكّماً", n_work="ورقة عمل ومسوّدة بحثية", verified="تاريخ التحقق",
        themes="المحاور البحثية", selected="منشورات مختارة", inventory="السجلّ الكامل للمنشورات",
        inv_lede="جميع الأعمال المحكّمة، الأحدث أولاً. لكل عمل صفحة خاصة ببياناته.",
        inv_link="افتح السجلّ", searchable="القائمة القابلة للبحث والتصفية",
        briefs="موجزات بحثية", briefs_lede="قراءات موجزة لأوراق مختارة، موجّهة إلى صاحب القرار: ما الذي توصّلت إليه الورقة، وما الذي ينبغي فعله، وما حدود الدليل.",
        wp="أوراق العمل والمسوّدات البحثية", wp_lede="أوراق العمل غير محكّمة، ولذلك تُدرج منفصلةً عن السجلّ المحكّم ولا تُحتسب ضمنه.",
        wp_link="جميع أوراق العمل", kinds={"journal": "مقالة في مجلة", "conference": "ورقة مؤتمر", "chapter": "فصل في كتاب", "preprint": "ورقة عمل"},
        by_type="بحسب النوع", recent="أحدث الأبحاث المحكّمة", all_in_theme="جميع أعمال هذا المحور مدرجة في السجلّ الكامل.", also_as="نُشر أيضاً بصيغة",
        record_lang="صفحة العمل بالإنجليزية"),
}


def pid(p):
    return (p.get("ref") or "%s-%s" % (KIND_ID[p["kind"]], p["num"])).lower()


def doi_url(p):
    d = p.get("doi") or ""
    return d if (not d or d.startswith("http")) else "https://doi.org/" + d


def research(site, lang, pubs, colls, cfg_themes, pieces=None):
    """Research hub, theme pages, inventory, working papers and one record page per publication.
    Peer-reviewed work and working papers are never mixed or counted together."""
    t, r = L[lang], RL[lang]
    themes = cfg_themes["themes"]
    cls = load_json("research-classification.json")["papers"]
    rec = load_json("research-records.json")
    try:
        abstracts = load_json("research-abstracts.json")["abstracts"]
    except (IOError, OSError):
        abstracts = {}
    byid = {pid(p): p for p in pubs}
    dup = {x: grp[0] for grp in rec["same_work"] for x in grp[1:]}           # secondary record -> primary
    twins = {}
    for grp in rec["same_work"]:
        for x in grp:
            twins.setdefault(x, []).extend(("same", y) for y in grp if y != x)
    for grp in rec["related"]:
        for x in grp:
            twins.setdefault(x, []).extend(("rel", y) for y in grp if y != x)
    theme_slug = lambda p: cls[pid(p)]["theme"] if pid(p) in cls else theme_of(p, themes, cfg_themes.get("overrides") or {})
    tname = {th["slug"]: th[lang]["name"] for th in themes}
    unique = [p for p in pubs if pid(p) not in dup]
    peer = sorted([p for p in unique if p["kind"] != "preprint"], key=lambda p: (-p["year"], p["title"]))
    work = sorted([p for p in unique if p["kind"] == "preprint"], key=lambda p: (-p["year"], pid(p)))
    other = L[t["switch_lang"]]
    en_pub = lambda page: site.rel(page, site.out)          # record pages exist in English only

    def rec_href(page, p):
        return "%sresearch/publications/%s/" % (en_pub(page), pid(p))

    def item(page, p, with_kind=True):
        extra = "".join(' · %s: %s, %s' % (r["also_as"], r["kinds"][byid[y]["kind"]], byid[y]["year"])
                        for k, y in twins.get(pid(p), []) if k == "same" and lang in ("en", "ar"))
        kind = '<span class="label" dir="auto">%s</span>' % r["kinds"][p["kind"]] if with_kind else ""
        return ('<li>%s<span class="pub-ref" dir="ltr" lang="en"><a href="%s" hreflang="en"><b>%s</b></a><br>%s. <i>%s</i>, %s</span>%s</li>'
                % (kind, rec_href(page, p), esc(p["title"]), esc(p["authors"].rstrip(".")), esc(p["venue"]), p["year"],
                   '<span class="label" dir="auto">%s</span>' % extra.lstrip(" ·") if extra else ""))

    def count_line(items):
        a = sum(1 for p in items if p["kind"] != "preprint")
        b = len(items) - a
        return '<span dir="ltr">%d</span> %s' % (a, t["r_count"]) + (
            ' · <span dir="ltr">%d</span> %s' % (b, "working paper" if (b == 1 and lang == "en") else t["r_wcount"]) if b else "")

    def alts(path):
        return [(lang, t["home"] + path), (t["switch_lang"], other["home"] + path), ("x-default", path)]

    # ---- hub
    page = t["home"] + "research/index.html"
    pub, root = site.rel(page, site.out), site.rel(page, ROOT)
    base = pub + t["home"] + "research/"
    rows = "".join('<li class="entry"><a href="%s%s/"><b>%s</b></a><p>%s</p><p class="label">%s%s</p></li>' % (
        base, th["slug"], esc(th[lang]["name"]), esc(th[lang]["overview"]),
        count_line([p for p in unique if theme_slug(p) == th["slug"]]), " · " + t["r_program"] if th.get("lead") else "") for th in themes)
    selected = [byid[x] for x in rec.get("selected", []) if x in byid]
    plural = {"journal": "journal articles", "conference": "conference papers", "chapter": "book chapters"}
    types = " · ".join('<span dir="ltr">%d</span> %s' % (sum(1 for p in peer if p["kind"] == k), plural[k] if lang == "en" else r["kinds"][k])
                       for k in ("journal", "conference", "chapter") if any(p["kind"] == k for p in peer))
    all_briefs = sorted((p for p in (pieces or {}).values() if p["type"] == "brief"),
                        key=lambda p: str(p["first_published"]), reverse=True)
    own = [p for p in all_briefs if p["language"] == lang] or [p for p in all_briefs if p["language"] == "en"]
    briefs = ""
    if own:
        briefs = '\n  <section><h2 class="label">%s</h2><p>%s</p><ul class="entries">%s</ul></section>' % (
            r["briefs"], r["briefs_lede"], "".join(
                '<li class="entry"><a href="%s%sideas/%s/" hreflang="%s" lang="%s" dir="auto"><b>%s</b></a><p lang="%s" dir="auto">%s</p></li>' % (
                    pub, L[p["language"]]["home"], p["slug"], p["language"], p["language"], esc(p["title"]),
                    p["language"], esc(p.get("summary") or "")) for p in own))
    body = """<div class="coll">
  <header class="coll__head"><h1>{title}</h1><p class="standfirst">{lede}</p></header>
  <section><h2 class="label">{ov}</h2>{ovb}
    <p class="rec-count"><b dir="ltr">{np}</b> {lp} · <b dir="ltr">{nw}</b> {lw}</p>
    <p class="notice">{method} {verified}: <span dir="ltr">{vdate}</span>.</p></section>
  <section><h2 class="label">{themes}</h2><ol class="entries entries--path">{rows}</ol></section>{briefs}
  <section><h2 class="label">{selected}</h2><ul class="pub-list">{sel}</ul></section>
  <section><h2 class="label">{inventory}</h2><p>{inv_lede}</p><p class="label">{types}</p>
    <p><a href="{base}publications/"><b>{inv_link}</b></a> · <a href="{root}publications.html">{searchable}</a></p></section>
  <section><h2 class="label">{wp}</h2><p>{wp_lede}</p><ul class="pub-list">{wps}</ul></section>
</div>""".format(title=t["r_title"], lede=r["lede"], ov=r["ov"], ovb="".join("<p>%s</p>" % esc(x) for x in r["ov_body"]),
                 np=len(peer), lp=r["n_peer"], nw=len(work), lw=r["n_work"], method=esc(rec["method"][lang]),
                 verified=r["verified"], vdate=fmt_date(rec["verified"], lang), themes=r["themes"], rows=rows,
                 selected=r["selected"], sel="".join(item(page, p) for p in selected), inventory=r["inventory"],
                 inv_lede=r["inv_lede"], types=types, base=base, inv_link=r["inv_link"], root=root, searchable=r["searchable"],
                 wp=r["wp"], wp_lede=r["wp_lede"], wps="".join(item(page, p, False) for p in work), briefs=briefs)
    site.write(page, shell(site, lang, page, "%s — %s" % (t["r_title"], AUTHOR[lang]), r["lede"], body, "read", alts("research/")))

    # ---- inventory and working papers
    page = t["home"] + "research/publications/index.html"
    pub = site.rel(page, site.out)
    years = []
    for p in peer:
        if not years or years[-1][0] != p["year"]:
            years.append((p["year"], []))
        years[-1][1].append(p)
    body = """<div class="coll">
  <header class="coll__head"><p class="label-row"><span><a href="{base}">{research}</a></span><span>·</span><span><span dir="ltr">{n}</span> {lp}</span></p>
    <h1>{title}</h1><p class="standfirst">{lede}</p><p class="notice">{method} {verified}: <span dir="ltr">{vdate}</span>.</p></header>
  {years}
</div>""".format(base=pub + t["home"] + "research/", research=t["r_title"], n=len(peer), lp=r["n_peer"], title=r["inventory"],
                 lede=r["inv_lede"], method=esc(rec["method"][lang]), verified=r["verified"], vdate=fmt_date(rec["verified"], lang),
                 years="\n  ".join('<section><h2 class="label" dir="ltr">%d</h2><ul class="pub-list">%s</ul></section>' % (
                     y, "".join(item(page, p) for p in items)) for y, items in years))
    site.write(page, shell(site, lang, page, "%s — %s" % (r["inventory"], AUTHOR[lang]), r["inv_lede"], body, "read",
                           alts("research/publications/")))

    page = t["home"] + "research/working-papers/index.html"
    pub = site.rel(page, site.out)
    body = """<div class="coll">
  <header class="coll__head"><p class="label-row"><span><a href="{base}">{research}</a></span><span>·</span><span><span dir="ltr">{n}</span> {lw}</span></p>
    <h1>{title}</h1><p class="standfirst">{lede}</p></header>
  <section><ul class="pub-list">{items}</ul></section>
</div>""".format(base=pub + t["home"] + "research/", research=t["r_title"], n=len(work), lw=r["n_work"], title=r["wp"],
                 lede=r["wp_lede"], items="".join(item(page, p, False) for p in work))
    site.write(page, shell(site, lang, page, "%s — %s" % (r["wp"], AUTHOR[lang]), r["wp_lede"], body, "read",
                           alts("research/working-papers/")))

    # ---- theme pages
    for th in themes:
        page = t["home"] + "research/%s/index.html" % th["slug"]
        pub, root = site.rel(page, site.out), site.rel(page, ROOT)
        items = [p for p in unique if theme_slug(p) == th["slug"]]
        tw = [p for p in work if p in items]
        tp = [p for p in peer if p in items]
        parts = []
        if tp:
            parts.append('<section><h2 class="label">%s</h2><ul class="pub-list">%s</ul><p class="notice">%s <a href="%s%sresearch/publications/">%s</a></p></section>' % (
                r["recent"], "".join(item(page, p) for p in tp[:10]), r["all_in_theme"], pub, t["home"], r["inventory"]))
        if tw:
            parts.append('<section><h2 class="label">%s</h2><ul class="pub-list">%s</ul></section>' % (
                t["r_wp"], "".join(item(page, p, False) for p in tw)))
        refs = set()
        for p in items:
            refs.update(x for x in (p.get("ref"), (p.get("doi") or "").replace("https://doi.org/", ""),
                                    (p.get("url") or "").rsplit("/abs/", 1)[-1]) if x)
        related = [c for c in colls.values()
                   if refs & set((c.get("research") or {}).get("direct", []) + (c.get("research") or {}).get("background", []))]
        if related:
            parts.append('<section><h2 class="label">%s</h2><ul class="entries">%s</ul></section>' % (t["r_related"], "".join(
                '<li class="entry"><a href="%s%scollections/%s/"><b>%s</b></a></li>' % (pub, t["home"], c["slug"], esc(c[lang]["name"]))
                for c in related)))
        body = """<div class="coll">
  <header class="coll__head">
    <p class="label-row"><span><a href="{pub}{home}research/">{research}</a></span><span>·</span><span>{counts}</span></p>
    <h1>{name}</h1><p class="standfirst">{overview}</p>
  </header>
  {parts}
</div>""".format(pub=pub, home=t["home"], research=t["r_title"], counts=count_line(items), name=esc(th[lang]["name"]),
                 overview=esc(th[lang]["overview"]), parts="\n  ".join(parts))
        site.write(page, shell(site, lang, page, "%s — %s" % (th[lang]["name"], AUTHOR[lang]), th[lang]["overview"],
                               body, "read", alts("research/%s/" % th["slug"])))

    # ---- one record per publication (English only: the bibliographic record is in English)
    if lang != "en":
        return
    for p in pubs:
        i = pid(p)
        c = cls.get(i, {})
        page = "research/publications/%s/index.html" % i
        pub, root = site.rel(page, site.out), site.rel(page, ROOT)
        is_wp = p["kind"] == "preprint"
        links = []
        if p.get("doi"):
            links.append('<a href="%s">%s</a>' % (esc(doi_url(p)), r["doi"]))
        if p.get("url"):
            links.append('<a href="%s">%s</a>' % (esc(p["url"]), r["arxiv"] if "arxiv.org" in p["url"] else "SSRN record" if "ssrn.com" in p["url"]
                         else "ResearchGate record" if "researchgate.net" in p["url"] else r["publisher"]))
        if p.get("pdf"):
            links.append('<a href="%s">%s</a>' % (esc(p["pdf"] if p["pdf"].startswith("http") else root + p["pdf"]), r["pdf"]))
        a = abstracts.get(i)
        if a:
            lic = r["abs_lic"][a["license"]] if a["license"] in ("arxiv", "open-access") else r["abs_lic"]["cc"] % a["license"].upper().replace("CC-", "CC ")
            abstract = '<section><h2 class="label">%s</h2><p class="rec-abstract">%s</p><p class="notice">%s</p></section>' % (
                r["abstract"], esc(a["text"]), lic)
        else:
            abstract = '<section><h2 class="label">%s</h2><p class="notice">%s</p></section>' % (r["abstract"], r["abs_none"])
        contrib = ""
        if c.get("note"):
            contrib = '<section><h2 class="label">%s</h2><p>%s.</p>%s</section>' % (
                r["contribution"], esc(c["note"].rstrip(".")),
                '<p class="label">%s: %s</p>' % (r["method"], esc(c["method"])) if c.get("method") and "title" not in c["method"].lower() else "")
        th = '<a href="%sresearch/%s/">%s</a>' % (pub, c["theme"], esc(tname[c["theme"]])) if c.get("theme") else ""
        if c.get("secondary"):
            th += ' · %s <a href="%sresearch/%s/">%s</a>' % (r["also"], pub, c["secondary"], esc(tname[c["secondary"]]))
        rel = "".join('<li>%s <a href="%sresearch/publications/%s/">%s</a> (%s, %s)</li>' % (
            r["same"] if k == "same" else r["rel"], pub, y, esc(byid[y]["title"]), r["kinds"][byid[y]["kind"]], byid[y]["year"])
            for k, y in twins.get(i, []))
        cite = "%s (%s). %s. %s.%s" % (p["authors"].rstrip("."), p["year"], p["title"], p["venue"],
                                      " " + doi_url(p) if p.get("doi") else (" " + p["url"] if p.get("url") else ""))
        body = """<div class="coll rec">
  <header class="coll__head">
    <p class="label-row"><span><a href="{pub}research/">{research}</a></span><span>·</span><span>{kind}</span><span>·</span><span>{year}</span></p>
    <h1>{title}</h1>
    <p class="notice">{status}</p>
    <p class="rec-meta"><span class="label">{l_authors}</span> {authors}</p>
    <p class="rec-meta"><span class="label">{l_venue}</span> <i>{venue}</i>, {year}</p>
    {theme}
  </header>
  {contrib}
  {abstract}
  {links}
  {rel}
  <section><h2 class="label">{l_cite}</h2><p class="rec-cite">{cite}</p></section>
</div>""".format(pub=pub, research=t["r_title"], kind=r["kinds"][p["kind"]], year=p["year"], title=esc(p["title"]),
                 status=r["wp_note"] if is_wp else r["peer_note"], l_authors=r["authors"], authors=esc(p["authors"].rstrip(".")),
                 l_venue=r["venue"], venue=esc(p["venue"]),
                 theme='<p class="rec-meta"><span class="label">%s</span> %s</p>' % (r["theme"], th) if th else "",
                 contrib=contrib, abstract=abstract,
                 links='<section><h2 class="label">%s</h2><p>%s</p></section>' % (r["links"], " · ".join(links)) if links else "",
                 rel='<section><h2 class="label">%s</h2><ul class="entries">%s</ul></section>' % (r["related"], rel) if rel else "",
                 l_cite=r["cite"], cite=esc(cite))
        names = [n.strip() for n in re.split(r",\s*(?:and\s+)?|\s+and\s+", p["authors"].rstrip(".")) if n.strip()]
        ld = {"@context": "https://schema.org", "@type": "ScholarlyArticle" if p["kind"] != "chapter" else "Chapter",
              "headline": p["title"], "name": p["title"], "author": [{"@type": "Person", "name": n} for n in names],
              "datePublished": str(p["year"]), "isPartOf": {"@type": "Periodical" if p["kind"] == "journal" else "CreativeWork", "name": p["venue"]},
              "url": SITE + "research/publications/%s/" % i, "inLanguage": "en"}
        same = [x for x in (doi_url(p), p.get("url")) if x]
        if same:
            ld["sameAs"] = same
        if is_wp:
            ld["creativeWorkStatus"] = "Working paper, not peer-reviewed"
        desc = "%s. %s, %s." % ((c.get("note") or p["title"]).rstrip("."), p["venue"].rstrip("."), p["year"])
        head_title = "%s (%s, %s)" % (p["title"], r["kinds"][p["kind"]].lower(), p["year"]) if i in dup else p["title"]
        site.write(page, shell(site, "en", page, "%s — %s" % (head_title, AUTHOR["en"]), desc, body, "read",
                               [("en", "research/publications/%s/" % i)], [ld], "article"))


def about_ar(site, pubs, cfg):
    """Arabic About page: written natively in _content/_pages/ar/about.md, not generated from the English page."""
    path = os.path.join(CONTENT, "_pages", "ar", "about.md")
    if not os.path.exists(path):
        return
    t, c = L["ar"], cfg["ar"]
    page = "ar/about/index.html"
    pub, root = site.rel(page, site.out), site.rel(page, ROOT)
    dup = {x for grp in load_json("research-records.json")["same_work"] for x in grp[1:]}
    reviewed = sum(1 for p in pubs if p["kind"] != "preprint" and pid(p) not in dup)
    text = open(path, encoding="utf-8").read().replace("{reviewed}", str(reviewed)).replace("{root}", root).replace("{ar}", pub + "ar/")
    md = markdown.Markdown(extensions=["extra", "sane_lists", "smarty"], output_format="html5")
    body = """<article class="read">
  <header class="read__head">
    <p class="label-row"><span>عن الكاتب</span><span>·</span><span>{descriptor}</span></p>
    <h1>{headline}</h1>
    <p class="standfirst">{statement}</p>
  </header>
  <div class="prose">
{html}
  </div>
</article>""".format(descriptor=esc(c["descriptor"]), headline=esc(c["headline"]), statement=esc(c["statement"]), html=md.convert(text))
    ld = [{"@context": "https://schema.org", "@type": "ProfilePage", "inLanguage": "ar", "url": SITE + "ar/about/",
           "mainEntity": {"@type": "Person", "@id": SITE + "#person", "name": "Mamdouh Alenezi", "alternateName": "ممدوح العنزي",
                          "jobTitle": c["descriptor"], "description": c["statement"]}}]
    site.write(page, shell(site, "ar", page, "عن الكاتب — %s" % AUTHOR["ar"], "%s. %s" % (c["descriptor"], c["statement"]), body, "read",
                           [("ar", "ar/about/"), ("en", "about.html"), ("x-default", "about.html")], ld, "profile"))


def cases(site, lang):
    t = L[lang]
    page = t["home"] + "cases/index.html"
    other = L[t["switch_lang"]]
    pub = site.rel(page, site.out)
    rows = "".join('<li class="entry"><a href="%s%sideas/%s/"><b>%s</b></a><p>%s</p></li>' % (
        pub, t["home"], p["slug"], esc(p["title"]), esc(p.get("summary") or "")) for p in CASES[lang])
    body = """<div class="coll">
  <header class="coll__head"><h1>{title}</h1><p class="standfirst">{lede}</p></header>
  <section><ul class="entries">{rows}</ul></section>
</div>""".format(title=t["c_title"], lede=t["c_lede"], rows=rows)
    alternates = [(lang, t["home"] + "cases/")] + ([(t["switch_lang"], other["home"] + "cases/")] if CASES.get(t["switch_lang"]) else [])
    if CASES.get("en"):
        alternates.append(("x-default", "cases/"))
    site.write(page, shell(site, lang, page, "%s — %s" % (t["c_title"], AUTHOR[lang]), t["c_lede"], body, "read", alternates))


def subscribe(site, lang):
    t = L[lang]
    page = t["home"] + "subscribe/index.html"
    pub = site.rel(page, site.out)
    other = L[t["switch_lang"]]
    body = """<div class="coll">
  <header class="coll__head"><h1>{title}</h1><p class="standfirst">{lede}</p></header>
  <p class="notice">{soon} <a href="{pub}{home}feed.xml">{feed}</a></p>
</div>""".format(title=t["s_title"], lede=t["s_lede"], soon=t["s_soon"], pub=pub, home=t["home"], feed=t["s_feed"])
    alternates = [(lang, t["home"] + "subscribe/"), (t["switch_lang"], other["home"] + "subscribe/"), ("x-default", "subscribe/")]
    site.write(page, shell(site, lang, page, "%s — %s" % (t["s_title"], AUTHOR[lang]), t["s_lede"], body, "read", alternates))


# --------------------------------------------------------------------------- search
# Existing pages added to the search index: read from the built HTML, so the index never restates them.
SEARCH_PAGES = {
    "en": ["about.html", "leadership.html", "projects.html", "speaking.html", "academy.html", "bio.html",
           "ai-strategy/index.html", "ai-strategy/institutional-capability/index.html", "contact.html"],
    "ar": ["ar/about/index.html", "ar/ai-strategy/index.html", "ar/ai-strategy/institutional-capability/index.html",
           "leadership_arabic.html", "projects_arabic.html",
           "academy_arabic.html"],
}


def plain(fragment):
    """Readable text of an HTML fragment."""
    fragment = re.sub(r"(?is)<(script|style|noscript|svg|nav|button|select|template)\b.*?</\1>", " ", fragment)
    fragment = re.sub(r"(?s)<[^>]+>", " ", fragment)
    return re.sub(r"\s+", " ", html.unescape(fragment)).strip()


def page_entry(site, path, kind):
    full = next((f for f in (os.path.join(site.out, path), os.path.join(ROOT, path)) if os.path.exists(f)), None)
    if not full:
        return None
    text = open(full, encoding="utf-8").read()
    main = re.search(r"(?is)<main\b[^>]*>(.*)</main>", text)
    h1 = re.search(r"(?is)<h1\b[^>]*>(.*?)</h1>", text)
    desc = re.search(r'(?is)<meta name="description" content="([^"]*)"', text)
    name = re.search(r"(?is)<title>(.*?)</title>", text)
    # The page's name comes from its <title>; its headline joins the summary.
    title = re.split(r"\s+[—|]\s+", html.unescape(name.group(1)).strip())[0] if name else ""
    head = plain(re.sub(r'(?is)<span class="ax-kicker">.*?</span>', "", h1.group(1))) if h1 else ""
    if not title or not main:
        return None
    url = path[:-len("index.html")] if path.endswith("index.html") else path
    return dict(t=title, u=url, k=kind, s=" ".join(x for x in (head, html.unescape(desc.group(1)) if desc else "") if x),
                x=plain(main.group(1)))


def search(site, lang, catalog, colls, pubs):
    """The search page and its index for one language. The index is a plain JSON file read by assets/search.js."""
    t = L[lang]
    kinds = t["q_kinds"]
    page = t["home"] + "search/index.html"
    pub = site.rel(page, site.out)
    root = site.rel(page, ROOT)
    entries = []
    for p in sorted((p for p in catalog.values() if p["language"] == lang),
                    key=lambda p: str(p["first_published"]), reverse=True):
        e = dict(t=p["title"], k=t["types"].get(p["type"], p["type"]), m=fmt_date(p["first_published"], lang),
                 s=p.get("summary") or "")
        if p.get("external"):
            e.update(u=p["external"], e=1, m="%s · %s %s" % (e["m"], t["q_external"], p["venue"]))
        else:
            e.update(u=p["path"], x=plain(p["html"]))
        entries.append(e)
    for c in colls.values():
        entries.append(dict(t=c[lang]["name"], u="%scollections/%s/" % (t["home"], c["slug"]), k=kinds["collection"],
                            s=c[lang]["thesis"]))
    for p in load_projects(lang):
        entries.append(dict(t=p["title"], u=p["path"], k=PROJECT_T[lang]["kind"], s=p["summary"],
                            x=" ".join([p["question"], p.get("native_name") or "", p["map_text"], p["probe_text"],
                                        plain(re.sub(r"\[\[\w+\]\]", "", p["html"]))])))
    for path in SEARCH_PAGES[lang]:
        e = page_entry(site, path, kinds["page"])
        if e:
            entries.append(e)
    # The research record is in English in both editions: one record page per work.
    for p in sorted(pubs, key=lambda p: -int(p["year"])):
        e = dict(t=p["title"], u="research/publications/%s/" % pid(p), k=kinds[p["kind"]], m=str(p["year"]),
                 s="%s %s" % (p["authors"], p["venue"]))
        if lang != "en":
            e["l"] = "en"
        entries.append(e)
    site.write(t["home"] + "search/index.json", json.dumps(entries, ensure_ascii=False, separators=(",", ":")))
    text = {k: t[k] for k in ("q_loading", "q_failed", "q_none", "q_one", "q_many", "q_capped", "q_other")}
    body = """<div class="coll search" data-root="{pub}" data-text="{text}">
  <header class="coll__head">
    <h1>{title}</h1>
    <p class="standfirst">{lede}</p>
  </header>
  <form class="search__form" role="search" action="" method="get">
    <label for="q">{label}</label>
    <input id="q" name="q" type="search" autocomplete="off" spellcheck="false" enterkeyhint="search" aria-describedby="q-hint">
    <p class="search__hint" id="q-hint">{hint}</p>
  </form>
  <noscript><p class="notice">{noscript}</p></noscript>
  <p class="label search__status" id="search-status" role="status" aria-live="polite"></p>
  <ol class="entries" id="search-results"></ol>
</div>
<script src="{root}assets/search.js" defer></script>""".format(
        pub=pub, text=esc(json.dumps(text, ensure_ascii=False)), title=t["q_title"], lede=t["q_lede"],
        label=t["q_label"], hint=t["q_hint"], noscript=t["q_noscript"], root=root)
    other = L[t["switch_lang"]]
    alternates = [(lang, t["home"] + "search/"), (t["switch_lang"], other["home"] + "search/"), ("x-default", "search/")]
    out = shell(site, lang, page, "%s — %s" % (t["q_title"], AUTHOR[lang]), t["q_lede"], body, "read", alternates)
    # A page of search results is not something to index.
    site.write(page, out.replace('content="index, follow, max-image-preview:large"', 'content="noindex, follow"'))


# Reference layout for the AI Strategy page: (section id, kind, rail label).
REFERENCE_SECTIONS = [
    ("evidence", "evidence", "What the research says"), ("terms", "concept", "Four terms"),
    ("frameworks", "concept", "Frameworks"), ("system", "concept", "Twelve decisions"),
    ("tools", "tool", "Working tools"), ("roadmap", "recommendation", "Roadmap"),
    ("cases", "evidence", "Six cases"), ("priorities", "recommendation", "Priorities"),
    ("scope", "concept", "Enterprise and national"), ("saudi", "evidence", "Saudi Arabia and the Gulf"),
    ("sources", None, "Sources"),
    ("about-this-reference", None, "About this reference"),
]


# --------------------------------------------------------------------------- signature projects
# A project with its own website, introduced here on one page per language. Everything a project needs is in
# _content/_projects/<lang>/<slug>.md; the drawings are generated below and carry no wording of their own.
PROJECTS = os.path.join(CONTENT, "_projects")
PROJECT_T = {
    "en": dict(label="Signature project", kind="Project", about="About the project", visit="Visit messred.com",
               articles="Articles", frameworks="Frameworks", external="external site", steps="The five steps of Al-Misbar"),
    "ar": dict(label="مشروع معرفي", kind="مشروع", about="عن المشروع", visit="زيارة موقع messred.com",
               articles="المقالات", frameworks="الأطر", external="موقع خارجي", steps="المحطات الخمس في المسبار"),
}
# Contour lines: solid where the ground is known, dashed where it is not. The vertical line is the probe.
PROJECT_MAP = """<svg class="proj-map" viewBox="0 0 320 250" aria-hidden="true" focusable="false">
<g class="proj-map__known"><path d="M172 24C96 14 22 60 25 128C28 198 98 234 172 224"/><path d="M172 52C112 45 53 80 55 129C57 180 113 205 172 196"/><path d="M172 80C128 74 84 98 85 130C86 163 129 178 172 169"/><path d="M172 106C146 103 117 113 117 132C117 149 146 153 172 147"/></g>
<g class="proj-map__unknown"><path d="M172 24C244 32 298 72 294 130C289 188 234 219 172 224"/><path d="M172 52C224 57 265 86 262 130C258 172 218 192 172 196"/><path d="M172 80C204 83 231 101 229 131C226 157 202 166 172 169"/><path d="M172 106C188 108 200 116 199 130C197 141 187 145 172 147"/></g>
<path class="proj-map__probe" d="M172 2V118"/><path class="proj-map__tip" d="M172 117l7 10-7 10-7-10z"/>
</svg>"""


def load_projects(lang=None):
    out = []
    for code in ("en", "ar"):
        folder = os.path.join(PROJECTS, code)
        for name in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
            if name.endswith(".md"):
                p = parse(os.path.join(folder, name))
                if p["language"] != code:
                    raise ValueError("%s: language header does not match its folder" % name)
                if lang in (None, code):
                    out.append(p)
    return out


def external_link(url, text, t, cls=""):
    """A link to the project's own site: same tab, marked visibly and for screen readers."""
    return '<a%s href="%s" hreflang="ar" aria-label="%s (%s)">%s <span class="ext" aria-hidden="true">\u2197</span></a>' % (
        ' class="%s"' % cls if cls else "", esc(url), esc(text), esc(t["external"]), esc(text))


def native_name(p, key="native_name", cls="proj-native"):
    return '<span class="%s" lang="ar" dir="rtl">%s</span>' % (cls, esc(p[key])) if p.get(key) else ""


def project_feature(lang, pub):
    """The unnumbered band on the home page, one per project."""
    pt, out = PROJECT_T[lang], []
    for p in load_projects(lang):
        out.append("""<section class="home-sec home-ref home-project" aria-labelledby="project-{slug}">
  <div class="home-project__text">
    <p class="label label--bronze">{label}</p>
    <h3 id="project-{slug}">{title}</h3>
    {native}
    <p class="home-project__q">{question}</p>
    <p>{summary} {scope}</p>
    <p class="home-project__by">{by}</p>
    <p class="home-project__links"><a class="home-link" href="{href}">{about}</a> {visit}</p>
  </div>
  {drawing}
</section>""".format(slug=p["slug"], label=pt["label"], title=esc(p["title"]),
                     native='<p class="home-project__native">%s</p>' % native_name(p) if p.get("native_name") else "",
                     question=esc(p["question"]), summary=esc(p["summary"]), scope=esc(p["scope"]), by=esc(p["attribution"]),
                     href=esc(pub + p["path"]), about=pt["about"], visit=external_link(p["site_url"], pt["visit"], pt),
                     drawing=PROJECT_MAP))
    return "\n".join(out)


def project_entries(lang, pub):
    """The project section on the Ideas index, after the collections."""
    rows = "".join('<li class="entry"><a href="%s"><b>%s</b></a><p>%s</p><p>%s</p></li>' % (
        esc(pub + p["path"]), esc(p["title"]), esc(p["question"]), esc(p["summary"])) for p in load_projects(lang))
    return '<section><h2 class="label">%s</h2><ul class="entries">%s</ul></section>' % (PROJECT_T[lang]["label"], rows) if rows else ""


def project_pillars(p, pt):
    """The two pillars as one figure: assumptions pass from the map to the probe, evidence passes back."""
    def pillar(k):
        code = ' <span class="proj-code" lang="en" dir="ltr">%s</span>' % esc(p[k + "_code"]) if p.get(k + "_code") else ""
        return '<div class="proj-pillar"><p class="label label--bronze">%s</p><h3>%s %s%s</h3><p>%s</p></div>' % (
            esc(p[k + "_label"]), esc(p[k + "_name"]), native_name(p, k + "_native"), code, esc(p[k + "_text"]))
    steps = "".join("<li><b>%s</b><span>%s</span></li>" % tuple(esc(x.strip()) for x in row.split("|")) for row in p["steps"].split(";"))
    return """<div class="proj-pair">
{map}
<div class="proj-flow"><p class="proj-flow__out">{out}</p><p class="proj-flow__back">{back}</p></div>
{probe}
</div>
<p class="label label--bronze proj-steps__label" id="proj-steps">{label}</p>
<ol class="proj-steps" aria-labelledby="proj-steps">{steps}</ol>""".format(
        map=pillar("map"), probe=pillar("probe"), out=esc(p["to_probe"]), back=esc(p["to_map"]), label=esc(pt["steps"]), steps=steps)


def project_page(site, p):
    lang, t, pt = p["language"], L[p["language"]], PROJECT_T[p["language"]]
    page = p["path"] + "index.html"
    pub, root = site.rel(page, site.out), site.rel(page, ROOT)
    links = '<p class="proj-links">%s</p>' % " ".join([
        external_link(p["site_url"], pt["visit"], pt, "proj-btn"),
        external_link(p["site_url"] + "articles", pt["articles"], pt), external_link(p["site_url"] + "frameworks", pt["frameworks"], pt)])
    before, after = p["html"].replace("<p>[[links]]</p>", links).split("<p>[[pillars]]</p>")
    twin = next((x for x in load_projects(t["switch_lang"]) if x["slug"] == p["slug"]), None)
    alternates = [(lang, p["path"]), (t["switch_lang"], twin["path"]),
                  ("x-default", (p if lang == "en" else twin)["path"])] if twin else None
    gloss = ' <span class="proj-tagline__gloss">%s</span>' % esc(p["tagline_gloss"]) if p.get("tagline_gloss") else ""
    body = """<article class="read proj">
  <header class="proj__head">
    <div>
      <p class="label-row"><span><a href="{pub}{home}ideas/">{ideas}</a></span><span>·</span><span>{label}</span></p>
      <h1>{title}</h1>
      {native}
      <p class="proj__q">{question}</p>
      <p class="standfirst">{summary}</p>
      <p class="proj-tagline"><span lang="ar" dir="rtl">{tagline}</span>{gloss}</p>
    </div>
    {drawing}
  </header>
  <div class="prose">
{before}
  </div>
  {pillars}
  <div class="prose">
{after}
  </div>
  <footer class="read__foot"><p class="notice">{by}</p></footer>
</article>""".format(pub=pub, home=t["home"], ideas=t["ideas"], label=pt["label"], title=esc(p["title"]),
                     native='<p class="proj__native">%s</p>' % native_name(p) if p.get("native_name") else "",
                     question=esc(p["question"]), summary=esc(p["summary"]), tagline=esc(p["tagline"]), gloss=gloss,
                     drawing=PROJECT_MAP, before=before, pillars=project_pillars(p, pt), after=after, by=esc(p["attribution"]))
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": p["title"], "description": p["summary"],
           "url": SITE + p["path"], "inLanguage": lang, "isPartOf": website_node(lang), "author": person_node(),
           "mainEntity": {"@type": "CreativeWork", "name": "Messred & Al-Misbar", "alternateName": "المسرد والمسبار",
                          "url": p["site_url"], "inLanguage": "ar",
                          "creator": [{"@type": "Person", "name": "Ahmad Al-Shagra", "alternateName": "أحمد الشكَرة"},
                                      {"@id": PERSON_ID}]}}]
    name = " | ".join(x for x in (p["title"], p.get("native_name")) if x)
    out = shell(site, lang, page, "%s — %s" % (name, AUTHOR[lang]), p["summary"], body, "read", alternates, ld)
    site.write(page, out.replace("</head>", '<link rel="stylesheet" href="%sassets/project-page.css">\n</head>' % root, 1))


def reference_layout(page_html, lang="en", sections=REFERENCE_SECTIONS, depth="../"):
    """Wrap a long reference page in a persistent contents rail and mark each section
    as evidence, concept, recommendation or tool. The page's own content is not changed."""
    t = L[lang]
    first = '<section class="ax-band" id="%s">' % sections[0][0]
    if first not in page_html:
        raise ValueError("reference layout: first section %r not found" % sections[0][0])
    items = "".join('<li><a href="#%s">%s%s</a></li>' % (
        sid, esc(label), '<span class="ref-kind ref-kind--%s">%s</span>' % (kind, t["kinds"][kind]) if kind else "")
        for sid, kind, label in sections)
    rail = ('<div class="ref"><nav class="ref-rail" aria-label="%s"><details open><summary>%s</summary><ol>%s</ol></details></nav>'
            '<div class="ref-body">') % (t["ref_contents"], t["ref_contents"], items)
    out = page_html.replace(first, rail + first, 1)
    for sid, kind, _ in sections:
        if kind:
            out = re.sub(r'(<section class="ax-band[^"]*" id="%s">\s*<div class="wrap">)' % re.escape(sid),
                         r'\1<p class="ref-kind ref-kind--%s ref-kind--head">%s</p>' % (kind, t["kinds"][kind]), out, count=1)
    # The reference content ends with the last section inside <main>; close the layout right after it.
    end = out.rfind("</section>", 0, out.index("</main>"))
    n = 0
    if end != -1:
        out, n = out[:end + len("</section>")] + "</div></div>" + out[end + len("</section>"):], 1
    if n != 1:
        raise ValueError("reference layout: could not close the layout before </main>")
    head = '<link rel="stylesheet" href="%sassets/publication.css">\n</head>' % depth
    tail = '<script src="%sassets/publication.js" defer></script>\n</body>' % depth
    return out.replace("</head>", head, 1).replace("</body>", tail, 1)


# --------------------------------------------------------------------------- executive references (under AI Strategy)
# Long-form references that sit beside the AI Strategy page (owner's ruling, 27 Dec 2026): one Markdown
# file per reference in _content/_references/<lang>/, written to ai-strategy/<slug>/ with a contents rail.
REFERENCES = os.path.join(CONTENT, "_references")
REF_HOME = {"en": "ai-strategy/", "ar": "ar/ai-strategy/"}
REF_T = {
    "en": dict(section="AI Strategy", kind="Executive reference", method="Practitioner’s method",
               resources="Instruments to download", contents="Contents"),
    "ar": dict(section="استراتيجية الذكاء الاصطناعي", kind="مرجع تنفيذي", method="منهج ممارس",
               resources="أدوات للتنزيل", contents="المحتويات"),
}


SHOW_PENDING = False     # previews set this to show references whose front matter says 'release: pending'


def pending(piece):
    """A reference stays out of production builds until its release date is set (remove 'release: pending'
    and put the actual publication date in 'first_published')."""
    return (piece.get("release") or "").lower() == "pending"


def released_references(lang=None):
    return [r for r in load_references() if (lang is None or r["language"] == lang) and (SHOW_PENDING or not pending(r))]


def load_references():
    refs = []
    for lang in ("en", "ar"):
        folder = os.path.join(REFERENCES, lang)
        if not os.path.isdir(folder):
            continue
        for name in sorted(os.listdir(folder)):
            if name.endswith(".md"):
                p = parse(os.path.join(folder, name))
                if p["language"] != lang:
                    raise ValueError("%s: language header does not match its folder" % name)
                p["path"] = REF_HOME[lang] + p["slug"] + "/"
                refs.append(p)
    return refs


def file_size(n):
    return "%d KB" % round(n / 1024.0) if n < 1024 * 1024 else "%.1f MB" % (n / 1048576.0)


def reference_page(site, piece):
    """One executive reference: reading column, contents rail, downloadable instruments."""
    from urllib.parse import quote
    lang, t, rt = piece["language"], L[piece["language"]], REF_T[piece["language"]]
    page = piece["path"] + "index.html"
    root = site.rel(page, ROOT)
    heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', piece["html"])
    if not heads:
        raise ValueError("%s: a reference needs '##' sections" % piece["slug"])
    def short(h):
        return re.sub(r"^\d+\.\s+", "", plain(h))
    rail = "".join('<li><a href="#%s">%s</a></li>' % (i, esc(short(h))) for i, h in heads)
    toc = "".join('<li><a href="#%s">%s</a></li>' % (i, esc(plain(h))) for i, h in heads)

    items = []
    for key in ("pdf", "xlsx"):
        name = piece.get("resource_" + key)
        if not name:
            continue
        full = os.path.join(ROOT, piece["path"], name)
        if not os.path.exists(full):
            raise ValueError("%s: resource file %r is missing" % (piece["slug"], name))
        items.append('<li><a href="%s%s%s" download>%s</a><p>%s</p><span class="label"%s>%s · %s</span></li>' % (
            root, piece["path"], quote(name), esc(piece.get("resource_%s_name" % key) or name),
            esc(piece.get("resource_%s_note" % key) or ""), ' dir="ltr"' if lang == "ar" else "", esc(name), file_size(os.path.getsize(full))))
    resources = ""
    if items:
        resources = '<section class="refp-res" id="instruments" aria-labelledby="instruments-h"><h2 id="instruments-h">%s</h2><ul>%s</ul>%s</section>' % (
            rt["resources"], "".join(items),
            '<p class="refp-res__status">%s</p>' % esc(piece["resource_status"]) if piece.get("resource_status") else "")

    held = pending(piece)        # no publication date is shown or recorded until the release date is set
    by = "%s %s" % (t["first"], fmt_date(piece["first_published"], lang))
    if piece.get("updated"):
        by += " · %s %s" % (t["updated"], fmt_date(piece["updated"], lang))
    by = "" if held else '<p class="byline">%s</p>' % by
    label_row = '<p class="label-row"><span><a href="%s%s">%s</a></span><span>·</span><span>%s</span><span>·</span><span>%s</span></p>' % (
        root, REF_HOME[lang], esc(rt["section"]), esc(rt["kind"]), esc(rt["method"]))
    year = str(piece["first_published"])[:4]
    # The same reference in the other language, when it is released there (same slug in both folders).
    counterpart = dict((r["slug"], r) for r in released_references(t["switch_lang"])).get(piece["slug"])
    alternates = None
    if counterpart:
        alternates = [(lang, piece["path"]), (t["switch_lang"], counterpart["path"]),
                      ("x-default", (piece if lang == "en" else counterpart)["path"])]
        foot = ['<p class="notice">%s: <a href="%s%s" lang="%s" dir="auto">%s</a></p>' % (
            t["other_have"], root, counterpart["path"], t["switch_lang"], esc(counterpart["title"]))]
    else:
        foot = ['<p class="notice">%s <a href="%s%s">%s</a></p>' % (t["other_none"], root, REF_HOME[t["switch_lang"]], t["other_alt"])]
    if not held:
        foot.append('<p class="cite"><span class="label">%s</span> <span dir="auto">%s (%s). %s. %s</span></p>' % (
            t["cite"], AUTHOR[lang], year, esc(piece["title"]), SITE + piece["path"]))
    body = """<div class="refp"><div class="ref"><nav class="ref-rail" aria-label="{contents}"><details open><summary>{contents}</summary><ol>{rail}</ol></details></nav>
<div class="ref-body">
<article class="read">
  <header class="read__head">
    {label_row}
    <h1>{title}</h1>
    <p class="standfirst">{summary}</p>
    {by}
  </header>
  {resources}
  <details class="refp-toc"><summary>{contents}</summary><ol>{toc}</ol></details>
  <div class="prose">
<p>{lede}</p>
{html}
  </div>
  <footer class="read__foot">
{foot}
  </footer>
</article>
</div></div></div>""".format(contents=rt["contents"], rail=rail, toc=toc, label_row=label_row, title=esc(piece["title"]),
                             summary=esc(piece.get("summary") or ""), by=by, resources=resources,
                             lede=esc(piece.get("lede") or ""), html=piece["html"], foot="\n".join(foot))
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": piece["title"],
           "inLanguage": lang, "datePublished": str(piece["first_published"]),
           "dateModified": str(piece.get("updated") or piece["first_published"]),
           "author": {"@type": "Person", "name": "Mamdouh Alenezi", "url": SITE},
           "mainEntityOfPage": SITE + piece["path"], "description": piece.get("summary") or ""}]
    if held:
        del ld[0]["datePublished"], ld[0]["dateModified"]
    out = shell(site, lang, page, "%s — %s" % (piece["title"], AUTHOR[lang]), piece.get("summary"), body, "read", alternates, ld, "article")
    out = out.replace("</head>", '<link rel="stylesheet" href="%sassets/reference-page.css">\n</head>' % root, 1)
    out = out.replace("</body>", '<script src="%sassets/publication.js" defer></script>\n</body>' % root, 1)
    site.write(page, out)


def feed(site, lang, pieces):
    t = L[lang]
    mine = sorted((p for p in pieces.values() if p["language"] == lang),
                  key=lambda p: str(p.get("updated") or p["first_published"]), reverse=True)[:30]
    stamp = lambda d: "%sT00:00:00Z" % d
    entries = "".join("""
  <entry>
    <title>%s</title>
    <link href="%s"/>
    <id>%s</id>
    <published>%s</published>
    <updated>%s</updated>
    <summary>%s</summary>
  </entry>""" % (esc(p["title"]), SITE + p["path"], SITE + p["path"], stamp(p["first_published"]),
                 stamp(p.get("updated") or p["first_published"]), esc(p.get("summary") or "")) for p in mine)
    newest = stamp(mine[0].get("updated") or mine[0]["first_published"]) if mine else stamp(date.today().isoformat())
    site.write(t["home"] + "feed.xml", """<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="%s">
  <title>%s</title>
  <link href="%s%s"/>
  <link rel="self" href="%s%sfeed.xml"/>
  <id>%s%s</id>
  <updated>%s</updated>
  <author><name>Mamdouh Alenezi</name></author>%s
</feed>
""" % (lang, esc(t["brand"]), SITE, t["home"], SITE, t["home"], SITE, t["home"], newest, entries))


# --------------------------------------------------------------------------- build
def check(pieces, colls):
    """Fail the build on broken references instead of publishing them."""
    for (lang, slug), p in pieces.items():
        if p.get("collection") and p["collection"] not in colls:
            raise ValueError("%s/%s: unknown collection %r" % (lang, slug, p["collection"]))
        if p["type"] not in L[lang]["types"]:
            raise ValueError("%s/%s: unknown type %r" % (lang, slug, p["type"]))
        if p.get("evidence") and p["evidence"] not in L[lang]["evidence"]:
            raise ValueError("%s/%s: unknown evidence label %r" % (lang, slug, p["evidence"]))
        cs = p.get("counterpart_slug")
        if cs:
            other = pieces.get(("ar" if lang == "en" else "en", cs))
            if not other:
                raise ValueError("%s/%s: counterpart %r does not exist" % (lang, slug, cs))
            if other.get("counterpart_slug") != slug:
                raise ValueError("%s/%s: counterpart %r does not point back" % (lang, slug, cs))
    agenda.check(pieces, colls)


def llms(site, pieces, colls):
    """llms.txt: a plain index of the site for answer engines. Whether any engine reads it is unproven."""
    def line(p):
        return "- [%s](%s%s)%s" % (p["title"], SITE, p["path"], ": " + p["summary"] if p.get("summary") else "")
    def group(lang, kinds):
        return sorted((p for p in pieces.values() if p["language"] == lang and p["type"] in kinds),
                      key=lambda p: str(p["first_published"]), reverse=True)
    out = ["# %s (%s)" % (AUTHOR["en"], AUTHOR["ar"]), "",
           "> Personal site of Prof. Mamdouh Alenezi. Essays, leadership cases and research on AI governance, "
           "technology leadership and institutional capability, in English and Arabic.", "",
           "Author identifier: https://orcid.org/0000-0001-6852-1206", "",
           "## Main pages",
           "- [Home](%s)" % SITE, "- [About](%sabout.html)" % SITE, "- [Leadership](%sleadership.html)" % SITE,
           "- [Ideas: all essays](%sideas/)" % SITE, "- [Cases](%scases/)" % SITE,
           "- [Research: publications and briefs](%sresearch/)" % SITE, "- [AI Strategy](%sai-strategy/)" % SITE,
           "- [Publications: full searchable list](%spublications.html)" % SITE, "- [Impact](%sprojects.html)" % SITE,
           "- [Speaking](%sspeaking.html)" % SITE, "- [Executive bio](%sbio.html)" % SITE, "- [Contact](%scontact.html)" % SITE,
           "- [Arabic edition](%sar/)" % SITE, "", "## Collections"]
    refs = released_references("en")
    if refs:
        i = out.index("## Collections")
        out[i:i] = (["## Executive references"] + ["- [%s](%s%s): %s" % (r["title"], SITE, r["path"], r.get("summary") or "") for r in refs]
                    + ["- [%s](%s%s): Arabic edition." % (r["title"], SITE, r["path"]) for r in released_references("ar")] + [""])
    projects = load_projects()
    if projects:
        i = out.index("## Collections")
        out[i:i] = ["## Signature projects"] + ["- [%s](%s%s): %s %s" % (
            p["title"], SITE, p["path"], p["summary"], p["attribution"]) for p in projects] + [""]
    for c in colls.values():
        out.append("- [%s](%scollections/%s/): %s" % (c["en"]["name"], SITE, c["slug"], c["en"].get("thesis") or ""))
    for head, lang, kinds in (("Cornerstone essays", "en", ("cornerstone",)), ("Leadership cases", "en", ("case",)),
                              ("Essays and perspectives", "en", ("essay", "perspective", "executive-seat")), ("Research briefs", "en", ("brief",)),
                              ("Foresight and data insights", "en", ("foresight", "data-insight")),
                              ("Arabic essays, cases and briefs", "ar", ("cornerstone", "essay", "perspective", "executive-seat", "case", "brief", "foresight", "data-insight"))):
        rows = group(lang, kinds)
        if rows:
            out += ["", "## " + head] + [line(p) for p in rows]
    themes = load_json("research-themes.json")["themes"]
    out += ["", "## Research themes"] + ["- [%s](%sresearch/%s/)" % (th["en"]["name"], SITE, th["slug"]) for th in themes]
    out += ["- [Working papers (not peer-reviewed)](%sresearch/working-papers/)" % SITE,
            "- [Publication records with abstracts](%sresearch/publications/)" % SITE]
    out += ["", "## Arabic sections",
            "- [أفكار](%sar/ideas/)" % SITE, "- [حالات](%sar/cases/)" % SITE, "- [أبحاث](%sar/research/)" % SITE,
            "- [استراتيجية الذكاء الاصطناعي](%sar/ai-strategy/)" % SITE, "- [عن الكاتب](%sar/about/)" % SITE]
    out += ["- [%s](%sar/collections/%s/)" % (c["ar"]["name"], SITE, c["slug"]) for c in colls.values()]
    out += ["", "## Optional",
            "- [Curriculum vitae (PDF)](%smyCV.pdf)" % SITE, "- [Résumé (PDF)](%sMy_Resume.pdf)" % SITE,
            "- [السيرة الذاتية (PDF)](%smyCV-Arabic.pdf)" % SITE,
            "- [Earlier writing on Medium and LinkedIn](%smyblog/)" % SITE,
            "- [Feed, English](%sfeed.xml)" % SITE, "- [Feed, Arabic](%sar/feed.xml)" % SITE,
            "- [Sitemap](%ssitemap.xml)" % SITE]
    site.write("llms.txt", "\n".join(out) + "\n")


def build(out="_preview", samples=False, person_ld=None):
    site = Site(out)
    pieces = load_pieces(samples, drafts=bool(out) and "--drafts" in sys.argv)
    colls = {c["slug"]: c for c in load_json("collections.json")["collections"]}
    pubs = load_json("publications.json")
    cfg = load_json("site.json")
    PERSON.update(person_ld or {})
    LIVE.update(cfg.get("live") or {})
    if "--pillars" in sys.argv:          # preview the Research Agenda before it is switched on in data/site.json
        LIVE["pillars"] = True
    themes = load_json("research-themes.json")
    check(pieces, colls)
    for lang in ("en", "ar"):
        CASES[lang] = sorted((p for p in pieces.values() if p["type"] == "case" and p["language"] == lang),
                             key=lambda p: (CASE_ORDER.index(p["slug"]) if p["slug"] in CASE_ORDER else len(CASE_ORDER), p["slug"]))
    for lang in ("en", "ar"):
        if cfg[lang]["featured_collection"] not in colls:
            raise ValueError("site.json: unknown featured collection for %s" % lang)
    for c in colls.values():
        for r in (c.get("research") or {}).get("direct", []) + (c.get("research") or {}).get("background", []):
            pub_record(pubs, r)
    catalog = dict(load_external(pieces))
    catalog.update(pieces)
    for p in pieces.values():
        article(site, p, catalog, colls, pubs)
    global SHOW_PENDING
    SHOW_PENDING = SHOW_PENDING or bool(out)      # a preview build shows references that are not yet released
    for r in load_references():
        if pending(r) and not SHOW_PENDING:
            print("held back (release: pending): %s" % r["path"])
            continue
        reference_page(site, r)
    for p in load_projects():
        project_page(site, p)
    for lang in ("en", "ar"):
        for c in colls.values():
            collection(site, c, lang, catalog, pubs)
        ideas_index(site, lang, catalog, colls)
        research(site, lang, pubs, colls, themes, pieces)
        if lang == "ar":
            about_ar(site, pubs, cfg)
        if CASES.get(lang):
            cases(site, lang)
        if LIVE["subscribe"]:
            subscribe(site, lang)
        home(site, lang, catalog, colls, pubs, cfg, person_ld)
        feed(site, lang, pieces)
        search(site, lang, catalog, colls, pubs)
    llms(site, pieces, colls)
    return site.written


if __name__ == "__main__":
    written = build(out="" if "--publish" in sys.argv else "_preview", samples="--samples" in sys.argv)
    print("wrote %d pages%s" % (len(written), "" if "--publish" in sys.argv else " under _preview/"))
