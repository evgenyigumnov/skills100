# Freehand Skills 100

Languages: [English](README.md) | [Русский](README.ru.md) | [Español](README.es.md) | [中文](README.zh.md) | **हिन्दी** | [Français](README.fr.md) | [العربية](README.ar.md)

प्रोजेक्ट की तेरह छोटी skills `.agents/skills/` में हैं। हर `SKILL.md` अधिकतम 100 शब्दों का है और उसके लिए `tests/` में तयशुदा परीक्षण मामले हैं।

## Skill इंस्टॉल करें

[`skills` CLI](https://github.com/vercel-labs/skills) से कोई एक skill इंस्टॉल करें:

| Skill | कमांड | विवरण |
| --- | --- | --- |
| [`architecture`](.agents/skills/architecture/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill architecture` | नई सिस्टम संरचना बनाएँ और मॉड्यूल सीमाओं, निर्भरताओं, coupling तथा testability का विश्लेषण करें। |
| [`bugfix`](.agents/skills/bugfix/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill bugfix` | लॉग से सॉफ़्टवेयर की विफलता दोहराता है और सबसे छोटा सत्यापित सुधार करता है। |
| [`git-worktrees`](.agents/skills/git-worktrees/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill git-worktrees` | स्वतंत्र विकास और प्रयोगों के लिए अलग Git worktree और branch बनाएँ। |
| [`grill-me`](.agents/skills/grill-me/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill grill-me` | समाधान सुझाने से पहले, निर्णय को प्रभावित करने वाली अज्ञात बातों का पता लगाने के लिए केंद्रित प्रश्न पूछता है। |
| [`handoff`](.agents/skills/handoff/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill handoff` | साक्ष्य-आधारित हैंडऑफ़ तैयार करता है, जिसे कोई दूसरा इंजीनियर आगे बढ़ा सकता है। |
| [`merge-conflicts`](.agents/skills/merge-conflicts/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill merge-conflicts` | दोनों branches के इरादे बनाए रखते हुए Git conflicts सुलझाएँ और परिणाम जाँचें। |
| [`prototype`](.agents/skills/prototype/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill prototype` | तकनीकी या उत्पाद संबंधी परिकल्पना जाँचने के लिए छोटा executable prototype बनाएँ। |
| [`receiving-code-review`](.agents/skills/receiving-code-review/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill receiving-code-review` | स्रोत कोड, परीक्षणों और साक्ष्यों के आधार पर समीक्षा टिप्पणियों का आकलन करता है। |
| [`research`](.agents/skills/research/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill research` | प्राथमिक स्रोतों से शोध की पुष्टि करें और लिंक सहित निष्कर्ष सहेजें। |
| [`tdd`](.agents/skills/tdd/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill tdd` | पहले विफल होने वाला सार्वजनिक परीक्षण लिखकर व्यवहार में बदलाव करता है। |
| [`tmux-subagent`](.agents/skills/tmux-subagent/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill tmux-subagent` | सीमित दायरे का काम अलग-थलग worker को सौंपता है। इस skill को tmux सत्र के भीतर चलाएँ। |
| [`verification-before-completion`](.agents/skills/verification-before-completion/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill verification-before-completion` | पूरे किए गए काम की पुष्टि करता है और दर्ज साक्ष्यों के आधार पर परिणाम बताता है। |
| [`writing-plans`](.agents/skills/writing-plans/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill writing-plans` | रिपॉज़िटरी में मौजूद साक्ष्यों के आधार पर कार्यान्वयन योजनाएँ लिखता है। |

## आवश्यकताएँ

- Python 3 और उसकी मानक लाइब्रेरी; इस रिपॉज़िटरी के लिए Python पैकेज इंस्टॉल करने की ज़रूरत नहीं है।
- executor और LLM judge चलाने के लिए काम करने वाले provider वाला Freehand CLI।
- `tmux-subagent` skill और उसके अलग सत्र वाले परीक्षण के लिए tmux।

इस कार्यक्षेत्र में Python 3.14.4, Freehand CLI 0.1.5 और tmux 3.6 सत्यापित किए गए हैं। इंस्टॉल किए गए टूल जाँचने के लिए:

```bash
python3 --version
freehand --version
tmux -V
freehand status
```

Freehand को रिपॉज़िटरी के मूल फ़ोल्डर से चलाएँ और पूछे जाने पर इस फ़ोल्डर को विश्वसनीय मानें, ताकि यह प्रोजेक्ट skills लोड कर सके। `freehand skills` चलाकर पुष्टि करें कि skills मिल गई हैं।

## जाँच चलाएँ

```bash
python3 scripts/check_skill_words.py
python3 -m unittest discover -s tests -v
python3 scripts/test_skills.py --all
```

किसी एक skill के end-to-end मामले चलाने के लिए `python3 scripts/test_skills.py --skill bugfix` चलाएँ और `bugfix` की जगह `.agents/skills/` में मौजूद किसी फ़ोल्डर का नाम दें। runner skill की खोज जाँचता है, `freehand --json -p -` शुरू करता है, सटीक CPU oracles लागू करता है और `llm` मानदंडों के लिए अलग Freehand judge शुरू करता है। Freehand या judge शुरू न हो पाए तो मामला विफल माना जाता है।

Python परीक्षणों और शब्द-गणना जाँच के लिए provider credentials की ज़रूरत नहीं होती। end-to-end रन के लिए Freehand प्रमाणीकरण और रिपॉज़िटरी फ़ोल्डर पर भरोसा ज़रूरी है। केवल `tmux-subagent` मामलों के लिए tmux चाहिए।

## परीक्षण डेटा और रिपोर्ट

हर मामले में `prompt.md` और `expected.json` होते हैं; fixtures को अलग अस्थायी कार्यक्षेत्र में कॉपी किया जाता है। हर मानदंड के लिए एक judge होता है: `cpu` साक्ष्य की तुलना सटीक oracle से करता है, जबकि `llm` केवल उसे दिए गए rubric और एकत्र किए गए साक्ष्य का उपयोग करता है।

रिपोर्ट `artifacts/test-runs/<UTC timestamp>-<pid>/` में लिखी जाती हैं। `report.json` में कुल और हर मामले के verdict होते हैं। हर मामले के फ़ोल्डर में उसके साक्ष्य, runtime snapshot, executor और judge का आउटपुट, अपेक्षित डेटा और `verdict.json` होता है। अस्थायी कार्यक्षेत्र हट जाने के बाद भी artifacts बने रहते हैं।
