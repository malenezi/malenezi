"""Saudi Agentic AI Entrepreneurship Academy (SAAEA) — initiative profile, English and Arabic.

Called from build.py's main(); never run on its own.

The Academy is an independent personal initiative. Nothing on these pages may suggest government
ownership, endorsement or sponsorship, or blur it with any executive role. Counts are the ones
published on the Academy's own site (read on CHECKED) and are kept in one place below.
"""
import html

SLUG, SLUG_AR = "academy.html", "academy_arabic.html"
LIVE = "https://malenezi.github.io/saudi-agentic-ai-entrepreneurship-academy/"
REPO = "https://github.com/malenezi/saudi-agentic-ai-entrepreneurship-academy/"
CHECKED = "December 2026"
CHECKED_AR = "ديسمبر 2026"

NAME = "Saudi Agentic AI Entrepreneurship Academy"
NAME_AR = "الأكاديمية السعودية لريادة الأعمال بالذكاء الاصطناعي الوكيلي"
HEADLINE = "Building the Saudi agentic AI entrepreneurship ecosystem."
SUMMARY = ("An open, Arabic-first knowledge and practical development ecosystem that helps entrepreneurs, "
           "developers and businesses identify opportunities, build agentic AI solutions and establish "
           "sustainable AI-powered ventures in Saudi Arabia.")
INDEPENDENT = ("An independent personal initiative, founded and overseen by Prof. Mamdouh Alenezi. It is not a "
               "government body, does not represent any organization, and carries no institutional endorsement.")

# (count, label, detail, path on the live site) — figures as published on the Academy site.
COMPONENTS = [
    ("12", "Saudi market knowledge domains",
     "Foundations, AI regulation, data, cybersecurity, tax, finance, intellectual property, e-commerce, "
     "employment, sectors, market intelligence and government procurement, with a regulatory register and a "
     "compliance checklist.", "pages/02-saudi-market-knowledge-framework/README.html"),
    ("30", "Questions in the readiness diagnostic",
     "A browser-based self-assessment across six dimensions. It returns the critical gaps, ranked "
     "recommendations and a 30-day plan linked to the Academy's resources.", "diagnostic.html"),
    ("4", "Structured courses",
     "28 lessons and 76 hours across a low-code track and a deeper coding track. Every course ends in a "
     "business deliverable, and every lesson has a slide deck.", "pages/03-courses/README.html"),
    ("15", "Bilingual templates, plus four calculators",
     "The founder toolkit: working documents in Arabic and English for the decisions a new venture has to "
     "put on paper. The calculators also run in the browser.", "pages/04-entrepreneur-toolkit/README.html"),
    ("8", "Runnable labs",
     "Agentic AI labs that run without an API key, with agent templates, exercises and five runnable n8n "
     "workflow templates.", "pages/05-agentic-ai-lab/README.html"),
    ("12", "Founder agents",
     "Agents for recurring founder tasks, each published with a definition that can be pasted and adapted.",
     "explore.html"),
    ("15", "Business case studies",
     "Operational cases organized by the problem they solve; eight of them are Saudi.",
     "pages/06-case-studies/README.html"),
    ("87", "Methodology cards",
     "A library of methods a founder can look up when a specific question comes up.", "library.html"),
    ("121", "External resources for founders",
     "A hub of outside resources for Saudi founders, searchable alongside the Academy's own material.",
     "explore.html"),
]

COMPONENTS_AR = [
    ("12", "مجالاً معرفياً عن السوق السعودي",
     "الأسس، وتنظيم الذكاء الاصطناعي، والبيانات، والأمن السيبراني، والضرائب، والتمويل، والملكية الفكرية، "
     "والتجارة الإلكترونية، والعمل والتوظيف، والقطاعات، ومعلومات السوق، والمشتريات الحكومية، مع سجل تنظيمي "
     "وقائمة تحقق للامتثال.", "pages/02-saudi-market-knowledge-framework/README.html"),
    ("30", "سؤالاً في تشخيص الجاهزية",
     "تقييم ذاتي يعمل في المتصفح ويغطي ستة أبعاد، ويُخرج أهم الفجوات وتوصيات مرتّبة وخطة لثلاثين يوماً "
     "مرتبطة بموارد الأكاديمية.", "diagnostic.html"),
    ("4", "مقررات منظَّمة",
     "28 درساً في 76 ساعة، بمسار يعتمد على الأدوات قليلة البرمجة ومسار برمجي أعمق. ينتهي كل مقرر بمُخرَج "
     "يخدم المشروع، ولكل درس عرض تقديمي.", "pages/03-courses/README.html"),
    ("15", "قالباً ثنائي اللغة وأربع حاسبات",
     "حقيبة المؤسس: وثائق عمل بالعربية والإنجليزية للقرارات التي يحتاج المشروع الناشئ إلى توثيقها. "
     "وتعمل الحاسبات في المتصفح أيضاً.",
     "pages/04-entrepreneur-toolkit/README.html"),
    ("8", "مختبرات قابلة للتشغيل",
     "مختبرات للذكاء الاصطناعي الوكيلي تعمل بلا مفتاح <span class=\"ltr\">API</span>، مع قوالب للوكلاء وتمارين وخمسة قوالب "
     "جاهزة لمسارات العمل على <span class=\"ltr\">n8n</span>.", "pages/05-agentic-ai-lab/README.html"),
    ("12", "وكيلاً للمؤسس",
     "وكلاء للمهام المتكررة في عمل المؤسس، يُنشر كلٌّ منهم بتعريف يمكن نسخه وتكييفه.", "explore.html"),
    ("15", "حالة عملية",
     "حالات تشغيلية مرتّبة بحسب المشكلة التي تعالجها، ثمانٍ منها سعودية.",
     "pages/06-case-studies/README.html"),
    ("87", "بطاقة منهجية",
     "مكتبة منهجيات يرجع إليها المؤسس حين يواجه سؤالاً محدداً.", "library.html"),
    ("121", "مورداً خارجياً للمؤسسين",
     "دليل لموارد خارجية تهم المؤسس السعودي، يمكن البحث فيه مع محتوى الأكاديمية نفسه.", "explore.html"),
]


def _ext(url, text, cls="btn btn--solid", arrow=""):
    return '<a class="%s" href="%s" rel="noopener" target="_blank">%s%s</a>' % (cls, url, text, arrow)


def _cards(items, more):
    return "".join(
        '<a class="card reveal" href="{u}" rel="noopener" target="_blank"><span class="card__num ltr">{c}</span>'
        '<h3>{t}</h3><p>{d}</p><span class="card__link">{m}</span></a>'.format(
            c=c, t=t, d=d, u=LIVE + p, m=more) for c, t, d, p in items)


# ------------------------------------------------------------ home bands ---

def home_band(B):
    arrow = " " + B.ICONS["arrow"]
    ledger = "".join('<li><b>{c}</b><span>{t}</span></li>'.format(c=c, t=t) for c, t in [
        ("12", "Saudi market knowledge domains, from AI regulation to government procurement"),
        ("4", "Courses: 28 lessons and 76 hours, in low-code and coding tracks"),
        ("8", "Runnable agentic AI labs that need no API key"),
        ("15", "Business case studies, eight of them Saudi"),
        ("30", "Questions in a readiness diagnostic for the Saudi market"),
    ])
    return """
<section class="band" id="academy" aria-labelledby="academy-h">
  <div class="wrap band__grid">
    <div class="reveal">
      <span class="eyebrow">Independent initiative &middot; Saudi Agentic AI Entrepreneurship Academy</span>
      <h2 id="academy-h">From National AI Capability to Agentic AI Entrepreneurship.</h2>
      <p class="lede" style="margin-top:1.3rem">Training specialists builds the supply of AI talent. Ventures are what put that talent to work. Alongside my executive work on national capability, I founded the Academy to cover the other half: helping Saudi founders turn a real problem into a working agent and a paying customer.</p>
      <p style="margin-top:1rem">{summary}</p>
      <div class="btn-row">
        {live}
        {repo}
        <a class="btn btn--ghost" href="{slug}">About the initiative{arrow}</a>
      </div>
      <p class="band__note">{independent}</p>
    </div>
    <div class="reveal">
      <ul class="ledger">{ledger}</ul>
      <p style="font-size:.78rem;margin:.9rem 0 0">Figures as published on the Academy site, {checked}.</p>
    </div>
  </div>
</section>
""".format(summary=SUMMARY, independent=INDEPENDENT, ledger=ledger, slug=SLUG, arrow=arrow, checked=CHECKED,
           live=_ext(LIVE, "Explore the Academy", arrow=arrow),
           repo=_ext(REPO, "Explore the Open-Source Project", "btn btn--ghost"))


def home_band_ar(B):
    ledger = "".join('<li><b>{c}</b><span>{t}</span></li>'.format(c=c, t=t) for c, t in [
        ("12", "مجالاً معرفياً عن السوق السعودي، من تنظيم الذكاء الاصطناعي إلى المشتريات الحكومية"),
        ("4", "مقررات: 28 درساً في 76 ساعة، بمسارين أحدهما قليل البرمجة والآخر برمجي"),
        ("8", "مختبرات للذكاء الاصطناعي الوكيلي تعمل بلا مفتاح <span class=\"ltr\">API</span>"),
        ("15", "حالة عملية، ثمانٍ منها سعودية"),
        ("30", "سؤالاً في تشخيص جاهزية المشروع للسوق السعودي"),
    ])
    return """
<section class="band" id="academy" aria-labelledby="academy-h">
  <div class="wrap band__grid">
    <div class="reveal">
      <span class="eyebrow">مبادرة مستقلة · {name}</span>
      <h2 id="academy-h">من بناء القدرات الوطنية إلى ريادة الأعمال بالذكاء الاصطناعي الوكيلي.</h2>
      <p class="lede" style="margin-top:1.3rem">تدريب المتخصصين يبني رصيد الوطن من الكفاءات، والمشاريع الناشئة هي التي تضع هذه الكفاءات موضع العمل. لذلك أسّستُ الأكاديمية، إلى جانب عملي التنفيذي في بناء القدرات الوطنية، لتخدم الشطر الآخر: أن يصل المؤسس السعودي من مشكلة حقيقية إلى وكيل يعمل وعميل يدفع.</p>
      <p style="margin-top:1rem">منظومة معرفية وعملية مفتوحة، بالعربية أولاً، تعين روّاد الأعمال والمطوّرين والمنشآت على اكتشاف الفرص وبناء حلول الذكاء الاصطناعي الوكيلي وتأسيس مشاريع مستدامة في المملكة.</p>
      <div class="btn-row">
        {live}
        {repo}
        <a class="btn btn--ghost" href="{slug}">عن المبادرة</a>
      </div>
      <p class="band__note">مبادرة شخصية مستقلة أسّسها ويشرف عليها أ.د. ممدوح العنزي. ليست جهة حكومية، ولا تمثّل أي جهة، ولا تحمل اعتماد أي جهة.</p>
    </div>
    <div class="reveal">
      <ul class="ledger">{ledger}</ul>
      <p style="font-size:.85rem;margin:.9rem 0 0">الأرقام كما هي منشورة في موقع الأكاديمية، {checked}.</p>
    </div>
  </div>
</section>
""".format(name=NAME_AR, ledger=ledger, slug=SLUG_AR, checked=CHECKED_AR,
           live=_ext(LIVE, "استكشف الأكاديمية"),
           repo=_ext(REPO, "استكشف المشروع المفتوح المصدر", "btn btn--ghost"))


# ------------------------------------------------------------ English page ---

def build(B):
    arrow = " " + B.ICONS["arrow"]
    body = """
<section class="page-head">
  <div class="wrap">
    {crumbs}
    <span class="eyebrow">Independent initiative &middot; {name} (SAAEA)</span>
    <h1>{headline}</h1>
    <p>{summary}</p>
    <div class="btn-row">
      {live}
      {repo}
    </div>
  </div>
</section>
{subnav}
<section class="sec" id="vision">
  <div class="wrap">
    <div class="grid grid--pair">
      <div class="reveal">
        <span class="eyebrow">Vision</span>
        <h2>A founder&rsquo;s path from a real problem to a paying customer.</h2>
        <p class="lede" style="margin-top:1.3rem">The Academy exists so that someone founding a venture in Saudi Arabia can go from a real problem inside a Saudi organization to a working AI agent and a first customer, with entrepreneurship, engineering, operations and governance on one path, and in Arabic.</p>
        <p>Its motto says the same thing in three verbs: <span lang="ar" dir="rtl">تعلّم، ابنِ، انطلق</span> &mdash; learn, build, launch.</p>
      </div>
      <div class="card reveal">
        <span class="card__num">Objectives</span>
        <ul class="bullets">
          <li><strong>Make it learnable in Arabic.</strong> Agentic AI venture-building, taught Arabic-first, open to anyone, with no sign-up.</li>
          <li><strong>Ground it in the Saudi market.</strong> Regulation, data, tax, employment and procurement as they apply in the Kingdom.</li>
          <li><strong>Pair every idea with something that runs.</strong> A template, a calculator, a lab or an agent, not only an explanation.</li>
          <li><strong>Keep it open.</strong> Openly licensed so trainers, incubators and universities can reuse and improve it.</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="sec" id="problem">
  <div class="wrap">
    <div class="sec-head reveal">
      <span class="eyebrow">The problem</span>
      <h2>Good guidance exists. Little of it is written for a Saudi founder.</h2>
    </div>
    <div class="grid grid--3">
      <article class="card reveal"><span class="card__num">01</span><h3>Language</h3><p>Most material on building with AI agents is in English. Arabic-speaking founders work from translations, or go without.</p></article>
      <article class="card reveal"><span class="card__num">02</span><h3>Context</h3><p>Generic playbooks do not say how Saudi rules on AI, data, cybersecurity, tax, employment and government procurement apply to a specific venture.</p></article>
      <article class="card reveal"><span class="card__num">03</span><h3>The gap between building and business</h3><p>Technical tutorials rarely reach the business case, and business guides rarely reach a working agent. A founder needs both on the same page.</p></article>
    </div>
  </div>
</section>

<section class="sec" id="audience">
  <div class="wrap">
    <div class="sec-head reveal">
      <span class="eyebrow">Who it is for</span>
      <h2>Three groups, one body of knowledge.</h2>
      <p>The Academy site lets each visitor choose a role and start from the material that fits it.</p>
    </div>
    <div class="grid grid--3">
      <article class="card reveal"><h3>Entrepreneurs and business owners</h3><p>First-time and non-technical founders, startups, and owners of small and medium businesses who want to put agents to work in their operations.</p></article>
      <article class="card reveal"><h3>Developers and technical founders</h3><p>Engineers, students and freelancers who can build an agent and need the market, regulatory and commercial side.</p></article>
      <article class="card reveal"><h3>Enablers</h3><p>Trainers, incubators, consultants, researchers and investors who run cohorts, advise founders or assess ventures.</p></article>
    </div>
  </div>
</section>

<section class="sec" id="components">
  <div class="wrap">
    <div class="sec-head reveal">
      <span class="eyebrow">The platform</span>
      <h2>Nine components, each open on the Academy site.</h2>
      <p>Each card opens the corresponding section of the live platform. Figures are the ones published on the Academy site, {checked}.</p>
    </div>
    <div class="grid grid--3">{components}</div>
  </div>
</section>

<section class="band" id="approach">
  <div class="wrap">
    <div class="sec-head reveal">
      <span class="eyebrow">Approach</span>
      <h2>Arabic first. Saudi context. Open by default.</h2>
    </div>
    <ul class="themes reveal" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr))">
      <li><b>Arabic first</b><span>Written in Arabic rather than translated into it. Templates are bilingual, and an English index is provided for non-Arabic readers.</span></li>
      <li><b>Saudi context</b><span>Twelve knowledge domains follow the questions a venture meets in the Kingdom. Where the site and an official text differ, the official text governs.</span></li>
      <li><b>Open by default</b><span>Content is licensed CC BY 4.0 and software Apache-2.0. The project is developed in the open and accepts community contributions.</span></li>
    </ul>
  </div>
</section>

<section class="sec" id="value">
  <div class="wrap">
    <div class="sec-head reveal">
      <span class="eyebrow">Value</span>
      <h2>What it gives a learner, and what it gives a venture.</h2>
    </div>
    <div class="grid grid--pair">
      <article class="card reveal"><span class="card__num">Educational value</span><h3>A complete, reusable curriculum.</h3><p>Four courses with lessons, slide decks, exercises and quizzes that a university, training provider or incubator can adopt as they are or adapt. The material teaches a founder to think like an entrepreneur, build like an AI engineer and run the business as an agent-based company.</p></article>
      <article class="card reveal"><span class="card__num">Entrepreneurial value</span><h3>Working tools for real decisions.</h3><p>Diagnostics, templates, calculators, agents and labs that shorten the distance from an idea to a tested venture, with Saudi cases to learn from and a map of the rules that apply.</p></article>
    </div>
    <div class="callout callout--light reveal" style="margin-top:2.2rem">
      <span class="eyebrow">How it relates to my executive work</span>
      <h2>Capability creates the talent. Ventures create the demand for it.</h2>
      <p>My executive roles have concentrated on national AI capability: training specialists, governing programs and measuring outcomes. The Academy is a separate, personal contribution to the same ecosystem from the entrepreneurial side. It is not part of, funded by or endorsed by any organization I have worked for.</p>
    </div>
  </div>
</section>

<section class="sec" id="status">
  <div class="wrap">
    <div class="sec-head reveal">
      <span class="eyebrow">Status</span>
      <h2>What it is, and what it is not yet.</h2>
      <p>The project publishes its own readiness openly. The same candor belongs here.</p>
    </div>
    <ul class="rows reveal">
      <li><b>Independent and personal</b><span>Governance</span><p>{independent}</p></li>
      <li><b>In active development</b><span>Maturity</span><p>The first version of the course content is published. No cohort has been run through the courses yet, and the tools have not yet been used in a live business.</p></li>
      <li><b>Educational, not professional advice</b><span>Regulatory content</span><p>The Saudi market material is for awareness. It has not yet been reviewed by a lawyer or tax advisor and is not legal, tax or financial advice.</p></li>
      <li><b>Open licenses</b><span>Reuse</span><p>Content under CC BY 4.0; software under Apache-2.0.</p></li>
    </ul>
    <div class="callout reveal" style="margin-top:2.6rem">
      <h2>See it for yourself.</h2>
      <p>The platform is public and needs no sign-up. The repository holds the source, the roadmap and the contribution guide.</p>
      <div class="btn-row">
        {live}
        {repo}
        <a class="btn btn--ghost" href="contact.html">Discuss a partnership</a>
      </div>
    </div>
  </div>
</section>
""".format(crumbs=B.crumbs("Saudi Agentic AI Entrepreneurship Academy"), name=NAME, headline=HEADLINE,
           summary=SUMMARY, independent=INDEPENDENT, checked=CHECKED,
           components=_cards(COMPONENTS, "Open on the Academy site" + arrow),
           subnav=B.subnav([("vision", "Vision"), ("problem", "The problem"), ("audience", "Who it is for"),
                            ("components", "Platform"), ("approach", "Approach"), ("value", "Value"),
                            ("status", "Status")]),
           live=_ext(LIVE, "Explore the Academy", arrow=arrow),
           repo=_ext(REPO, "Explore the Open-Source Project", "btn btn--ghost"))

    ld = {"@context": "https://schema.org", "@type": ["CreativeWork", "LearningResource"],
          "@id": B.SITE + SLUG + "#saaea", "name": NAME, "alternateName": ["SAAEA", NAME_AR],
          "description": SUMMARY, "url": LIVE, "inLanguage": ["ar", "en"], "isAccessibleForFree": True,
          "license": "https://creativecommons.org/licenses/by/4.0/",
          "author": {"@type": "Person", "@id": B.SITE + "#person", "name": "Mamdouh Alenezi", "url": B.SITE},
          "sameAs": [REPO], "educationalUse": "Self-study, cohort training",
          "about": ["Agentic AI", "Entrepreneurship", "Saudi Arabia"]}
    return B.shell(SLUG, "Saudi Agentic AI Entrepreneurship Academy — Prof. Mamdouh Alenezi",
                   "The Saudi Agentic AI Entrepreneurship Academy (SAAEA): an open, Arabic-first platform of "
                   "courses, labs, tools and Saudi market knowledge for founders building agentic AI ventures. "
                   "An independent initiative founded by Prof. Mamdouh Alenezi.",
                   body, extra_ld=[ld], crumb="Saudi Agentic AI Entrepreneurship Academy")


# ------------------------------------------------------------- Arabic page ---

def build_ar(B, A):
    """A is the arabic module (for its shell)."""
    body = """
<section class="page-head">
  <div class="wrap">
    <ol class="crumbs"><li><a href="{home}">الرئيسية</a></li><li>الأكاديمية</li></ol>
    <span class="eyebrow">مبادرة مستقلة · <span class="ltr">SAAEA</span></span>
    <h1>نبني منظومة سعودية لريادة الأعمال بالذكاء الاصطناعي الوكيلي.</h1>
    <p><strong>{name}</strong>: منظومة معرفية وعملية مفتوحة، بالعربية أولاً، تعين روّاد الأعمال والمطوّرين والمنشآت على اكتشاف الفرص وبناء حلول الذكاء الاصطناعي الوكيلي وتأسيس مشاريع مستدامة في المملكة العربية السعودية.</p>
    <div class="btn-row">
      {live}
      {repo}
    </div>
  </div>
</section>
{subnav}
<section class="sec" id="vision">
  <div class="wrap">
    <div class="grid grid--pair">
      <div class="reveal">
        <span class="eyebrow">الرؤية</span>
        <h2>طريق المؤسس من مشكلة حقيقية إلى عميل يدفع.</h2>
        <p class="lede" style="margin-top:1.3rem">وُجدت الأكاديمية ليتمكن من يؤسس مشروعاً في المملكة من الانتقال من مشكلة حقيقية في منشأة سعودية إلى وكيل ذكي يعمل وعميل أول، في مسار واحد يجمع ريادة الأعمال والهندسة والتشغيل والحوكمة، وبالعربية.</p>
        <p>وشعارها يختصر ذلك في ثلاثة أفعال: تعلّم، ابنِ، انطلق.</p>
      </div>
      <div class="card reveal">
        <span class="card__num">الأهداف</span>
        <ul class="bullets">
          <li><strong>تعلّمٌ بالعربية.</strong> بناء المشاريع القائمة على الوكلاء الأذكياء يُقدَّم بالعربية أولاً، متاحاً للجميع بلا تسجيل.</li>
          <li><strong>ارتباطٌ بالسوق السعودي.</strong> الأنظمة والبيانات والضرائب والتوظيف والمشتريات كما تُطبَّق في المملكة.</li>
          <li><strong>مع كل فكرة شيءٌ يعمل.</strong> قالب أو حاسبة أو مختبر أو وكيل، لا شرح فحسب.</li>
          <li><strong>انفتاحٌ دائم.</strong> ترخيص مفتوح يتيح للمدربين والحاضنات والجامعات إعادة الاستخدام والتطوير.</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="sec" id="problem">
  <div class="wrap">
    <div class="sec-head reveal">
      <span class="eyebrow">المشكلة</span>
      <h2>المحتوى الجيد موجود، وقليلٌ منه كُتب للمؤسس السعودي.</h2>
    </div>
    <div class="grid grid--3">
      <article class="card reveal"><span class="card__num ltr">01</span><h3>اللغة</h3><p>أغلب ما كُتب عن البناء بالوكلاء الأذكياء بالإنجليزية، فيعتمد المؤسس العربي على الترجمة أو يمضي من دونه.</p></article>
      <article class="card reveal"><span class="card__num ltr">02</span><h3>السياق</h3><p>الأدلة العامة لا تبيّن كيف تنطبق أنظمة المملكة في الذكاء الاصطناعي والبيانات والأمن السيبراني والضرائب والتوظيف والمشتريات الحكومية على مشروع بعينه.</p></article>
      <article class="card reveal"><span class="card__num ltr">03</span><h3>الفجوة بين البناء والتجارة</h3><p>الشروح التقنية قلّما تصل إلى الجدوى التجارية، وأدلة الأعمال قلّما تصل إلى وكيل يعمل. والمؤسس يحتاج إلى الاثنين معاً.</p></article>
    </div>
  </div>
</section>

<section class="sec" id="audience">
  <div class="wrap">
    <div class="sec-head reveal">
      <span class="eyebrow">المستفيدون</span>
      <h2>ثلاث فئات ومرجع واحد.</h2>
      <p>يتيح موقع الأكاديمية لكل زائر أن يختار دوره ويبدأ من المحتوى الأنسب له.</p>
    </div>
    <div class="grid grid--3">
      <article class="card reveal"><h3>روّاد الأعمال وأصحاب المنشآت</h3><p>المؤسسون الجدد وغير التقنيين، والشركات الناشئة، وأصحاب المنشآت الصغيرة والمتوسطة الراغبون في توظيف الوكلاء في أعمالهم.</p></article>
      <article class="card reveal"><h3>المطوّرون والمؤسسون التقنيون</h3><p>مهندسون وطلاب ومستقلون يستطيعون بناء الوكيل ويحتاجون إلى الجانب السوقي والتنظيمي والتجاري.</p></article>
      <article class="card reveal"><h3>الجهات الممكِّنة</h3><p>المدربون والحاضنات والمستشارون والباحثون والمستثمرون ممن يديرون الدفعات التدريبية أو يرشدون المؤسسين أو يقيّمون المشاريع.</p></article>
    </div>
  </div>
</section>

<section class="sec" id="components">
  <div class="wrap">
    <div class="sec-head reveal">
      <span class="eyebrow">المنصة</span>
      <h2>تسعة مكوّنات، كلها متاحة في موقع الأكاديمية.</h2>
      <p>تفتح كل بطاقة القسم المقابل لها في المنصة. الأرقام كما هي منشورة في موقع الأكاديمية، {checked}.</p>
    </div>
    <div class="grid grid--3">{components}</div>
  </div>
</section>

<section class="band" id="approach">
  <div class="wrap">
    <div class="sec-head reveal">
      <span class="eyebrow">المنهج</span>
      <h2>بالعربية أولاً، في سياق سعودي، ومفتوحة للجميع.</h2>
    </div>
    <ul class="themes reveal" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr))">
      <li><b>بالعربية أولاً</b><span>محتوى كُتب بالعربية ولم يُترجم إليها. القوالب ثنائية اللغة، وللقارئ غير العربي فهرس بالإنجليزية.</span></li>
      <li><b>في سياق سعودي</b><span>اثنا عشر مجالاً معرفياً تتبع الأسئلة التي يواجهها المشروع في المملكة. وعند اختلاف الموقع عن النص الرسمي فالمرجع هو النص الرسمي.</span></li>
      <li><b>مفتوحة للجميع</b><span>المحتوى برخصة <span class="ltr">CC BY 4.0</span> والبرمجيات برخصة <span class="ltr">Apache-2.0</span>. يُطوَّر المشروع علناً ويرحّب بمساهمات المجتمع.</span></li>
    </ul>
  </div>
</section>

<section class="sec" id="value">
  <div class="wrap">
    <div class="sec-head reveal">
      <span class="eyebrow">القيمة</span>
      <h2>ما تقدّمه للمتعلّم، وما تقدّمه للمشروع.</h2>
    </div>
    <div class="grid grid--pair">
      <article class="card reveal"><span class="card__num">القيمة التعليمية</span><h3>منهج متكامل قابل لإعادة الاستخدام.</h3><p>أربعة مقررات بدروسها وعروضها وتمارينها واختباراتها، تستطيع الجامعة أو جهة التدريب أو الحاضنة اعتمادها كما هي أو تكييفها. يتعلّم المؤسس أن يفكّر كرائد أعمال، ويبني كمهندس ذكاء اصطناعي، ويشغّل منشأته كشركة قائمة على الوكلاء.</p></article>
      <article class="card reveal"><span class="card__num">القيمة الريادية</span><h3>أدوات عملية لقرارات حقيقية.</h3><p>تشخيص وقوالب وحاسبات ووكلاء ومختبرات تقصّر المسافة بين الفكرة والمشروع المختبَر، مع حالات سعودية يُستفاد منها وخريطة للأنظمة ذات العلاقة.</p></article>
    </div>
    <div class="callout callout--light reveal" style="margin-top:2.2rem">
      <span class="eyebrow">علاقتها بعملي التنفيذي</span>
      <h2>القدرات تصنع الكفاءات، والمشاريع تصنع الطلب عليها.</h2>
      <p>تركّز عملي التنفيذي على بناء القدرات الوطنية في الذكاء الاصطناعي: تدريب المتخصصين وحوكمة البرامج وقياس الأثر. أما الأكاديمية فمساهمة شخصية مستقلة في المنظومة نفسها من جهة ريادة الأعمال، وليست جزءاً من أي جهة عملتُ فيها، ولا تموّلها أو تعتمدها أي جهة.</p>
    </div>
  </div>
</section>

<section class="sec" id="status">
  <div class="wrap">
    <div class="sec-head reveal">
      <span class="eyebrow">الحالة الراهنة</span>
      <h2>ما هي اليوم، وما لم تبلغه بعد.</h2>
      <p>ينشر المشروع مستوى جاهزيته بوضوح، وهذه الصفحة تلتزم الوضوح نفسه.</p>
    </div>
    <ul class="rows reveal">
      <li><b>مبادرة شخصية مستقلة</b><span>الحوكمة</span><p>أسّسها ويشرف عليها أ.د. ممدوح العنزي. ليست جهة حكومية، ولا تمثّل أي جهة حكومية أو خاصة، ولا تحمل اعتمادها.</p></li>
      <li><b>قيد التطوير</b><span>النضج</span><p>نُشرت النسخة الأولى من محتوى المقررات. لم تُنفَّذ أي دفعة تدريبية بعد، ولم تُستخدم الأدوات في منشأة قائمة حتى الآن.</p></li>
      <li><b>محتوى تعليمي لا استشارة مهنية</b><span>المحتوى التنظيمي</span><p>محتوى السوق السعودي للتوعية، ولم يراجعه محامٍ أو مستشار ضريبي بعد، وليس استشارة قانونية أو ضريبية أو مالية.</p></li>
      <li><b>تراخيص مفتوحة</b><span>إعادة الاستخدام</span><p>المحتوى برخصة <span class="ltr">CC BY 4.0</span>، والبرمجيات برخصة <span class="ltr">Apache-2.0</span>.</p></li>
    </ul>
    <div class="callout reveal" style="margin-top:2.6rem">
      <h2>اطّلع عليها بنفسك.</h2>
      <p>المنصة متاحة للجميع بلا تسجيل، والمستودع يضم المصدر وخارطة الطريق ودليل المساهمة.</p>
      <div class="btn-row">
        {live}
        {repo}
        <a class="btn btn--ghost" href="mailto:{email}"><span class="ltr">{email}</span></a>
      </div>
    </div>
  </div>
</section>
""".format(home=A.HOME, name=NAME_AR, checked=CHECKED_AR, email=B.EMAIL,
           components=_cards(COMPONENTS_AR, "افتح القسم في موقع الأكاديمية"),
           subnav=B.subnav([("vision", "الرؤية"), ("problem", "المشكلة"), ("audience", "المستفيدون"),
                            ("components", "المنصة"), ("approach", "المنهج"), ("value", "القيمة"),
                            ("status", "الحالة الراهنة")], label="في هذه الصفحة"),
           live=_ext(LIVE, "استكشف الأكاديمية"),
           repo=_ext(REPO, "استكشف المشروع المفتوح المصدر", "btn btn--ghost"))
    return A.shell(B, SLUG_AR, SLUG, NAME_AR + " — أ.د. ممدوح العنزي",
                   "الأكاديمية السعودية لريادة الأعمال بالذكاء الاصطناعي الوكيلي: منصة مفتوحة، بالعربية أولاً، "
                   "تضم مقررات ومختبرات وأدوات ومعرفة بالسوق السعودي لمؤسسي المشاريع القائمة على الوكلاء "
                   "الأذكياء. مبادرة مستقلة أسّسها أ.د. ممدوح العنزي.",
                   NAME_AR, body)
