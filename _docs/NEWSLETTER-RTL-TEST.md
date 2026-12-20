# Newsletter right-to-left test

Purpose: decide whether Buttondown can carry the Arabic edition. Markdown support does not guarantee correct right-to-left rendering, so the decision rests on this test.

## Limits set by the owner

- Free trial only. No paid plan, no card on file.
- No contact imports.
- No campaign to subscribers. The test issue goes only to the owner's own addresses.
- The owner creates the account and keeps the credentials.

## Steps

1. The owner opens a Buttondown trial account.
2. Paste the test issue below into a new email draft.
3. Send a test to the owner's own inboxes only: one Gmail address and one Outlook address if available.
4. Open it in each client in the table and record the result.

## What to check

| Check | Gmail web | Gmail phone | Outlook desktop | Outlook phone | Apple Mail |
|---|---|---|---|---|---|
| Arabic paragraphs start at the right edge | | | | | |
| Punctuation sits at the correct end of Arabic sentences | | | | | |
| English terms inside Arabic lines keep their order | | | | | |
| Numbers and percentages read correctly | | | | | |
| Bulleted and numbered lists indent from the right | | | | | |
| The table reads right to left | | | | | |
| Links work and their text is not reversed | | | | | |
| The English section is unaffected | | | | | |
| Subject line and preview text display correctly | | | | | |
| The hosted archive page shows the issue right to left | | | | | |
| The unsubscribe footer is readable | | | | | |

Pass: every row is correct in Gmail and Outlook on desktop and phone without hand-written HTML in each issue. One reusable wrapper set once in the template is acceptable.

Fail: move to Zoho Campaigns, then GetResponse, and repeat the same test.

Also record: whether one list can hold a language preference; whether an issue can be built from the site's feeds (`feed.xml`, `ar/feed.xml`); whether the subscriber list exports as a file; where subscriber data is stored.

## Test issue

Subject: مختارات ديسمبر: القدرة المؤسسية في عصر الذكاء الاصطناعي

Preview text: ثلاث قراءات هذا الشهر، وبحثٌ جديد.

---

مرحباً،

هذه رسالة اختبارية للتحقق من عرض النص العربي. تستخدم معظم المؤسسات الذكاء الاصطناعي اليوم، وقليلٌ منها يملك دليلاً على ما جناه منه.

## في هذا العدد

- القدرة المستعارة: حين ننتج فوق ما نُحسن.
- حوكمة وكلاء الذكاء الاصطناعي (Agentic AI) وحدود التفويض.
- بحثٌ جديد منشور في عام 2026، ونسبة 92% من المشاركين أتمّوا البرنامج.

## مصطلحات متجاورة

يرد مصطلح Retrieval-Augmented Generation (RAG) وسط الجملة العربية، يليه الرقم 147، ثم رابط: [اقرأ المقال كاملاً](https://mamdouhalenezi.com/ar/ideas/borrowed-capability/).

1. البند الأول في قائمة مرقّمة.
2. البند الثاني، وفيه كلمة governance بالإنجليزية.

| البُعد | المسؤول | الدليل المطلوب |
|---|---|---|
| الاستراتيجية | الرئيس التنفيذي | محفظة معتمدة |
| الحوكمة | قائد التقنية | سجلّ القرارات |

> اقتباسٌ قصير للتحقق من موضع علامة الاقتباس.

---

## English section

This paragraph checks that left-to-right text is unaffected. It includes an Arabic term, المَلَكة, a number, 147, and a [link](https://mamdouhalenezi.com/ideas/).

- First item.
- Second item.
