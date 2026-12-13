# स्थानीय GPU Agent Skills — हर Skill में 100 से कम शब्द

Languages: [English](README.md) | [Русский](README.ru.md) | [Español](README.es.md) | [中文](README.zh.md) | **हिन्दी** | [Français](README.fr.md) | [العربية](README.ar.md)

स्थानीय GPU पर चलने वाले LLM के लिए अठारह संक्षिप्त और portable agent skills। हर `SKILL.md` 100 शब्दों से छोटा है, ताकि context कम इस्तेमाल हो और काम के लिए जगह बचे। ये [Pi](https://github.com/badlogic/pi-mono), [Oh My Pi (OMP)](https://github.com/can1357/oh-my-pi) और [Microsoft FreeHand](https://github.com/microsoft/FreeHand) जैसे न्यूनतम harness के लिए बने हैं।

## Skill इंस्टॉल करें

[`skills` CLI](https://github.com/vercel-labs/skills) से कोई एक skill इंस्टॉल करें:

| Skill | कमांड | विवरण |
| --- | --- | --- |
| [`architecture`](.agents/skills/architecture/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill architecture` | नई सिस्टम संरचना बनाएँ और मॉड्यूल सीमाओं, निर्भरताओं, coupling तथा testability का विश्लेषण करें। |
| [`bugfix`](.agents/skills/bugfix/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill bugfix` | लॉग से सॉफ़्टवेयर की विफलता दोहराता है और सबसे छोटा सत्यापित सुधार करता है। |
| [`documentation`](.agents/skills/documentation/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill documentation` | कोड के अनुरूप project docs बनाएँ और अपडेट करें: setup, API, configuration और architecture decisions। |
| [`domain-modeling`](.agents/skills/domain-modeling/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill domain-modeling` | domain entities, relationships, states, rules, invariants और edge cases का मॉडल बनाएँ। |
| [`e2e-testing`](.agents/skills/e2e-testing/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill e2e-testing` | चालू system में वास्तविक user journeys, component interactions और integrations जाँचें। |
| [`git-worktrees`](.agents/skills/git-worktrees/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill git-worktrees` | स्वतंत्र विकास और प्रयोगों के लिए अलग Git worktree और branch बनाएँ। |
| [`grill-me`](.agents/skills/grill-me/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill grill-me` | समाधान सुझाने से पहले, निर्णय को प्रभावित करने वाली अज्ञात बातों का पता लगाने के लिए केंद्रित प्रश्न पूछता है। |
| [`handoff`](.agents/skills/handoff/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill handoff` | साक्ष्य-आधारित हैंडऑफ़ तैयार करता है, जिसे कोई दूसरा इंजीनियर आगे बढ़ा सकता है। |
| [`merge-conflicts`](.agents/skills/merge-conflicts/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill merge-conflicts` | दोनों branches के इरादे बनाए रखते हुए Git conflicts सुलझाएँ और परिणाम जाँचें। |
| [`performance`](.agents/skills/performance/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill performance` | baseline मापें, bottlenecks को profile करें, लक्षित optimization करें और परिणामों की तुलना करें। |
| [`prototype`](.agents/skills/prototype/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill prototype` | तकनीकी या उत्पाद संबंधी परिकल्पना जाँचने के लिए छोटा executable prototype बनाएँ। |
| [`refactoring`](.agents/skills/refactoring/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill refactoring` | व्यवहार बनाए रखते हुए छोटे, जाँचे गए चरणों में code structure सुधारें। |
| [`receiving-code-review`](.agents/skills/receiving-code-review/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill receiving-code-review` | स्रोत कोड, परीक्षणों और साक्ष्यों के आधार पर समीक्षा टिप्पणियों का आकलन करता है। |
| [`research`](.agents/skills/research/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill research` | प्राथमिक स्रोतों से शोध की पुष्टि करें और लिंक सहित निष्कर्ष सहेजें। |
| [`security-review`](.agents/skills/security-review/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill security-review` | security flaws के लिए code review करें, findings को प्राथमिकता दें और ठोस सुधार सुझाएँ। |
| [`tdd`](.agents/skills/tdd/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill tdd` | पहले विफल होने वाला सार्वजनिक परीक्षण लिखकर व्यवहार में बदलाव करता है। |
| [`verification-before-completion`](.agents/skills/verification-before-completion/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill verification-before-completion` | पूरे किए गए काम की पुष्टि करता है और दर्ज साक्ष्यों के आधार पर परिणाम बताता है। |
| [`writing-plans`](.agents/skills/writing-plans/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill writing-plans` | रिपॉज़िटरी में मौजूद साक्ष्यों के आधार पर कार्यान्वयन योजनाएँ लिखता है। |

## सुझाया गया प्रोजेक्ट नियम

जाँच को एकसमान रखने के लिए repository के `AGENTS.md` में इस तरह का नियम जोड़ें:

```md
- Always use `verification-before-completion` before completing changes.
```

## आवश्यकताएँ

- Python 3 और इसकी standard library; repository जाँच के लिए Python packages की ज़रूरत नहीं है।
- केवल end-to-end जाँच के लिए configured provider वाला Microsoft FreeHand CLI (`freehand`) चाहिए।

ये skills portable हैं और compatible harness में install की जा सकती हैं। Repository का मौजूदा end-to-end runner skill discovery, task execution और LLM criteria जाँचने के लिए Microsoft FreeHand का उपयोग करता है।

जाँच repository root से चलाएँ और पूछे जाने पर FreeHand में इस folder को trust करें। `freehand skills` से skill discovery की पुष्टि करें।

## जाँच चलाएँ

```bash
python3 scripts/check_skill_words.py
python3 -m unittest discover -s tests -v
python3 scripts/test_skills.py --all
```

एक skill के end-to-end मामले चलाने के लिए `python3 scripts/test_skills.py --skill bugfix` चलाएँ और `bugfix` की जगह `.agents/skills/` में मौजूद directory का नाम दें। Runner `freehand --json -p -` शुरू करता है, exact CPU oracles लागू करता है और `llm` criteria के लिए अलग Microsoft FreeHand judge चलाता है। यह harness repository जाँचने के लिए है; skills इस्तेमाल करने के लिए इसकी ज़रूरत नहीं है।

Python tests और word checker को provider credentials नहीं चाहिए। End-to-end जाँच के लिए configured FreeHand provider और trusted repository folder ज़रूरी है।

## परीक्षण डेटा और रिपोर्ट

हर मामले में `prompt.md` और `expected.json` होते हैं; fixtures को अलग अस्थायी कार्यक्षेत्र में कॉपी किया जाता है। हर मानदंड के लिए एक judge होता है: `cpu` साक्ष्य की तुलना सटीक oracle से करता है, जबकि `llm` केवल उसे दिए गए rubric और एकत्र किए गए साक्ष्य का उपयोग करता है।

रिपोर्ट `artifacts/test-runs/<UTC timestamp>-<pid>/` में लिखी जाती हैं। `report.json` में कुल और हर मामले के verdict होते हैं। हर मामले के फ़ोल्डर में उसके साक्ष्य, runtime snapshot, executor और judge का आउटपुट, अपेक्षित डेटा और `verdict.json` होता है। अस्थायी कार्यक्षेत्र हट जाने के बाद भी artifacts बने रहते हैं।
