"""Arabic edition of the AI Strategy executive reference: /ar/ai-strategy/

Written in Arabic, not generated from the English page. The Arabic text lives in
data/ai-strategy-ar.json; links, percentages, dates and categories are taken from
data/ai-strategy.json by position, so a figure or a source is only ever stated once.
assets/ai-strategy.js reads its Arabic labels from window.AISX_T, set inline below.

To update: edit both data files together, bump CHECKED, rebuild.
"""
import html, json, os, re

import ai_strategy as EN
import arabic

h, ext, tablist, panel_attrs, chips = EN.h, EN.ext, EN.tablist, EN.panel_attrs, EN.chips

SLUG = "ar/ai-strategy/index.html"
PATH = "ar/ai-strategy/"
EN_PATH = "ai-strategy/"
PUBLISHED = "2026-12-21"          # the Arabic edition's own first publication date
CHECKED = "نوفمبر 2026"           # when the evidence was last checked (same check as the English page)
EDITION = "ديسمبر 2026"
OG_IMAGE = "images/ai-strategy-card-ar.png"   # the Arabic share card, composed right to left

TITLE = "استراتيجية الذكاء الاصطناعي: الأدلة والأطر والأدوات العملية — أ.د. ممدوح العنزي"
HEADLINE = "استراتيجية الذكاء الاصطناعي بالأدلة: مرجع تنفيذي"
DESCRIPTION = ("مرجع تنفيذي بالعربية في استراتيجية الذكاء الاصطناعي مبني على الأدلة: ما تقوله الأبحاث، "
               "ومقارنة تسعة أطر، وأدوات عملية لترتيب الأولويات ودراسة الجدوى والحوكمة.")
KEYWORDS = ["استراتيجية الذكاء الاصطناعي", "حوكمة الذكاء الاصطناعي", "التحول بالذكاء الاصطناعي",
            "نضج الذكاء الاصطناعي", "ترتيب أولويات حالات الاستخدام", "دراسة جدوى الذكاء الاصطناعي",
            "الذكاء الاصطناعي الوكيلي", "قانون الذكاء الاصطناعي الأوروبي", "ISO/IEC 42001", "NIST AI RMF",
            "الاستراتيجية الوطنية للذكاء الاصطناعي"]

TOC = [("evidence", "الأدلة"), ("terms", "أربعة مصطلحات"), ("frameworks", "الأطر"),
       ("system", "منظومة الاستراتيجية"), ("tools", "الأدوات"), ("roadmap", "خارطة الطريق"),
       ("cases", "الحالات"), ("priorities", "الأولويات"), ("saudi", "السعودية والخليج"), ("sources", "المصادر")]

# Rail of the reference layout: (section id, kind, label). Kinds match the English page.
SECTIONS = [
    ("evidence", "evidence", "ماذا تقول الأبحاث"), ("terms", "concept", "أربعة مصطلحات"),
    ("frameworks", "concept", "الأطر"), ("system", "concept", "اثنا عشر قراراً"),
    ("tools", "tool", "الأدوات العملية"), ("roadmap", "recommendation", "خارطة الطريق"),
    ("cases", "evidence", "ست حالات"), ("priorities", "recommendation", "الأولويات"),
    ("scope", "concept", "المؤسسة والدولة"), ("saudi", "evidence", "السعودية والخليج"),
    ("sources", None, "المصادر"),
    ("about-this-reference", None, "عن هذا المرجع"),
]

EV_THEMES = [("all", "الكل"), ("value", "القيمة المتحققة"), ("failure", "الإخفاق والتخلّي"),
             ("scaling", "التوسّع"), ("agents", "الوكلاء"), ("adoption", "الانتشار والتكلفة")]

TOOLS = [("t-assess", "فحص النضج"), ("t-prior", "ترتيب حالات الاستخدام"), ("t-case", "دراسة الجدوى"),
         ("t-source", "بناء أم شراء أم شراكة"), ("t-govern", "الحوكمة"), ("t-decide", "قرارات مجلس الإدارة"),
         ("t-canvas", "لوحة الاستراتيجية")]

# Arabic essays on this site offered as further reading: slugs under _content/ar/.
RELATED = ["ai-adoption-to-value", "ai-is-not-an-advantage", "trusting-an-agent-with-authority"]

MONTHS = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر",
          "نوفمبر", "ديسمبر"]

# Labels and messages for assets/ai-strategy.js (window.AISX_T).
JS_TEXT = {
    "ns": "aisx-ar:",
    "next": "التالي",
    "radar": "مخطط راداري للتقييمات الاثني عشر، مرقّمة بترتيب ورودها",
    "bands": ["تجريب: نشاط بلا وجهة مشتركة. ابدؤوا بتحديد الملكية والطموح.",
              "تجارب أولية: القدرات موجودة في جيوب متفرقة. والعمل الآن اختيار ما يُعمَّم.",
              "توسّع: الأسس قائمة. ركّزوا على إعادة تصميم مسارات العمل وعلى إعادة الاستخدام.",
              "تشغيل مؤسسي: الذكاء الاصطناعي جزء من طريقة عمل المؤسسة. احذروا التراجع وواصلوا القياس."],
    "crit": ["المواءمة الاستراتيجية", "القيمة المالية أو العامة", "الجدوى التقنية", "جاهزية البيانات",
             "بساطة التنفيذ", "جاهزية التبنّي", "انخفاض المخاطر"],
    "prior": {"useCase": "حالة الاستخدام", "score": "الدرجة", "remove": "حذف", "weight": "الوزن",
              "weightFor": "وزن معيار ", "name": "اسم حالة الاستخدام", "caption": "ترتيب أولويات حالات الاستخدام",
              "total": "مجموع الأوزان ", "norm": ". الدرجات تُحتسب نسبياً، فلا يلزم أن يكون المجموع 100.",
              "hold": "تعليق: عالجوا البيانات أو المخاطر أولاً", "fund": "موّلوها الآن",
              "develop": "طوّروا دراسة الجدوى", "park": "أجّلوها",
              "empty": "لا حالات استخدام بعد. أضيفوا واحدة لبدء الترتيب.", "fresh": "حالة استخدام جديدة",
              "gate": "البوابة", "holdShort": "تعليق",
              "examples": ["مساعد خدمة العملاء", "الصيانة التنبؤية", "وكيل المعرفة المؤسسية",
                           "قرارات ائتمانية مستقلة"]},
    "bc": {"rows": ["البناء والتنفيذ", "التشغيل: البنية التحتية والنماذج والدعم", "التغيير والتدريب",
                    "المنافع الإجمالية"],
           "caption": "مدخلات دراسة الجدوى", "thousands": "بالآلاف", "year": "السنة ", "yearLow": "السنة ",
           "net": "القيمة الصافية بعد التحقق",
           "kpis": ["القيمة الصافية لثلاث سنوات", "العائد على الاستثمار", "صافي القيمة الحالية", "فترة الاسترداد"],
           "beyond": "بعد السنة الثالثة", "chart": "القيمة الصافية بحسب السنة: "},
    "src": {"q": [["هل تميّزكم هذه القدرة عن المنافسين أو النظراء؟",
                   ["هي من صميم تميّزنا", "مهمة، لكنها متاحة لغيرنا أيضاً", "سلعة شائعة"]],
                  ["هل في السوق منتجات ناضجة؟", ["نعم، عدة منتجات", "ناشئة ولم تثبت بعد", "لا"]],
                  ["هل لديكم من يبنيها ويشغّلها؟", ["نعم، فريق قوي", "جزئياً", "قلة قليلة"]],
                  ["هل تعتمد على بيانات خاصة أو حساسة؟", ["اعتماداً كبيراً", "إلى حدٍّ ما", "لا"]],
                  ["كم نموذجاً ومورّداً ونظاماً يجب أن تشملها؟", ["واحداً", "بضعة", "كثيراً"]]],
            "opt": {"build": ["البناء", "طوّروها داخلياً. يسوَّغ ذلك حين تكون القدرة مصدر ميزة، وحين تستطيعون توفير كوادرها وتشغيلها سنوات، لا تسليمها مرة واحدة."],
                    "buy": ["الشراء", "اعتمدوا منتجاً جاهزاً. هو أسرع طريق إلى القيمة في القدرات الشائعة. فاوضوا على ملكية البيانات وشروط الخروج وحماية السعر قبل التوقيع."],
                    "partner": ["الشراكة", "طوّروها مع جهة متخصصة. الجؤوا إليها لاكتساب خبرة أو وصول ينقصكم، مع خطة صريحة لنقل القدرة إلى الداخل."],
                    "orch": ["التنسيق التشغيلي", "اجمعوا عدة مزوّدين خلف طبقة تكامل وتحكم تملكونها. البنية والتقييم والحوكمة لكم، والمكوّنات قابلة للاستبدال."]},
            "answer": "أجيبوا عن الأسئلة الخمسة", "of": " من ", "answered": " أُجيب عنها.",
            "start": "الموقف المبدئي", "close": ["النتيجة متقاربة مع خيار <b>", "</b>. احسبوا كلفة الخيارين."],
            "test": "اختبروه بـ",
            "tests": ["التكلفة الإجمالية للملكية على ثلاث سنوات", "المدة حتى أول استخدام في الإنتاج",
                      "ملكية البيانات وقابلية نقلها", "الاعتماد على مورّد واحد", "المتطلبات الأمنية والتنظيمية"]},
    "gov": {"caption": "صلاحيات القرار", "decision": "القرار", "owner": "المالك المسمّى", "ph": "الدور أو الاسم",
            "of": " من ", "inPlace": " ضوابط مطبّقة.",
            "notYet": " لا ينبغي أن يتصرف الوكلاء باستقلالية في بيئة الإنتاج قبل اكتمال السبعة.",
            "keep": " واصلوا اختبارها."},
    "govQ": ["من يعتمد حالة استخدام جديدة للذكاء الاصطناعي؟", "من يملك نتيجة العمل؟", "من المسؤول عن البيانات؟",
             "من يتحقق من النماذج والمخرجات؟", "من يقبل المخاطر المتبقية؟", "من يراقب الأنظمة العاملة؟",
             "من يملك تعليق نظام أو إيقافه نهائياً؟"],
    "agent": [["هوية الوكيل", "لكل وكيل هويته وبيانات اعتماده، منفصلة عن أي شخص."],
              ["صلاحيات أدوات محددة النطاق", "لا يصل الوكيل إلا إلى الأدوات والبيانات التي تتطلبها مهمته."],
              ["التصريح بالإجراءات", "فئات محددة من الإجراءات لا تُنفَّذ إلا بعد اعتماد."],
              ["نقاط اعتماد بشرية", "يوقّع إنسان على الخطوات التي لا رجعة فيها أو ذات الأثر الكبير."],
              ["حدود المعاملات", "سقوف صارمة للقيمة والحجم والتكرار."],
              ["سجل التدقيق", "كل إجراء ومُدخل وقرار يُسجَّل ويُنسب إلى صاحبه."],
              ["الإيقاف الطارئ", "شخص مسمّى يستطيع إيقاف الوكيل فوراً، وقد جُرّب الإيقاف فعلاً."]],
    "decT": {"settled": " من 10 محسومة.", "ready": " جاهزون لقرار الاستثمار.",
             "wait": " لا تعتمدوا البرنامج قبل أن يتوافر مالك يُسأل، ومحفظة مرتّبة الأولويات، ونموذج استثمار، ونتائج قابلة للقياس."},
    "dec": [["الطموح الاستراتيجي", "هل نحسّن القائم، أم نتحوّل، أم ننشئ أعمالاً جديدة؟"],
            ["ملكية القيمة", "أيّ التنفيذيين يملك المنافع المتوقعة؟"],
            ["خيارات المحفظة", "أيّ عشر إلى عشرين حالة استخدام تنال الاستثمار أولاً؟"],
            ["نموذج التشغيل", "من يبني الذكاء الاصطناعي ويملكه ويشغّله؟"],
            ["أساس البيانات", "هل لدينا البيانات التي تحتاج إليها حالات الاستخدام ذات الأولوية؟"],
            ["استراتيجية التقنية", "ما الذي نبنيه، وما الذي نشتريه، وفيمَ نعقد الشراكات؟"],
            ["الحوكمة", "ما الذي يجوز للذكاء الاصطناعي أن يقرره منفرداً، وما الذي لا يجوز؟"],
            ["القوى العاملة", "كيف ستتغير الوظائف والأدوار والمهارات؟"],
            ["الاستثمار", "ما إجمالي الالتزام لثلاث سنوات؟"],
            ["الأداء", "كيف سيعرف مجلس الإدارة أن الذكاء الاصطناعي يحقق قيمة؟"]],
    "cvT": {"empty": "(فارغة)", "copied": "تم النسخ",
            "blocked": "النسخ محجوب في هذا المتصفح. حدّدوا النص وانسخوه يدوياً.", "cleared": "مُسحت اللوحة"},
    "cv": [["الطموح", "إلى أين يأخذنا الذكاء الاصطناعي في ثلاث سنوات"], ["مكامن القيمة", "المشكلات التي تستحق الحل"],
           ["كيف نتميّز", "ما يصعب على غيرنا تقليده"], ["الآن: حتى 6 أشهر", "مخاطر منخفضة وقيمة مثبتة"],
           ["التالي: من 6 إلى 18 شهراً", "إعادة تصميم مسارات العمل"],
           ["لاحقاً: من 18 إلى 36 شهراً", "منتجات ونماذج جديدة"], ["البيانات", "ما نحتاج إليه ومن يملكه"],
           ["الناس", "المهارات والأدوار والقيادة"], ["التقنية", "بناء، شراء، شراكة"],
           ["الحوكمة", "من يقرر وكيف نضبط"], ["المخاطر", "ما الذي قد يتعثر"],
           ["المقاييس", "كيف سيعرف مجلس الإدارة"]],
}


def date_ar(iso):
    y, m, d = (int(x) for x in iso.split("-"))
    return "%d %s %d" % (d, MONTHS[m - 1], y)


def en_title(url, text):
    """A source cited by its original English title."""
    return '<a href="%s" target="_blank" rel="noopener" lang="en" dir="ltr">%s</a>' % (
        html.escape(url, quote=True), h(text))


def pair(en, ar, name):
    if len(en) != len(ar):
        raise ValueError("ai-strategy-ar.json: %s has %d entries, the English data has %d" % (name, len(ar), len(en)))
    return list(zip(en, ar))


def related_cards(B):
    out = []
    for slug in RELATED:
        with open(os.path.join(B.ROOT, "_content", "ar", slug + ".md"), encoding="utf-8") as fh:
            head = fh.read().split("---")[1]
        meta = dict(l.split(":", 1) for l in head.strip().splitlines() if ":" in l)
        out.append('<a class="card" href="ar/ideas/{s}/"><span class="card__num">{d}</span>'
                   '<h3>{t}</h3><span class="card__link">اقرأ المقال {a}</span></a>'.format(
                       s=slug, d=date_ar(meta["first_published"].strip()), t=html.escape(meta["title"].strip()),
                       a=B.ICONS["arrow"]))
    return "".join(out)


def build(B):
    def load(name):
        with open(os.path.join(B.ROOT, "data", name), encoding="utf-8") as fh:
            return json.load(fh)
    E, A = load("ai-strategy.json"), load("ai-strategy-ar.json")
    url = B.SITE + PATH
    arrow = B.ICONS["arrow"]
    # ---- executive references that sit beside this page (_content/_references/ar, built by publication.py) ----
    import publication
    exec_refs = ""
    refs = publication.released_references("ar")
    if refs:
        exec_refs = '<h3 class="ax-related-h">مراجع تنفيذية</h3>\n    <div class="grid grid--3">%s</div>\n    ' % "".join(
            '<a class="card" href="{u}"><span class="card__num">مرجع تنفيذي</span>'
            '<h3>{t}</h3><span class="card__link">اقرأ المرجع {a}</span></a>'.format(
                u=html.escape(r["path"]), t=html.escape(r["title"]), a=arrow) for r in refs)

    gap = "".join(
        '<div class="ax-gap__row"><div class="ax-gap__lab"><span>{l}</span><b dir="ltr">{a}{p}%</b></div>'
        '<div class="ax-gap__track"><div class="ax-gap__fill" style="width:{p}%"></div></div></div>'.format(
            l=h(a), a="~" if e["approx"] else "", p=e["pct"]) for e, a in pair(E["gap"], A["gap"], "gap"))

    evidence = "".join(
        '<article class="card ax-ev" data-k="{t}"><p class="ax-num">{n}</p><p class="ax-what">{w}</p>'
        '<p class="ax-src">{s}</p><details><summary>كيف يُقرأ هذا الرقم</summary>'
        '<p><b>المنهجية.</b> {m}</p><p><b>تحفّظ.</b> {c}</p></details></article>'.format(
            t=e["theme"], n=h(a["figure"]), w=h(a["finding"]), s=ext(e["url"], a["source"]),
            m=h(a["method"]), c=h(a["caveat"])) for e, a in pair(E["evidence"], A["evidence"], "evidence"))

    labels = A["term_labels"]
    terms = "".join(
        '<article {at}><div><h3>{t}</h3><p class="ax-q">{q}</p></div><dl class="ax-kv">{kv}</dl></article>'.format(
            at=panel_attrs("term", i, "ax-term"), t=h(a["term"]), q=h(a["question"]),
            kv="".join("<dt>%s</dt><dd>%s</dd>" % (h(k), h(v)) for k, v in zip(labels, a["facts"])))
        for i, (e, a) in enumerate(pair(E["terms"], A["terms"], "terms")))

    fws = pair(E["frameworks"], A["frameworks"], "frameworks")
    fw_tabs = tablist("fw", ["%s<small>%s</small>" % (h(a["name"]), h(a["question"])) for _, a in fws],
                      "الأطر", "ax-fw__list", vertical=True)
    frameworks = "".join(
        '<article {at}><h3>{n}</h3><p class="ax-fw__k">{k}</p><p>{d}</p><ol>{l}</ol><p>{x}</p>'
        '<div class="ax-two"><div><h4>يصلح لـ</h4>{use}</div><div><h4>حدوده</h4>{lim}</div></div>'
        '<p class="ax-note ax-fw__src">{src}</p></article>'.format(
            at=panel_attrs("fw", i, "ax-fw__panel"), n=h(a["name"]), k=h(a["question"]), d=h(a["summary"]),
            l="".join("<li>%s</li>" % h(x) for x in a["elements"]), x=h(a["detail"]), use=h(a["use"]),
            lim=h(a["limit"]),
            src=" و".join(ext(u, s) for (_, u), s in pair(e["sources"], a["sources"], "framework sources")))
        for i, (e, a) in enumerate(fws))

    D = A["dimensions"]
    pair(E["dimensions"], D, "dimensions")
    dim_tabs = '<div class="ax-dims" role="tablist" aria-label="الأبعاد الاثنا عشر" data-tabs id="dims">%s</div>' % "".join(
        '<button type="button" role="tab" id="dim-tab-{i}" aria-controls="dim-{i}" aria-selected="{s}" '
        'tabindex="{t}" data-name="{n}">{n}<span>{sc}</span></button>'.format(
            i=i, n=html.escape(d["name"]), sc=h(d["scope"]), s="true" if i == 0 else "false",
            t=0 if i == 0 else -1) for i, d in enumerate(D))
    dims = "".join(
        '<article {at}><h3>{n}</h3><div><h4>القرار</h4><p>{d}</p></div>'
        '<div><h4>ما ينبغي أن ينتج عنه</h4><p>{p}</p></div><div><h4>كيف يخفق</h4><p>{f}</p></div></article>'.format(
            at=panel_attrs("dim", i, "ax-dim"), n=h(d["name"]), d=h(d["decision"]), p=h(d["produces"]),
            f=h(d["fails"])) for i, d in enumerate(D))

    tool_tabs = '<div class="ax-tabs" role="tablist" aria-label="الأدوات" data-tabs>%s</div>' % "".join(
        '<button type="button" role="tab" id="{k}-tab" aria-controls="{k}" aria-selected="{s}" tabindex="{t}">{l}</button>'.format(
            k=k, l=l, s="true" if i == 0 else "false", t=0 if i == 0 else -1) for i, (k, l) in enumerate(TOOLS))
    eu = "".join('<li><time datetime="%s">%s</time>%s</li>' % (e["date"], a["label"], h(a["text"]))
                 for e, a in pair(E["eu_timeline"], A["eu_timeline"], "eu_timeline"))
    kpi = "".join('<tr><th scope="row">%s</th><td>%s</td><td>%s</td></tr>' % (
        h(k["dimension"]), h(k["measure"]), h(k["not"])) for _, k in pair(E["scorecard"], A["scorecard"], "scorecard"))

    R = [a for _, a in pair(E["roadmap"], A["roadmap"], "roadmap")]
    ph_tabs = tablist("phase", ["%d. %s<small>%s</small>" % (i + 1, h(p["phase"]), h(p["months"]))
                                for i, p in enumerate(R)], "مراحل خارطة الطريق", "ax-phases")
    phases = "".join(
        '<article {at}><div><h3>{n}. {p} <small>{m}</small></h3><ul>{s}</ul></div>'
        '<dl class="ax-kv"><dt>المُخرَج</dt><dd>{d}</dd><dt>بوابة العبور</dt><dd>{g}</dd></dl></article>'.format(
            at=panel_attrs("phase", i, "ax-phase"), n=i + 1, p=h(p["phase"]), m=h(p["months"]),
            s="".join("<li>%s</li>" % h(x) for x in p["steps"]), d=h(p["deliverable"]), g=h(p["gate"]))
        for i, p in enumerate(R))

    cases = "".join(
        '<article class="ax-case" data-k="{k}"><span class="ax-tag {c}">{tag}</span><h3>{n}</h3><p>{s}</p>'
        '<p class="ax-lesson"><b>الدرس.</b> {l}</p><p class="ax-src">{src}</p></article>'.format(
            k=e["kind"], c="good" if e["kind"] == "scaled" else "caution", tag=h(a["tag"]), n=h(a["name"]),
            s=h(a["story"]), l=h(a["lesson"]), src=ext(e["url"], a["source"]))
        for e, a in pair(E["cases"], A["cases"], "cases"))
    priorities = "".join("<li><div><h3>%s</h3><p>%s</p></div></li>" % (h(p["title"]), h(p["text"]))
                         for _, p in pair(E["priorities"], A["priorities"], "priorities"))
    scope = "".join('<tr><th scope="row">%s</th><td>%s</td><td>%s</td></tr>' % (
        h(r["row"]), h(r["enterprise"]), h(r["national"])) for _, r in pair(E["scope"], A["scope"], "scope"))
    types = A["source_types"]
    if set(types) != set(E["source_types"]):
        raise ValueError("ai-strategy-ar.json: source_types do not match the English data")
    sources = "".join(
        '<li data-k="{k}"><span><span class="ax-tag">{t}</span></span><div><b>{p}</b> {a}<p>{n}</p></div></li>'.format(
            k=e["type"], t=types[e["type"]], p=h(a["publisher"]), a=en_title(e["url"], e["title"]), n=h(a["note"]))
        for e, a in pair(E["sources"], A["sources"], "sources"))

    toc = "".join('<li><a href="#%s">%s</a></li>' % (k, l) for k, l in TOC)

    body = """
<div class="aisx">
<section class="ax-hero" id="top">
  <div class="wrap">
    <div>
      <p class="crumbs"><a href="ar/">الرئيسية</a> / استراتيجية الذكاء الاصطناعي</p>
      <h1><span class="ax-kicker">استراتيجية الذكاء الاصطناعي · مرجع تنفيذي مبني على الأدلة</span>معظم المؤسسات تستخدم الذكاء الاصطناعي، لكن القليل منها يستطيع إثبات القيمة التي حققتها منه.</h1>
      <p class="ax-sub">مرجع تنفيذي لبناء استراتيجية الذكاء الاصطناعي وتقييمها وإدارتها. يستعرض نتائج الأبحاث، ويوضح الأطر الأكثر جدوى للاستخدام، ويقدم أدوات عملية لدعم القرارات الاستراتيجية والتنفيذية.</p>
      <div class="btn-row">
        <a class="btn btn--solid" href="#evidence">اطّلعوا على الأدلة</a>
        <a class="btn btn--ghost" href="#tools">افتحوا الأدوات</a>
      </div>
      <p class="ax-byline">بقلم <a href="ar/about/" rel="author">أ.د. ممدوح العنزي</a> · النسخة العربية: <time datetime="{published}">{edition}</time> · روجعت الأدلة في {checked}</p>
    </div>
    <figure class="ax-gap" aria-label="مخطط: الفجوة بين استخدام الذكاء الاصطناعي والقيمة المتحققة منه">
      {gap}
      <figcaption>نسبة المشاركين في استطلاع ماكنزي العالمي عن حالة الذكاء الاصطناعي، 2026 (1,719 مشاركاً). الفئات متداخلة، وليست إحداها جزءاً من الأخرى. <a href="https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai" target="_blank" rel="noopener">المصدر</a></figcaption>
    </figure>
  </div>
</section>

<nav class="ax-toc" aria-label="في هذه الصفحة">
  <div class="wrap"><ul id="ax-toc">{toc}</ul></div>
  <div class="ax-progress" id="ax-progress"></div>
</nav>

<section class="ax-band" id="evidence">
  <div class="wrap">
    <h2>ماذا تقول الأبحاث عن استراتيجية الذكاء الاصطناعي</h2>
    <p class="ax-lede">يرتبط كل رقم هنا بمصدره الأصلي، مع توضيح منهجية احتسابه. وتقيس الاستطلاعات ما يفيد به القادة، فيما تختلف تعريفات النجاح من دراسة إلى أخرى. لذلك لا ينبغي التعامل مع هذه الأرقام بوصفها قواعد ثابتة، بل قراءتها باعتبارها مؤشرات على اتجاهات عامة.</p>
    {ev_chips}
    <div class="ax-grid3" id="evGrid">{evidence}</div>
    <p class="ax-pull">النمط المشترك بين المصادر: الوصول إلى النماذج لم يعد هو القيد. القيد في مسارات عمل يُعاد تصميمها، وبيانات صالحة للاستخدام، وملّاك يُسألون، وضوابط تعمل.</p>
    <details class="ax-plain">
      <summary>إحصاءات متداولة لم تأخذ بها هذه الصفحة</summary>
      <ul>
        <li>«تحليل راند لـ2,400 مبادرة ذكاء اصطناعي مؤسسية» بنسبة إخفاق 80.3% ومعدلات نجاح بحسب انخراط الرئيس التنفيذي. دراسة راند المنشورة قابلت 65 ممارساً وأوردت نسبة 80% تقديراً خارجياً. ولم نستطع ردّ قاعدة البيانات الأكبر ولا نسبها المئوية إلى منشور لراند.</li>
        <li>«42% من الشركات تخلّت عن مبادرات الذكاء الاصطناعي» منسوبةً إلى ديلويت، بمتوسط كلفة غارقة قدره 7.2 مليون دولار. نسبة 42% تعود إلى S&amp;P Global Market Intelligence، ولم نجد مصدراً أصلياً لرقم الكلفة.</li>
        <li>نسبة 95% منسوبةً إلى كلية سلون في MIT. مصدرها مشروع NANDA في مختبر الوسائط بالمعهد، ومؤلفوها يصفونها بالأولية.</li>
        <li>اقتباسات تُنسب إلى مؤشر ستانفورد للذكاء الاصطناعي أو إلى شركات استشارية، ولا وجود لها في الوثائق المنسوبة إليها.</li>
      </ul>
    </details>
  </div>
</section>

<section class="ax-band tint" id="terms">
  <div class="wrap">
    <h2>الاستراتيجية والتحوّل والحوكمة والتنفيذ: أربعة مصطلحات تُستعمل كأنها واحد</h2>
    <p class="ax-lede">كلٌّ من الاستراتيجية والتحوّل والحوكمة والتنفيذ يجيب عن سؤال مختلف وله مالك مختلف. وتتعثر البرامج حين يُحمَّل أحدها مهمة غيره.</p>
    {term_tabs}
    {terms}
  </div>
</section>

<section class="ax-band" id="frameworks">
  <div class="wrap">
    <h2>أطر استراتيجية الذكاء الاصطناعي الجديرة بالاستخدام، وما يصلح له كلٌّ منها</h2>
    <p class="ax-lede">ليس في هذه الأطر ما هو استراتيجية بذاته. كلٌّ منها يُحسن مهمة واحدة. اختاروا بحسب السؤال الذي تريدون جوابه.</p>
    <div class="ax-fw">
      {fw_tabs}
      <div class="ax-fw__panels">{frameworks}</div>
    </div>
  </div>
</section>

<section class="ax-band night" id="system">
  <div class="wrap">
    <h2>استراتيجية الذكاء الاصطناعي منظومة من اثني عشر قراراً</h2>
    <p class="ax-lede">ليست هذه مسارات عمل منفصلة. حالة الاستخدام التي تُختار دون فحص البيانات والملكية وكلفة التشغيل تبدو جيدة في العرض وتخفق في الإنتاج. اختاروا بُعداً لتروا القرار الذي يفرضه.</p>
    {dim_tabs}
    <div class="ax-dim-wrap">{dims}</div>
    <p class="ax-note" style="margin-top:16px">نموذج الأبعاد الاثني عشر من صياغة الكاتب، وليس معياراً خارجياً.</p>
  </div>
</section>

<section class="ax-band" id="tools">
  <div class="wrap">
    <h2>أدوات عملية لقرارات استراتيجية الذكاء الاصطناعي</h2>
    <p class="ax-lede">سبع أدوات تصلح للاستخدام في ورشة عمل اليوم. ما تُدخلونه يبقى في متصفحكم ولا يُرسل إلى أي جهة. ونماذج التقييم وسائل مساعدة للإدارة تحتاج إلى معايرة، وليست أدوات قياس محكَّمة.</p>
    <noscript><p class="ax-note">الأدوات التفاعلية تحتاج إلى JavaScript. أما مقاييس بطاقة الأداء ومواعيد قانون الذكاء الاصطناعي الأوروبي أدناه فتُقرأ دونه.</p></noscript>
    {tool_tabs}

    <div class="ax-panel ax-tool on" id="t-assess" role="tabpanel" aria-labelledby="t-assess-tab" tabindex="0">
      <h3 class="ax-tool__h">فحص نضج استراتيجية الذكاء الاصطناعي</h3>
      <p class="ax-how">قيّموا كل بُعد من 1 (ارتجالي) إلى 5 (راسخ ومقيس). أجيبوا عن المؤسسة كما تعمل اليوم.</p>
      <div class="ax-split">
        <div id="assessRows"></div>
        <div class="card ax-result">
          <div class="ax-big" id="assessScore" dir="ltr">–</div>
          <p class="ax-note" id="assessBand"></p>
          <div id="radar"></div>
          <h4>ابدؤوا بـ</h4>
          <ul id="assessWeak" class="ax-ul"></ul>
          <button class="btn btn--ghost btn--sm" id="assessReset" type="button">إعادة ضبط التقييمات</button>
        </div>
      </div>
    </div>

    <div class="ax-panel ax-tool" id="t-prior" role="tabpanel" aria-labelledby="t-prior-tab" tabindex="0">
      <h3 class="ax-tool__h">ترتيب أولويات حالات الاستخدام</h3>
      <p class="ax-how">قيّموا كل حالة استخدام من 1 إلى 5 على سبعة معايير. في معياري البساطة والمخاطر، تعني الدرجة 5 أن الحالة بسيطة وقليلة المخاطر. عدّلوا الأوزان بما يوافق تقبّلكم للمخاطر. والحالة التي تنال 2 أو أقل في البيانات أو المخاطر تُعلَّق مهما بلغ مجموعها.</p>
      <div class="ax-tbl"><table id="priorTable"><caption class="ax-vh">ترتيب أولويات حالات الاستخدام</caption></table></div>
      <div class="ax-actions">
        <button class="btn btn--solid btn--sm" id="priorAdd" type="button">إضافة حالة استخدام</button>
        <button class="btn btn--ghost btn--sm" id="priorCsv" type="button">تنزيل بصيغة CSV</button>
        <button class="btn btn--ghost btn--sm" id="priorReset" type="button">استعادة الأمثلة</button>
        <span class="ax-note" id="priorWeightNote"></span>
      </div>
      <h4 class="ax-sub-h">الترتيب</h4>
      <div id="priorRank" aria-live="polite"></div>
    </div>

    <div class="ax-panel ax-tool" id="t-case" role="tabpanel" aria-labelledby="t-case-tab" tabindex="0">
      <h3 class="ax-tool__h">دراسة جدوى الذكاء الاصطناعي لثلاث سنوات</h3>
      <p class="ax-how">أدخلوا المبالغ بالآلاف وبأي عملة. نسبة التحقق تخصم المنافع الإجمالية إلى ما يصل فعلاً إلى الحسابات: الوقت الموفَّر لا يُحتسب إلا إذا أُعيد توظيف الطاقة المحرَّرة أو أُلغيت.</p>
      <div class="ax-fields">
        <label class="ax-field">نسبة تحقق المنافع (%)<input type="number" id="bcReal" min="0" max="100" step="5" value="60"></label>
        <label class="ax-field">معدل الخصم (%)<input type="number" id="bcRate" min="0" max="50" step="1" value="10"></label>
      </div>
      <div class="ax-tbl"><table id="bcTable"><caption class="ax-vh">مدخلات دراسة الجدوى</caption></table></div>
      <div class="ax-kpis" id="bcKpis" aria-live="polite"></div>
      <div id="bcChart"></div>
      <p class="ax-note">القيمة الصافية = المنافع المتحققة − (تكاليف البناء + التشغيل + التغيير). قارنوا النتيجة بأفضل بديل لا يعتمد على الذكاء الاصطناعي قبل الاعتماد.</p>
    </div>

    <div class="ax-panel ax-tool" id="t-source" role="tabpanel" aria-labelledby="t-source-tab" tabindex="0">
      <h3 class="ax-tool__h">بناء، أم شراء، أم شراكة، أم تنسيق تشغيلي</h3>
      <p class="ax-how">خمسة أسئلة عن قدرة واحدة في كل مرة. والجواب موقف مبدئي يُختبر بالتكلفة الإجمالية للملكية، والارتهان للمورّد، وقابلية نقل البيانات.</p>
      <div class="ax-split">
        <div class="ax-qs" id="srcForm"></div>
        <div class="card ax-result" id="srcResult" aria-live="polite"></div>
      </div>
    </div>

    <div class="ax-panel ax-tool" id="t-govern" role="tabpanel" aria-labelledby="t-govern-tab" tabindex="0">
      <h3 class="ax-tool__h">حوكمة الذكاء الاصطناعي: صلاحيات القرار وضوابط الوكلاء</h3>
      <p class="ax-how">الحوكمة صلاحيات قرار مسمّاة، ومعها ضوابط تعمل بلا انقطاع. سمّوا مالكاً لكل سؤال، ثم راجعوا ما لديكم من ضوابط للوكلاء الذين يتصرفون من تلقاء أنفسهم.</p>
      <div class="ax-split">
        <div>
          <h4 class="ax-sub-h" style="margin-top:0">من يقرر</h4>
          <div class="ax-tbl" style="margin:12px 0 30px"><table id="govTable"><caption class="ax-vh">صلاحيات القرار</caption></table></div>
          <h4 class="ax-sub-h">ضوابط الذكاء الاصطناعي الوكيلي</h4>
          <div id="agentChecks"></div>
          <div class="ax-meter" aria-hidden="true"><i id="agentMeter"></i></div>
          <p class="ax-note" id="agentNote" role="status"></p>
        </div>
        <div class="card">
          <h4 class="ax-sub-h" style="margin-top:0">مواعيد قانون الذكاء الاصطناعي الأوروبي بعد تعديلات يوليو 2026</h4>
          <p class="ax-note" style="margin:8px 0 18px">أرجأت حزمة التبسيط الرقمية الخاصة بالذكاء الاصطناعي (اللائحة <span dir="ltr">(EU) 2026/1744</span>) مواعيد الأنظمة عالية المخاطر. راجعوا التزاماتكم مع مستشاركم القانوني.</p>
          <ol class="ax-tl" id="euTl">{eu}</ol>
          <p class="ax-note"><a href="https://eur-lex.europa.eu/eli/reg/2024/1689/oj" target="_blank" rel="noopener">نص القانون</a> و<a href="https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act" target="_blank" rel="noopener">ملخص تعديلات 2026</a></p>
        </div>
      </div>
    </div>

    <div class="ax-panel ax-tool" id="t-decide" role="tabpanel" aria-labelledby="t-decide-tab" tabindex="0">
      <h3 class="ax-tool__h">عشرة قرارات لمجلس الإدارة وبطاقة أداء الذكاء الاصطناعي</h3>
      <p class="ax-how">عشرة قرارات ينبغي أن يراها مجلس الإدارة محسومة قبل تمويل برنامج كبير للذكاء الاصطناعي. لا تؤشّروا على قرار إلا إذا استطاع مسؤول تنفيذي مسمّى أن يجيب عنه كتابةً.</p>
      <div class="ax-meter" aria-hidden="true"><i id="decMeter"></i></div>
      <p class="ax-note" id="decNote" role="status"></p>
      <div id="decList"></div>
      <h4 class="ax-sub-h">ما الذي يوضع في بطاقة الأداء</h4>
      <div class="ax-tbl"><table id="kpiTable"><caption class="ax-vh">مقاييس بطاقة الأداء</caption><thead><tr><th scope="col">البُعد</th><th scope="col">قيسوا هذا</th><th scope="col">لا هذا</th></tr></thead><tbody>{kpi}</tbody></table></div>
    </div>

    <div class="ax-panel ax-tool" id="t-canvas" role="tabpanel" aria-labelledby="t-canvas-tab" tabindex="0">
      <h3 class="ax-tool__h">لوحة استراتيجية الذكاء الاصطناعي في صفحة واحدة</h3>
      <p class="ax-how">يكفي سطران أو ثلاثة في كل خانة. والخانة التي تبقى فارغة هي موضوع النقاش التالي.</p>
      <div class="ax-canvas" id="canvas"></div>
      <div class="ax-actions">
        <button class="btn btn--solid btn--sm" id="cvCopy" type="button">نسخ اللوحة نصاً</button>
        <button class="btn btn--ghost btn--sm" id="cvPrint" type="button">طباعة الصفحة</button>
        <button class="btn btn--ghost btn--sm" id="cvClear" type="button">مسح اللوحة</button>
        <span class="ax-status" id="cvStatus" role="status"></span>
      </div>
    </div>
  </div>
</section>

<section class="ax-band tint" id="roadmap">
  <div class="wrap">
    <h2>خارطة طريق لاستراتيجية الذكاء الاصطناعي: اثنا عشر شهراً من التشخيص إلى قيمة متحققة على نطاق واسع</h2>
    <p class="ax-lede">تسلسل يصلح لمعظم المؤسسات الكبيرة. المدد افتراضات للتخطيط، والترتيب أهم من التواريخ.</p>
    {ph_tabs}
    {phases}
  </div>
</section>

<section class="ax-band night" id="cases">
  <div class="wrap">
    <h2>ست حالات موثّقة</h2>
    <p class="ax-lede">ثلاث مؤسسات نجحت في التوسّع، وثلاث دفعت ثمن ثغرة في الاستراتيجية أو في الضبط. ولكل حالة مصدر أصلي أو مباشر.</p>
    {case_chips}
    <div class="ax-grid3" id="caseGrid">{cases}</div>
  </div>
</section>

<section class="ax-band" id="priorities">
  <div class="wrap">
    <h2>ست أولويات، بالترتيب</h2>
    <p class="ax-lede">حيث تتفق الأدلة والأطر على ما يُبدأ به.</p>
    <ol class="ax-prio">{priorities}</ol>
  </div>
</section>

<section class="ax-band tint" id="scope">
  <div class="wrap">
    <h2>استراتيجية المؤسسة واستراتيجية الدولة في الذكاء الاصطناعي عملان مختلفان</h2>
    <p class="ax-lede">المنهج متقارب. أما أصحاب المصلحة والأدوات ومقاييس النجاح فمختلفة.</p>
    <div class="ax-tbl"><table><caption class="ax-vh">مقارنة بين استراتيجية المؤسسة والاستراتيجية الوطنية للذكاء الاصطناعي</caption><thead><tr><th scope="col"><span class="ax-vh">الجانب</span></th><th scope="col">استراتيجية المؤسسة</th><th scope="col">الاستراتيجية الوطنية</th></tr></thead><tbody>{scope}</tbody></table></div>
    <p class="ax-note" style="margin-top:14px">وتحمل الاستراتيجيات الوطنية خيارات لا تواجهها المؤسسة أبداً: البنية الحاسوبية وبنية البيانات، وتغطية اللغات، وتبنّي القطاع العام، والنظام التنظيمي نفسه. وتشكّل مبادئ منظمة التعاون الاقتصادي والتنمية (OECD) للذكاء الاصطناعي مرجعاً مشتركاً لتطوير السياسات الوطنية.</p>
  </div>
</section>

<section class="ax-band" id="saudi">
  <div class="wrap"><div class="ax-sup">
    <span class="eyebrow">ملحق إقليمي · أُضيف في 22 ديسمبر 2026</span>
    <h2>السعودية والخليج: الأنظمة والاستراتيجية والتجارب</h2>
{saudi}
  </div></div>
</section>

<section class="ax-band tint" id="sources">
  <div class="wrap">
    <h2>المصادر</h2>
    <p class="ax-lede">مرتّبة تقريباً بحسب قوة الدليل: الأبحاث المستقلة والمعايير أولاً، ثم استطلاعات الممارسين. استطلاعات الشركات الاستشارية مطّلعة ومفيدة، وهي أيضاً صادرة عن شركات تبيع أعمال الذكاء الاصطناعي. العناوين مثبتة بلغتها الأصلية.</p>
    <label class="ax-vh" for="refSearch">بحث في المصادر</label>
    <input class="ax-search" id="refSearch" type="search" placeholder="بحث في المصادر">
    {ref_chips}
    <ul class="ax-refs" id="refList">{sources}</ul>
    <p class="ax-note" id="refEmpty" hidden>لا مصادر مطابقة. امسحوا البحث أو اختاروا نوعاً آخر.</p>
  </div>
</section>

<section class="ax-band" id="about-this-reference">
  <div class="wrap">
    <div class="ax-about">
      <div>
        <span class="eyebrow">عن هذا المرجع</span>
        <h2>إعداد أ.د. ممدوح العنزي</h2>
        <p class="ax-lede" style="margin-bottom:1rem">قيادي تقني وأستاذ هندسة البرمجيات. أعمل على بناء مؤسسات القدرات الوطنية في الذكاء الاصطناعي والتقنية وحوكمتها، وأكتب في مجالات استراتيجية الذكاء الاصطناعي وحوكمته وهندسة البرمجيات الوكيلية.</p>
        <p class="ax-note">روجعت الأدلة آخر مرة في {checked}. الأرقام منقولة كما نشرتها مصادرها، ونتائج الاستطلاعات تصف المشاركين فيها لا المؤسسات كلها. والأطر الموصوفة بأنها من صياغة الكاتب اجتهاد مهني، وليست معايير خارجية. وليس في هذه الصفحة استشارة قانونية. كُتبت هذه النسخة بالعربية، والمصادر التي تحيل إليها بالإنجليزية.</p>
        <div class="btn-row" style="margin-top:1.4rem">
          <a class="btn btn--solid" href="contact.html" hreflang="en">ناقشوا استراتيجيتكم {arrow}</a>
          <a class="btn btn--ghost" href="ar/about/">عن الكاتب</a>
          <a class="btn btn--ghost" href="{en_path}" hreflang="en" lang="en">English edition</a>
        </div>
      </div>
      <div class="card ax-cite">
        <h3>الاستشهاد بهذه الصفحة</h3>
        <p id="ax-cite-text">العنزي، ممدوح ({year}). <i>استراتيجية الذكاء الاصطناعي بالأدلة: مرجع تنفيذي.</i> <span dir="ltr">{url}</span></p>
        <button class="btn btn--ghost btn--sm copy-btn" type="button" data-copy="#ax-cite-text">نسخ الاستشهاد</button>
      </div>
    </div>
    {exec_refs}<h3 class="ax-related-h">مقالات ذات صلة</h3>
    <div class="grid grid--3">{related}</div>
    <div class="btn-row" style="margin-top:1.6rem">
      <a class="btn btn--ghost" href="ar/ideas/">جميع الأفكار {arrow}</a>
      <a class="btn btn--ghost" href="ar/research/">الأبحاث {arrow}</a>
      <a class="btn btn--ghost" href="#top">العودة إلى الأعلى</a>
    </div>
  </div>
</section>
</div>
<script>window.AISX_T={js_text};</script>
<script src="assets/ai-strategy.js" defer></script>
""".format(exec_refs=exec_refs, gap=gap, toc=toc, evidence=evidence, ev_chips=chips("#evGrid", EV_THEMES, "تصفية الأدلة بحسب الموضوع"),
           term_tabs=tablist("term", [h(a["short"]) for a in A["terms"]], "المصطلحات", "ax-seg"), terms=terms,
           fw_tabs=fw_tabs, frameworks=frameworks, dim_tabs=dim_tabs, dims=dims, tool_tabs=tool_tabs,
           eu=eu, kpi=kpi, ph_tabs=ph_tabs, phases=phases,
           case_chips=chips("#caseGrid", [("all", "الست كلها"), ("scaled", "نجحت في التوسّع"), ("caution", "للاعتبار")],
                            "تصفية الحالات"),
           cases=cases, priorities=priorities, scope=scope, saudi=EN.supplement(B, "ar"),
           ref_chips=chips("#refList", [("all", "الكل")] + [(k, types[k]) for k in E["source_types"]],
                           "تصفية المصادر بحسب النوع"),
           sources=sources, related=related_cards(B), arrow=arrow, checked=CHECKED, edition=EDITION,
           published=PUBLISHED, year=PUBLISHED[:4], url=url, en_path=EN_PATH,
           js_text=json.dumps(JS_TEXT, ensure_ascii=False).replace("</", "<\\/"))

    article = {
        "@context": "https://schema.org", "@type": "Article", "@id": url + "#article",
        "headline": HEADLINE,
        "alternativeHeadline": "معظم المؤسسات تستخدم الذكاء الاصطناعي، لكن القليل منها يستطيع إثبات القيمة التي حققتها منه.",
        "description": DESCRIPTION, "url": url, "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "inLanguage": "ar", "isAccessibleForFree": True, "datePublished": PUBLISHED, "dateModified": EN.UPDATED,
        "image": B.SITE + OG_IMAGE,
        "author": {"@type": "Person", "@id": B.SITE + "#person", "name": "Mamdouh Alenezi",
                   "alternateName": "ممدوح العنزي", "url": B.SITE},
        "publisher": {"@type": "Person", "@id": B.SITE + "#person", "name": "Mamdouh Alenezi", "url": B.SITE},
        "keywords": ", ".join(KEYWORDS),
        "articleSection": [l for _, l in TOC],
        "citation": [{"@type": "CreativeWork", "name": r["title"], "url": r["url"],
                      "publisher": {"@type": "Organization", "name": r["publisher"]}} for r in E["sources"]],
    }
    page = arabic.shell(B, PATH, EN_PATH, TITLE, DESCRIPTION, TITLE, body)
    # Links shared from this page show the Arabic card, not the site's general image.
    old_img, old_alt = 'content="%s%s"' % (B.SITE, B.OG_IMAGE), 'أ.د. ممدوح العنزي: تحويل الطموح الوطني في الذكاء الاصطناعي إلى قدرات مستدامة'
    if page.count(old_img) != 2 or page.count(old_alt) != 1:
        raise ValueError("Arabic AI Strategy: share image tags not found as expected")
    page = page.replace(old_img, 'content="%s%s"' % (B.SITE, OG_IMAGE))
    page = page.replace(old_alt, "استراتيجية الذكاء الاصطناعي بالأدلة: الفجوة بين استخدام الذكاء الاصطناعي والقيمة المتحققة منه")
    head = ('<link rel="stylesheet" href="assets/ai-strategy.css">\n'
            '<script>document.documentElement.classList.add("ax-js")</script>\n'
            '<meta property="article:published_time" content="%s">\n'
            '<meta property="article:modified_time" content="%s">\n'
            '<script type="application/ld+json">%s</script>\n</head>' % (
                PUBLISHED, PUBLISHED, json.dumps(article, ensure_ascii=False)))
    page = page.replace("</head>", head, 1)
    page = page.replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">')
    # The Arabic shell writes links for a page at the site root; this page sits two folders down.
    page = re.sub(r'\b(href|src)="(?!https?:|#|mailto:|data:|//)([^"]*)"', r'\1="../../\2"', page)
    return page
