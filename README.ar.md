# Freehand Skills 100

Languages: [English](README.md) | [Русский](README.ru.md) | [Español](README.es.md) | [中文](README.zh.md) | [हिन्दी](README.hi.md) | [Français](README.fr.md) | **العربية**

توجد ثلاث عشرة مهارة قصيرة للمشروع في `.agents/skills/`. لا يتجاوز كل ملف `SKILL.md` مئة كلمة، وله حالات اختبار ثابتة في `tests/`.

## تثبيت مهارة

ثبّت مهارة واحدة باستخدام واجهة سطر الأوامر [`skills`](https://github.com/vercel-labs/skills):

| المهارة | الأمر | الوصف |
| --- | --- | --- |
| [`architecture`](.agents/skills/architecture/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill architecture` | يصمم بنية الأنظمة الجديدة ويحلل الوحدات والاعتماديات والترابط وقابلية الاختبار. |
| [`bugfix`](.agents/skills/bugfix/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill bugfix` | يعيد إنتاج عطل برمجي استنادًا إلى السجلات وينفّذ أصغر إصلاح تم التحقق منه. |
| [`git-worktrees`](.agents/skills/git-worktrees/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill git-worktrees` | ينشئ أشجار عمل وفروع Git معزولة للتطوير والتجارب المستقلة. |
| [`grill-me`](.agents/skills/grill-me/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill grill-me` | يطرح أسئلة مركّزة لاكتشاف المجهولات التي قد تؤثر في القرار قبل التوصية بحل. |
| [`handoff`](.agents/skills/handoff/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill handoff` | يجهّز تسليمًا مدعومًا بالأدلة يستطيع مهندس آخر مواصلته. |
| [`merge-conflicts`](.agents/skills/merge-conflicts/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill merge-conflicts` | يحل تعارضات Git مع الحفاظ على مقصدي الفرعين والتحقق من النتيجة. |
| [`prototype`](.agents/skills/prototype/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill prototype` | ينشئ نموذجًا أوليًا صغيرًا قابلًا للتنفيذ لاختبار فرضية تقنية أو منتجية. |
| [`receiving-code-review`](.agents/skills/receiving-code-review/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill receiving-code-review` | يقيّم ملاحظات مراجعة الشيفرة بالاستناد إلى المصدر والاختبارات والأدلة. |
| [`research`](.agents/skills/research/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill research` | يتحقق من البحث عبر المصادر الأولية ويحفظ النتائج مع روابطها. |
| [`tdd`](.agents/skills/tdd/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill tdd` | يقود تغييرًا في السلوك بدءًا باختبار عام يفشل. |
| [`tmux-subagent`](.agents/skills/tmux-subagent/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill tmux-subagent` | يفوّض مهمة محددة النطاق إلى عامل معزول. شغّل هذه المهارة داخل جلسة tmux. |
| [`verification-before-completion`](.agents/skills/verification-before-completion/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill verification-before-completion` | يتحقق من العمل المكتمل ويعرض النتائج استنادًا إلى الأدلة المسجّلة. |
| [`writing-plans`](.agents/skills/writing-plans/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill writing-plans` | يكتب خطط تنفيذ تستند إلى أدلة المستودع. |

## المتطلبات

- Python 3 ومكتبته القياسية؛ لا يحتاج هذا المستودع إلى تثبيت حزم Python.
- Freehand CLI مع مزوّد يعمل لتشغيل المنفّذ ومقيّم LLM.
- tmux لمهارة `tmux-subagent` واختبارها في جلسة معزولة.

تم التحقق في مساحة العمل هذه من Python 3.14.4 وFreehand CLI 0.1.5 وtmux 3.6. تحقّق من الأدوات المثبّتة باستخدام:

```bash
python3 --version
freehand --version
tmux -V
freehand status
```

شغّل Freehand من جذر المستودع، ووافق على الوثوق بهذا المجلد عند ظهور الطلب كي يحمّل مهارات المشروع. تأكد من اكتشافها باستخدام `freehand skills`.

## تشغيل الفحوصات

```bash
python3 scripts/check_skill_words.py
python3 -m unittest discover -s tests -v
python3 scripts/test_skills.py --all
```

لتشغيل حالات الاختبار الشاملة لمهارة واحدة، نفّذ `python3 scripts/test_skills.py --skill bugfix` واستبدل `bugfix` باسم مجلد ضمن `.agents/skills/`. يتحقق المشغّل من اكتشاف المهارة، ويشغّل `freehand --json -p -`، ويطبّق قواعد CPU الدقيقة، ويشغّل مقيّم Freehand منفصلًا للمعايير من نوع `llm`. يؤدي تعذّر تشغيل Freehand أو المقيّم إلى فشل الحالة.

لا تحتاج اختبارات Python ومدقّق عدد الكلمات إلى بيانات اعتماد المزوّد. تتطلب عمليات التشغيل الشاملة المصادقة في Freehand والوثوق بمجلد المستودع. حالات `tmux-subagent` وحدها تحتاج إلى tmux.

## بيانات الاختبار والتقارير

تحتوي كل حالة على `prompt.md` و`expected.json`؛ وتُنقل ملفات الإعداد إلى مساحة عمل مؤقتة ومعزولة. يُسند مقيّم واحد إلى كل معيار: يقارن `cpu` الأدلة بقاعدة دقيقة، بينما يستخدم `llm` فقط معيار التقييم المخصص له والأدلة التي جُمعت.

تُكتب التقارير في `artifacts/test-runs/<UTC timestamp>-<pid>/`. يحتوي `report.json` على النتيجة الإجمالية ونتائج كل حالة. ويحتوي مجلد كل حالة على أدلتها ولقطة لبيئة التشغيل ومخرجات المنفّذ والمقيّم والبيانات المتوقعة و`verdict.json`. تبقى الملفات الناتجة بعد حذف مساحة العمل المؤقتة.
