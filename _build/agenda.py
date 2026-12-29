#!/usr/bin/env python3
"""The 2027 pillar layer, the evidence card and the working registries.

Additive to _build/publication.py, which calls into this module. Nothing here writes a page of
its own:

  - research_agenda(): the five editorial pillars, shown as one section on the Ideas page above
    the six collections. Texts live in data/pillars.json, written natively in each language.
    The section is built only when data/site.json has "live": {"pillars": true}, or when a
    preview is run with --pillars.
  - evidence_cards(): turns an '::: evidence' block in a Markdown piece into the evidence card.
  - check(): fails the build on an unknown pillar, a pillar that names an unknown collection,
    a manifest pillar tag that does not exist, or a malformed source registry entry.

The source registry (data/source-registry.json) is a working file. No page reads it.
"""
import html, json, os, re
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
esc = html.escape

T = {
    "en": dict(draws="Draws on", coming="In preparation", cases="Cases", evidence="Evidence", source="Source",
               caveat="Method and limits", reading="Analytical reading", sep=", "),
    "ar": dict(draws="يستند إلى", coming="قيد الإعداد", cases="حالات", evidence="دليل", source="المصدر",
               caveat="المنهج والحدود", reading="قراءة تحليلية", sep="، "),
}


def load(name):
    with open(os.path.join(ROOT, "data", name), encoding="utf-8") as f:
        return json.load(f)


# --------------------------------------------------------------------------- pillars
def pillars():
    return load("pillars.json")


def research_agenda(lang, colls, pub, home, cases_live=False):
    """The Research Agenda section for the Ideas page of one language.

    pub: relative prefix to the publication root; home: '' or 'ar/'."""
    data, t = pillars(), T[lang]
    rows = []
    for p in data["pillars"]:
        links = ['<a href="%s%scollections/%s/">%s</a>' % (pub, home, slug, esc(colls[slug][lang]["name"]))
                 for slug in p["collections"]]
        if p.get("cases") and cases_live:
            links.append('<a href="%s%scases/">%s</a>' % (pub, home, t["cases"]))
        rows.append(
            '<li class="entry" id="pillar-{slug}"><b>{name}</b>'
            '<p class="agenda__q">{question}</p><p>{summary}</p>'
            '<p class="agenda__meta"><span class="label">{draws}</span> {links}</p>'
            '<p class="agenda__meta"><span class="label">{coming}</span> {next}</p></li>'.format(
                slug=p["slug"], name=esc(p[lang]["name"]), question=esc(p[lang]["question"]),
                summary=esc(p[lang]["summary"]), draws=t["draws"], links=t["sep"].join(links),
                coming=t["coming"], next=esc(p[lang]["coming"])))
    return ('<section id="research-agenda" class="agenda"><h2 class="label">%s</h2><p class="agenda__lede">%s</p>'
            '<ol class="entries entries--path">%s</ol></section>' % (
                esc(data[lang]["title"]), esc(data[lang]["lede"]), "".join(rows)))


# --------------------------------------------------------------------------- evidence card
EVIDENCE_BLOCK = re.compile(r"^::: *evidence *\n(.*?)\n::: *$", re.S | re.M)
EVIDENCE_REQUIRED = ("figure", "measures", "source", "year", "caveat")
EVIDENCE_FIELDS = EVIDENCE_REQUIRED + ("url", "reading")


def evidence_card(fields, lang):
    """One figure with what it measures, where it comes from, what it cannot show, and a reading kept apart."""
    t = T[lang]
    missing = [k for k in EVIDENCE_REQUIRED if not fields.get(k)]
    if missing:
        raise ValueError("evidence card needs %s" % ", ".join(missing))
    unknown = [k for k in fields if k not in EVIDENCE_FIELDS]
    if unknown:
        raise ValueError("evidence card has unknown field(s): %s" % ", ".join(unknown))
    if not re.fullmatch(r"(19|20)\d\d(\s*[-–]\s*(19|20)?\d\d)?", fields["year"]):
        raise ValueError("evidence card year %r is not a year or a range of years" % fields["year"])
    src = esc(fields["source"])
    if fields.get("url"):
        if not fields["url"].startswith(("https://", "http://")):
            raise ValueError("evidence card url %r is not a web address" % fields["url"])
        src = '<a href="%s">%s</a>' % (esc(fields["url"]), src)
    rows = ['<dt>%s</dt><dd>%s%s<span dir="ltr">%s</span></dd>' % (t["source"], src, t["sep"], esc(fields["year"])),
            "<dt>%s</dt><dd>%s</dd>" % (t["caveat"], esc(fields["caveat"]))]
    if fields.get("reading"):
        rows.append('<dt>%s</dt><dd class="evidence-card__reading">%s</dd>' % (t["reading"], esc(fields["reading"])))
    return ('<aside class="evidence-card" aria-label="%s">\n<p class="label">%s</p>\n'
            '<p class="evidence-card__figure" dir="ltr">%s</p>\n<p class="evidence-card__measures">%s</p>\n'
            "<dl>%s</dl>\n</aside>" % (t["evidence"], t["evidence"], esc(fields["figure"]), esc(fields["measures"]),
                                       "".join(rows)))


def evidence_cards(text, lang):
    """Replace every '::: evidence' block in a Markdown body with its card.

    A block is a run of 'key: value' lines between a line '::: evidence' and a line ':::'."""
    def one(m):
        fields = {}
        for line in m.group(1).splitlines():
            if not line.strip():
                continue
            if ":" not in line:
                raise ValueError("evidence card line %r is not 'key: value'" % line)
            k, v = line.split(":", 1)
            fields[k.strip().lower()] = v.strip()
        return "\n" + evidence_card(fields, lang) + "\n"
    return EVIDENCE_BLOCK.sub(one, text)


# --------------------------------------------------------------------------- source registry
SOURCE_FIELDS = ("id", "source", "title", "url", "domain", "publication_type", "frequency", "reliability",
                 "geographic_scope", "indicators", "last_verified", "notes")
PUBLICATION_TYPES = ("report", "dataset", "survey", "research-paper", "official-statistics", "standard", "policy-document")
# The source hierarchy of the roadmap, strongest first.
RELIABILITY = ("official-statistics", "peer-reviewed", "international-organization", "institutional-case",
               "industry-report", "expert-commentary")
FREQUENCIES = ("continuous", "monthly", "quarterly", "annual", "biennial", "occasional", "one-off")


def check_registry(registry, pillar_slugs):
    seen = set()
    for i, s in enumerate(registry["sources"]):
        where = "source-registry.json entry %d (%s)" % (i + 1, s.get("id"))
        missing = [k for k in SOURCE_FIELDS if k not in s]
        extra = [k for k in s if k not in SOURCE_FIELDS]
        if missing or extra:
            raise ValueError("%s: missing %s; unknown %s" % (where, missing, extra))
        if not s["id"] or s["id"] in seen:
            raise ValueError("%s: id is empty or repeated" % where)
        seen.add(s["id"])
        for k in ("source", "title", "geographic_scope"):
            if not s[k]:
                raise ValueError("%s: '%s' is empty" % (where, k))
        if not s["domain"] or any(d not in pillar_slugs for d in s["domain"]):
            raise ValueError("%s: domain must name one or more pillars" % where)
        if s["publication_type"] not in PUBLICATION_TYPES:
            raise ValueError("%s: unknown publication_type %r" % (where, s["publication_type"]))
        if s["reliability"] not in RELIABILITY:
            raise ValueError("%s: unknown reliability %r" % (where, s["reliability"]))
        if s["frequency"] not in FREQUENCIES:
            raise ValueError("%s: unknown frequency %r" % (where, s["frequency"]))
        if not isinstance(s["indicators"], list):
            raise ValueError("%s: indicators must be a list" % where)
        if s["last_verified"] is None:
            continue                      # listed, not yet opened and checked
        datetime.strptime(s["last_verified"], "%Y-%m-%d")
        if not (s["url"] or "").startswith("https://"):
            raise ValueError("%s: a verified source needs its https address" % where)


# --------------------------------------------------------------------------- checks
_TAGS = None


def pillar_links(piece, pub, home):
    """One line linking an article to its pillar section on the Ideas page. Empty when the piece has no pillar."""
    global _TAGS
    if _TAGS is None:
        _TAGS = {(it.get("language"), it.get("slug")): it.get("pillars") or [] for it in load("manifest.json")["items"]}
    lang = piece["language"]
    tags = piece.get("pillars") or _TAGS.get((lang, piece["slug"])) or []
    data = pillars()
    names = {p["slug"]: p[lang]["name"] for p in data["pillars"]}
    links = ['<a href="%s%sideas/#pillar-%s">%s</a>' % (pub, home, tag, html.escape(names[tag])) for tag in tags if tag in names]
    if not links:
        return ""
    return '<p class="agenda__ref">%s: %s</p>' % (html.escape(data[lang]["title"]), (" · ").join(links))


def check(pieces, colls):
    data = pillars()
    slugs = [p["slug"] for p in data["pillars"]]
    if len(slugs) != len(set(slugs)):
        raise ValueError("pillars.json: a pillar slug is repeated")
    for lang in ("en", "ar"):
        for k in ("title", "lede"):
            if not data[lang].get(k):
                raise ValueError("pillars.json: %s.%s is empty" % (lang, k))
    for p in data["pillars"]:
        for c in p["collections"]:
            if c not in colls:
                raise ValueError("pillars.json: pillar %s names unknown collection %r" % (p["slug"], c))
        for lang in ("en", "ar"):
            for k in ("name", "question", "summary", "coming"):
                if not p[lang].get(k):
                    raise ValueError("pillars.json: pillar %s has no %s.%s" % (p["slug"], lang, k))
    for it in load("manifest.json")["items"]:
        for tag in it.get("pillars") or []:
            if tag not in slugs:
                raise ValueError("manifest.json item %s: unknown pillar %r" % (it["id"], tag))
    for (lang, slug), p in pieces.items():
        for tag in p.get("pillars") or []:
            if tag not in slugs:
                raise ValueError("%s/%s: unknown pillar %r" % (lang, slug, tag))
    check_registry(load("source-registry.json"), slugs)
    check_indicators(load("indicator-record.json"), slugs)


INDICATOR_FIELDS = ("id", "name", "pillar", "cycle", "cycle_window", "what_it_measures", "definition_and_scope",
                    "measurement_approach", "potential_sources", "source", "source_url", "publication_date",
                    "period_covered", "value", "geographic_coverage", "update_frequency", "limitations", "status",
                    "last_reviewed", "last_verified", "interpretation")
VERIFIED_FIELDS = ("source", "source_url", "publication_date", "period_covered", "last_verified", "interpretation")


def check_indicators(record, pillar_slugs):
    """Three indicators per pillar. A candidate carries no value; nothing is verified with a field missing."""
    seen, per = set(), {}
    for i, r in enumerate(record["indicators"]):
        where = "indicator-record.json entry %d (%s)" % (i + 1, r.get("id"))
        missing = [k for k in INDICATOR_FIELDS if k not in r]
        extra = [k for k in r if k not in INDICATOR_FIELDS]
        if missing or extra:
            raise ValueError("%s: missing %s; unknown %s" % (where, missing, extra))
        if not r["id"] or r["id"] in seen:
            raise ValueError("%s: id is empty or repeated" % where)
        seen.add(r["id"])
        if r["pillar"] not in pillar_slugs:
            raise ValueError("%s: unknown pillar %r" % (where, r["pillar"]))
        per[r["pillar"]] = per.get(r["pillar"], 0) + 1
        if r["status"] not in record["statuses"]:
            raise ValueError("%s: unknown status %r" % (where, r["status"]))
        if r["update_frequency"] not in FREQUENCIES:
            raise ValueError("%s: unknown update_frequency %r" % (where, r["update_frequency"]))
        for k in ("name", "what_it_measures", "definition_and_scope", "measurement_approach", "potential_sources",
                  "geographic_coverage", "limitations", "last_reviewed"):
            if not r[k]:
                raise ValueError("%s: '%s' is empty" % (where, k))
        if r["status"] == "Candidate" and r["value"] is not None:
            raise ValueError("%s: a candidate carries no value" % where)
        if r["status"] != "Candidate":
            empty = [k for k in VERIFIED_FIELDS if not r[k]]
            if empty:
                raise ValueError("%s: status %s with empty %s" % (where, r["status"], empty))
    wrong = {p: n for p, n in per.items() if n > 3}
    if wrong:
        raise ValueError("indicator-record.json: more than three indicators for %s" % wrong)
