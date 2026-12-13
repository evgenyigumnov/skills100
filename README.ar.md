# مهارات الوكلاء المحلية لـ GPU — أقل من 100 كلمة لكل مهارة

Languages: [English](README.md) | [Русский](README.ru.md) | [Español](README.es.md) | [中文](README.zh.md) | [हिन्दी](README.hi.md) | [Français](README.fr.md) | **العربية**

ثماني عشرة مهارة وكيلة موجزة وقابلة للنقل لنماذج LLM التي تعمل على GPU محلي. لا يتجاوز كل `SKILL.md` مئة كلمة لتقليل استهلاك السياق وإبقاء مساحة للمهمة. صُممت هذه المهارات لتناسب أطر العمل البسيطة مثل [Pi](https://github.com/badlogic/pi-mono) و[Oh My Pi (OMP)](https://github.com/can1357/oh-my-pi) و[Microsoft FreeHand](https://github.com/microsoft/FreeHand).

## تثبيت مهارة

ثبّت مهارة واحدة باستخدام واجهة سطر الأوامر [`skills`](https://github.com/vercel-labs/skills):

| المهارة | الأمر | الوصف |
| --- | --- | --- |
| [`architecture`](.agents/skills/architecture/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill architecture` | يصمم بنية الأنظمة الجديدة ويحلل الوحدات والاعتماديات والترابط وقابلية الاختبار. |
| [`bugfix`](.agents/skills/bugfix/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill bugfix` | يعيد إنتاج عطل برمجي استنادًا إلى السجلات وينفّذ أصغر إصلاح تم التحقق منه. |
| [`documentation`](.agents/skills/documentation/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill documentation` | ينشئ وثائق المشروع ويحدّثها بما يطابق الشيفرة: التثبيت وواجهات API والإعدادات وقرارات البنية. |
| [`domain-modeling`](.agents/skills/domain-modeling/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill domain-modeling` | ينمذج كيانات المجال وعلاقاته وحالاته وقواعده وثوابته وحالاته الحدّية. |
| [`e2e-testing`](.agents/skills/e2e-testing/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill e2e-testing` | يختبر مسارات المستخدم الحقيقية وتفاعل المكوّنات والتكاملات في نظام قيد التشغيل. |
| [`git-worktrees`](.agents/skills/git-worktrees/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill git-worktrees` | ينشئ أشجار عمل وفروع Git معزولة للتطوير والتجارب المستقلة. |
| [`grill-me`](.agents/skills/grill-me/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill grill-me` | يطرح أسئلة مركّزة لاكتشاف المجهولات التي قد تؤثر في القرار قبل التوصية بحل. |
| [`handoff`](.agents/skills/handoff/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill handoff` | يجهّز تسليمًا مدعومًا بالأدلة يستطيع مهندس آخر مواصلته. |
| [`merge-conflicts`](.agents/skills/merge-conflicts/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill merge-conflicts` | يحل تعارضات Git مع الحفاظ على مقصدي الفرعين والتحقق من النتيجة. |
| [`performance`](.agents/skills/performance/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill performance` | يقيس خط أساس، ويحلل الاختناقات، وينفّذ تحسينات مستهدفة، ثم يقارن النتائج. |
| [`prototype`](.agents/skills/prototype/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill prototype` | ينشئ نموذجًا أوليًا صغيرًا قابلًا للتنفيذ لاختبار فرضية تقنية أو منتجية. |
| [`refactoring`](.agents/skills/refactoring/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill refactoring` | يحسّن بنية الشيفرة بخطوات صغيرة يجري التحقق منها مع الحفاظ على السلوك. |
| [`receiving-code-review`](.agents/skills/receiving-code-review/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill receiving-code-review` | يقيّم ملاحظات مراجعة الشيفرة بالاستناد إلى المصدر والاختبارات والأدلة. |
| [`research`](.agents/skills/research/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill research` | يتحقق من البحث عبر المصادر الأولية ويحفظ النتائج مع روابطها. |
| [`security-review`](.agents/skills/security-review/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill security-review` | يراجع الشيفرة بحثًا عن الثغرات، ويرتّب النتائج، ويقترح إصلاحات محددة. |
| [`tdd`](.agents/skills/tdd/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill tdd` | يقود تغييرًا في السلوك بدءًا باختبار عام يفشل. |
| [`verification-before-completion`](.agents/skills/verification-before-completion/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill verification-before-completion` | يتحقق من العمل المكتمل ويعرض النتائج استنادًا إلى الأدلة المسجّلة. |
| [`writing-plans`](.agents/skills/writing-plans/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill writing-plans` | يكتب خطط تنفيذ تستند إلى أدلة المستودع. |

## قاعدة موصى بها للمشروع

لجعل التحقق متسقًا، أضف قاعدة مثل هذه إلى ملف `AGENTS.md` في المستودع:

```md
- Always use `verification-before-completion` before completing changes.
```

## المتطلبات

- Python 3 ومكتبته القياسية؛ لا تحتاج فحوصات المستودع إلى حزم Python.
- لا يلزم إلا لاختبارات النهاية إلى النهاية CLI الخاص بـ Microsoft FreeHand (`freehand`) مع مزوّد مُعدّ.

المهارات قابلة للنقل ويمكن تثبيتها في أطر عمل متوافقة. يستخدم مشغّل الاختبارات الحالي في المستودع Microsoft FreeHand للتحقق من اكتشاف المهارات وتنفيذ المهام وتقييم معايير LLM.

شغّل الفحوصات من جذر المستودع، ووافق على الوثوق بهذا المجلد في FreeHand عند الطلب. تأكد من اكتشاف المهارات باستخدام `freehand skills`.

## تشغيل الفحوصات

```bash
python3 scripts/check_skill_words.py
python3 -m unittest discover -s tests -v
python3 scripts/test_skills.py --all
```

لتشغيل اختبارات النهاية إلى النهاية لمهارة واحدة، نفّذ `python3 scripts/test_skills.py --skill bugfix` واستبدل `bugfix` باسم مجلد ضمن `.agents/skills/`. يشغّل البرنامج `freehand --json -p -`، ويطبّق قواعد CPU الدقيقة، ويشغّل مقيّم Microsoft FreeHand منفصلًا لمعايير `llm`. يُستخدم هذا الإطار لفحص المستودع؛ ولا يلزم عند استخدام المهارات.

لا تحتاج اختبارات Python ومدقّق الكلمات إلى بيانات اعتماد مزوّد. تتطلب اختبارات النهاية إلى النهاية مزوّد FreeHand مُعدًّا ومجلد مستودع موثوقًا.

## بيانات الاختبار والتقارير

تحتوي كل حالة على `prompt.md` و`expected.json`؛ وتُنقل ملفات الإعداد إلى مساحة عمل مؤقتة ومعزولة. يُسند مقيّم واحد إلى كل معيار: يقارن `cpu` الأدلة بقاعدة دقيقة، بينما يستخدم `llm` فقط معيار التقييم المخصص له والأدلة التي جُمعت.

تُكتب التقارير في `artifacts/test-runs/<UTC timestamp>-<pid>/`. يحتوي `report.json` على النتيجة الإجمالية ونتائج كل حالة. ويحتوي مجلد كل حالة على أدلتها ولقطة لبيئة التشغيل ومخرجات المنفّذ والمقيّم والبيانات المتوقعة و`verdict.json`. تبقى الملفات الناتجة بعد حذف مساحة العمل المؤقتة.
