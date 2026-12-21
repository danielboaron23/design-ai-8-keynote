# Jira → Linear · דוח שינויים · 23.11.2026

נכתב על ידי Claude לפי הבריף של 23.11. שישה קבצים, 53 שורות (50 שורות שהשתנו ושלוש שורות חדשות ביומני ההחלטות).
כל קובץ גובה לפני השינוי, לידו, עם הסיומת `.bak-2026-11-23-linear`. שמות קבצים לא שונו.
שני השקפים שהשתנו (12 ו-25) נבדקו בדפדפן: הטקסט נכנס בשורה שלו ולא גולש.

## מה נשאר בכוונה

### בתוך ששת הקבצים

1. **יומני ההחלטות נשארו כמו שהם**, ונוספה לכל אחד שורה אחת. BRIEF סעיף 13 (שורה 375). SHOT-LIST סעיפים 9 עד 12 (שורות 381, 382 עד 384, 397, 398, 409, 410, 422, 423, 434, 436). RUN-SHEET "החלטות פתוחות לדניאל" (שורה 113).
2. **שמות אמיתיים ב-git ובדיסק**, שהם לא מפתחות של טיקטים:
   - SHOT-LIST 113: ה-branch `backup/KAN-8-test-run` ב-origin.
   - SHOT-LIST 196: ה-branch `feat/KAN-8-help-center` מהניסוי.
   - SHOT-LIST 196, 205, 247: התיקיות `~/shadcn-admin-kan8`, `kan9`, `kan10`, שהסקריפט `rec3-iterm.sh` משתמש בהן.
3. **SHOT-LIST 120: "KAN-1 עד KAN-7".** בבריף אין להם מיפוי. השורה אומרת עכשיו Linear, אבל הטווח הוא עדיין של Jira. אם ב-DAS יש רק DAS-1 עד DAS-4, הלוח יהיה ריק יותר ממה שהשורה מניחה.

### פרטים של Jira שהמילה Jira לא מופיעה בהם (לא נגעתי, צריך החלטה)

4. **transition ids** ב-SHOT-LIST: שורה 198 (21 ו-31), 205 (11), 231 (41), 236 (31). ב-Linear משנים סטטוס לפי שם, בלי מספר מעבר.
5. **SHOT-LIST 232:** "לוח team-managed לא תמיד מתעדכן לבד". זה מושג של Jira. השורה אומרת עכשיו "ב-Linear מרעננים את הלוח", והסוגריים נשארו.
6. **SHOT-LIST 231:** "ובפרויקט אין סטטוס כזה" (על Ready for Dev Review) נשאר.

### מקומות שבהם לא הספיקה החלפת מילה

7. **SHOT-LIST 123:** הלינק ללוח ב-Jira הוחלף ב-`LINEAR_BOARD_LINK`. צריך להכניס את הלינק האמיתי של לוח הצוות DAS.
8. **SHOT-LIST 71:** החשבון המחובר הוא עכשיו Linear, workspace "dashboard new" (במקום sworkspace-14640988).
9. **SHOT-LIST 205:** "To Do" הפך ל-"Todo". זה שם העמודה היחיד שלא התאים. In Progress, In Review ו-Approved כבר היו נכונים. רשימת העמודות המלאה (Todo → In Design → In Progress → In Review → Approved → Live) לא כתובה באף אחד מהקבצים, ולא הוספתי אותה.
10. **SHOT-LIST 292:** בעמודה `source` של טבלת חותמות הזמן, `jira` הפך ל-`linear`.
11. **RUN-SHEET 76:** חיפוש ה-JQL (`project = KAN AND labels = …`) הוחלף בניסוח של Linear: סינון הצוות DAS לפי התווית.
12. **RUN-SHEET 61 ו-77:** "פרויקט KAN" הפך ל-"צוות DAS".
13. **RUN-SHEET 61 ו-62:** אלה שורות של צ'קליסט שמזכירות החלטה מ-21.11. הן קיבלו את המיפוי (DAS-5, DAS-6, DAS-7), כי הן רשימת הכנה ולא יומן.
14. **BRIEF 144 ו-186:** שתי שורות כלליות (למה Claude Code מתחבר, ואילו שמות נשארים באנגלית) קיבלו Linear במקום Jira.

### קבצים שלא נגעתי בהם, ועדיין אומרים Jira או KAN

| קובץ | כמה שורות | מה כתוב שם |
|---|---|---|
| `demo-kit/repo/PR-BODY.md` | 3 | KAN-8, KAN-9, KAN-10. זה הגוף של ה-PR של ההכנה, כמו שהוא ב-GitHub |
| `dry-run-readiness-2026-11-21.md` | 3 | מסמך מתוארך |
| `archive/three-gates-skeleton-v2.md` | ארכיון | לא נגעתי |
| `תיקונים-2026-11-21.md` | יומן | היסטוריה, ונוספה לו רשומה על השינוי הזה |
| `~/demo-rec/rec3-iterm.sh` | מחוץ לתיקייה | כותרות הפאנלים. לא בדקתי אותו |
| `_share-vercel/index.html` | 2 | העותק שבלינק לא עודכן, ושקפים 12 ו-25 שם עדיין אומרים Jira |

## סבב שני (23.11, ערב): הפרומפטים, הטיקטים והפגישה

דניאל אישר לעדכן גם אותם. שמונה קבצים ב-`demo-kit`, 39 שורות, אותו גיבוי (`.bak-2026-11-23-linear`):
`prompts/01-03`, `tickets/01-03`, `meeting/zoom-script.md`, `meeting/agenda.md`.

- KAN-8, KAN-9, KAN-10 הפכו ל-DAS-5, DAS-6, DAS-7, כולל בכותרות ה-PR שבפרומפטים ובתגיות שבדיאלוג.
- **הלינקים ל-Jira הוחלפו ב-`LINEAR_LINK_DAS_5`, `LINEAR_LINK_DAS_6`, `LINEAR_LINK_DAS_7`** (שש פעמים: בכל פרומפט ובכל טיקט). אין לי את הכתובות ב-Linear. צריך להכניס אותן לפני הריצה, כמו את `FIGMA_LINK_*`.
- בתסריט, המשפט של ה-PM "שלושה טיקטים ב-KAN" הפך ל-"שלושה טיקטים ב-Linear", ו"פרויקט KAN" ל-"צוות DAS".
- ב-agenda, "3 new tickets in KAN" הפך ל-"3 new tickets in Linear".
- `prompts/00-worktrees.sh` לא השתנה: אין בו Jira או KAN.

השורות עצמן נמצאות בסוף הדוח.

---

## כל השורות: לפני ואחרי


## index.html · 4 שורות

**שורה 988**

- לפני: <div><div class="who">צוות שאפשר לדבר איתו.</div><div class="sub"><b dir="ltr">Grok Bot</b>: <span dir="ltr">PM, Competitor Research, Product Designer</span>.<br>בפגישה, ב־Jira, ב־Figma. פותח את <span dir="ltr">Claude Code</span> אצלי ב־Mac.</div></div></div>
- אחרי: <div><div class="who">צוות שאפשר לדבר איתו.</div><div class="sub"><b dir="ltr">Grok Bot</b>: <span dir="ltr">PM, Competitor Research, Product Designer</span>.<br>בפגישה, ב־Linear, ב־Figma. פותח את <span dir="ltr">Claude Code</span> אצלי ב־Mac.</div></div></div>

**שורה 995**

- לפני: … שם אני רואה את כל הצוות ומדבר איתו: PM שמנהל הכל, Competitor Research ו-Product Designer. הם בפגישה, ב-Jira וב-Figma, וה-PM הוא שפותח את Claude Code אצלי ב-Mac.</p><p><b>2. הכוח.</b> Claude Code. הוא בונה ובודק את עצמו, בלולאה של חושב, פועל, בודק. סוכן משנה אחד קורא את הקוד, ואחד משתמש במסך.</p><p><b>3. ההחלטה.</b> אני, בשלושה שערים.</p><p>כלל האצבע: מה שחוזר על עצמו הולך לצוות …
- אחרי: … שם אני רואה את כל הצוות ומדבר איתו: PM שמנהל הכל, Competitor Research ו-Product Designer. הם בפגישה, ב-Linear וב-Figma, וה-PM הוא שפותח את Claude Code אצלי ב-Mac.</p><p><b>2. הכוח.</b> Claude Code. הוא בונה ובודק את עצמו, בלולאה של חושב, פועל, בודק. סוכן משנה אחד קורא את הקוד, ואחד משתמש במסך.</p><p><b>3. ההחלטה.</b> אני, בשלושה שערים.</p><p>כלל האצבע: מה שחוזר על עצמו הולך לצו …

**שורה 1186**

- לפני: <p>הודעת <span dir="ltr">Slack</span> אחת מגיעה למפתח. הטיקט ב־<span dir="ltr">Jira</span> עובר ל־<span dir="ltr">Approved</span>.</p>
- אחרי: <p>הודעת <span dir="ltr">Slack</span> אחת מגיעה למפתח. הטיקט ב־<span dir="ltr">Linear</span> עובר ל־<span dir="ltr">Approved</span>.</p>

**שורה 1190**

- לפני: [notes] <p>רק אחרי ה"כן" שלי, הבוט שולח למפתח הודעה אחת ב-Slack, והטיקט ב-Jira מתעדכן.</p><p>ההודעה לא יוצאת אוטומטית בלי השער.</p><p><b>קליק בסוף הסרטון:</b> כן.</p></aside>
- אחרי: [notes] <p>רק אחרי ה"כן" שלי, הבוט שולח למפתח הודעה אחת ב-Slack, והטיקט ב-Linear מתעדכן.</p><p>ההודעה לא יוצאת אוטומטית בלי השער.</p><p><b>קליק בסוף הסרטון:</b> כן.</p></aside>

## BRIEF.md · 7 שורות

**שורה 144**

- לפני: - **Claude Code זוכר בין sessions, מריץ משימות מתוזמנות ומפעיל סוכני משנה.** הוא גם מתחבר ל-Slack, ל-Jira ול-Figma. לכן לא כותבים שהוא "לא זוכר", "לא פועל לבד" או "לא עובד כצוות".
- אחרי: - **Claude Code זוכר בין sessions, מריץ משימות מתוזמנות ומפעיל סוכני משנה.** הוא גם מתחבר ל-Slack, ל-Linear ול-Figma. לכן לא כותבים שהוא "לא זוכר", "לא פועל לבד" או "לא עובד כצוות".

**שורה 186**

- לפני: - **טקסט על שקף** בעברית, משפט קצר (דניאל החליט ב-21.11, לילה; קודם היה באנגלית). **הערות לדובר** בעברית מדוברת. שמות של כלים ומונחים נשארים באנגלית: Claude Code, Grok Bot, PM, PR, pull request, repo, preview, Figma, Slack, Jira, Skill, Gate Card, G0/G1/G2, ושמות הפיצ'רים.
- אחרי: - **טקסט על שקף** בעברית, משפט קצר (דניאל החליט ב-21.11, לילה; קודם היה באנגלית). **הערות לדובר** בעברית מדוברת. שמות של כלים ומונחים נשארים באנגלית: Claude Code, Grok Bot, PM, PR, pull request, repo, preview, Figma, Slack, Linear, Skill, Gate Card, G0/G1/G2, ושמות הפיצ'רים.

**שורה 233**

- לפני: - **לרשום חותמות זמן** לכל מעבר שלב של כל פיצ'ר, ולכל רגע שדניאל נכנס לשער ויוצא ממנו. Slack, Jira ו-GitHub נותנים את רובן. מזה נבנה ציר הזמן של שקף 25.
- אחרי: - **לרשום חותמות זמן** לכל מעבר שלב של כל פיצ'ר, ולכל רגע שדניאל נכנס לשער ויוצא ממנו. Slack, Linear ו-GitHub נותנים את רובן. מזה נבנה ציר הזמן של שקף 25.

**שורה 238**

- לפני: - **חדר אחד, לא שלושה.** כל הבוטים יושבים כצוות קבוע בחדר אחד ב-Grok Bot, "Product Team". שלושת הפיצ'רים הם שלושה טיקטים ב-Jira, לא שלושה חדרים. שלושה חדרים יקרים יותר ורועשים יותר בווידאו.
- אחרי: - **חדר אחד, לא שלושה.** כל הבוטים יושבים כצוות קבוע בחדר אחד ב-Grok Bot, "Product Team". שלושת הפיצ'רים הם שלושה טיקטים ב-Linear, לא שלושה חדרים. שלושה חדרים יקרים יותר ורועשים יותר בווידאו.

**שורה 247**

- לפני: - **כלל תגים בחדר:** כל הודעה מתחילה בתג הטיקט, למשל `[KAN-8 Help Center]`. בעריכה לכל טיקט צבע משלו, אותו צבע בשלושת האזורים של V4. את המקביליות מראה לוח ה-Jira; החדר מופיע רק בזום קצר ברגע של שער.
- אחרי: - **כלל תגים בחדר:** כל הודעה מתחילה בתג הטיקט, למשל `[DAS-5 Help Center]`. בעריכה לכל טיקט צבע משלו, אותו צבע בשלושת האזורים של V4. את המקביליות מראה לוח ה-Linear; החדר מופיע רק בזום קצר ברגע של שער.

**שורה 254**

- לפני: - **מוכן מראש:** הנוסח של שלושת הטיקטים (ב-`demo-kit/tickets/`; ב-Jira ה-PM bot יוצר אותם בצילום), הפרומפטים לשלושת ה-sessions, תסריט קצר לפגישה, תיאור פריימי הכיוון ל-G1, mock data ב-repo (מאמרי Help Center, נתונים לייצוא, מצב ריק שאפשר להגיע אליו) ו-`CLAUDE.md`.
- אחרי: - **מוכן מראש:** הנוסח של שלושת הטיקטים (ב-`demo-kit/tickets/`; ב-Linear ה-PM bot יוצר אותם בצילום), הפרומפטים לשלושת ה-sessions, תסריט קצר לפגישה, תיאור פריימי הכיוון ל-G1, mock data ב-repo (מאמרי Help Center, נתונים לייצוא, מצב ריק שאפשר להגיע אליו) ו-`CLAUDE.md`.

**שורה 377**

- לפני: (new line)
- אחרי: 13. 2026-11-23: switched Jira -> Linear (Atlassian connector auth kept failing).

## demo-kit/SHOT-LIST.md · 29 שורות

**שורה 13**

- לפני: … ‏16:9) ב-**2560×1440 טבעי, 60Hz** (עודכן 23.11: ‏1920×1080 נראה מטושטש על הפאנל). ה-MacBook משמש כמסך שני: עליו מוקלטים Jira והחדר בזמן הריצה הארוכה. מצלמים לפי סדר הסיפור, V1→V2→V3, ואחריהם **הריצה המקבילה האמיתית** (V4), טייק אחד רציף של כ-60 עד 90 דקות עם שעון גלוי. אחריה V6 ו-V7 על ה-PR האמיתי של ה-Help Center. בסוף היום מצלמים את V3b ו-V5 בטייק נפרד, בלי push, ומאותו טייק  …
- אחרי: … ‏16:9) ב-**2560×1440 טבעי, 60Hz** (עודכן 23.11: ‏1920×1080 נראה מטושטש על הפאנל). ה-MacBook משמש כמסך שני: עליו מוקלטים Linear והחדר בזמן הריצה הארוכה. מצלמים לפי סדר הסיפור, V1→V2→V3, ואחריהם **הריצה המקבילה האמיתית** (V4), טייק אחד רציף של כ-60 עד 90 דקות עם שעון גלוי. אחריה V6 ו-V7 על ה-PR האמיתי של ה-Help Center. בסוף היום מצלמים את V3b ו-V5 בטייק נפרד, בלי push, ומאותו טיי …

**שורה 28**

- לפני: | MacBook (מסך שני) | נשאר ב-"Default" ‏(1512×982) | עליו Jira והחדר בזמן V4, ומקליטים אותו ב-QuickTime במקביל (§1.4) |
- אחרי: | MacBook (מסך שני) | נשאר ב-"Default" ‏(1512×982) | עליו Linear והחדר בזמן V4, ומקליטים אותו ב-QuickTime במקביל (§1.4) |

**שורה 34**

- לפני: - החיסרון: הממשק קטן יותר ביחס לפריים, ואין מסך שני ל-Jira בזמן V4.
- אחרי: - החיסרון: הממשק קטן יותר ביחס לפריים, ואין מסך שני ל-Linear בזמן V4.

**שורה 51**

- לפני: - **QuickTime → New Screen Recording → Record Entire Screen → MacBook display**: ‏Jira board וחדר ה-Grok. מזה העורך בונה את חלק הטיקט בכל עמודה.
- אחרי: - **QuickTime → New Screen Recording → Record Entire Screen → MacBook display**: ‏Linear board וחדר ה-Grok. מזה העורך בונה את חלק הטיקט בכל עמודה.

**שורה 71**

- לפני: - מחוברים בפרופיל הזה: GitHub ‏(danielboaron23), ‏Jira ‏(sworkspace-14640988), ‏Figma, ‏Slack ‏("Design AI Demo", דרך הדפדפן, כי אפליקציית Slack לא מותקנת), ו-**Vercel**. ה-previews מוגנים, ובלי התחברות רואים מסך login במקום ה-preview.
- אחרי: - מחוברים בפרופיל הזה: GitHub ‏(danielboaron23), ‏Linear ‏(workspace "dashboard new"), ‏Figma, ‏Slack ‏("Design AI Demo", דרך הדפדפן, כי אפליקציית Slack לא מותקנת), ו-**Vercel**. ה-previews מוגנים, ובלי התחברות רואים מסך login במקום ה-preview.

**שורה 109**

- לפני: - [ ] ⚠️ ההחלטה על הטיקטים (החלטה 2) התקבלה ובוצעה ב-UI של Jira.
- אחרי: - [ ] ⚠️ ההחלטה על הטיקטים (החלטה 2) התקבלה ובוצעה ב-UI של Linear.

**שורה 120**

- לפני: - [ ] Jira במצב שנקבע (החלטה 2). הלוח פתוח **לא מסונן**, כדי ש-KAN-1 עד KAN-7 ימלאו אותו (דניאל, 22.11).
- אחרי: - [ ] Linear במצב שנקבע (החלטה 2). הלוח פתוח **לא מסונן**, כדי ש-KAN-1 עד KAN-7 ימלאו אותו (דניאל, 22.11).

**שורה 123**

- לפני: 1. Jira board: https://sworkspace-14640988.atlassian.net/jira/software/projects/KAN/boards/1
- אחרי: 1. Linear board, team DAS: `LINEAR_BOARD_LINK`

**שורה 145**

- לפני: | מצב פתיחה | Jira במצב שנקבע בהחלטה 2. אם בחרו באפשרות A, אין עדיין טיקטים של הדמו. הלוח פתוח על ה-MacBook. Zoom פתוח על ה-Dell, ‏Speaker view, והמצלמה של דניאל פעילה. ה-PM bot מחובר לשיחה ושותק. החדר ריק מהודעות של הדמו |
- אחרי: | מצב פתיחה | Linear במצב שנקבע בהחלטה 2. אם בחרו באפשרות A, אין עדיין טיקטים של הדמו. הלוח פתוח על ה-MacBook. Zoom פתוח על ה-Dell, ‏Speaker view, והמצלמה של דניאל פעילה. ה-PM bot מחובר לשיחה ושותק. החדר ריק מהודעות של הדמו |

**שורה 147**

- לפני: | על המסך | Dell: חלון Zoom (שני משתתפים, ו-agenda משותפת כשמדברים עליה). MacBook: לוח Jira, מוקלט ב-QuickTime. בסוף: מסך הטלפון |
- אחרי: | על המסך | Dell: חלון Zoom (שני משתתפים, ו-agenda משותפת כשמדברים עליה). MacBook: לוח Linear, מוקלט ב-QuickTime. בסוף: מסך הטלפון |

**שורה 149**

- לפני: … חלטות ("…במקביל, לא אחד אחרי השני"), 2:20 הסיכום של ה-PM ("…אני פותח אותם עכשיו…"). **תוך כדי המשפט** הטיקטים מופיעים ב-Jira על ה-MacBook. אחר כך דניאל אומר "מעולה. תודה." **השורות של דניאל הן כיוון, לא שינון.** מיד אחרי השיחה: הקלטת מסך ב-iPhone של הסיכום ושל הטיקטים באפליקציית Grok Bot | …
- אחרי: … חלטות ("…במקביל, לא אחד אחרי השני"), 2:20 הסיכום של ה-PM ("…אני פותח אותם עכשיו…"). **תוך כדי המשפט** הטיקטים מופיעים ב-Linear על ה-MacBook. אחר כך דניאל אומר "מעולה. תודה." **השורות של דניאל הן כיוון, לא שינון.** מיד אחרי השיחה: הקלטת מסך ב-iPhone של הסיכום ושל הטיקטים באפליקציית Grok Bot | …

**שורה 154**

- לפני: | איפוס לטייק חוזר | **יצירת הטיקטים היא אירוע של פעם אחת.** ממליץ על חזרה אחת עם כל הדיבור **בלי יצירה** (ה-PM אומר את המשפט ולא יוצר), ורק בטייק האחרון יוצרים. אם צריך טייק נוסף אחרי שכבר נוצרו טיקטים: דניאל מוחק אותם ב-UI. Jira לא ממחזר מפתחות, אז המספר עולה, והתגים, הפרומפטים וכותרות הפאנלים צריכים להתעדכן |
- אחרי: | איפוס לטייק חוזר | **יצירת הטיקטים היא אירוע של פעם אחת.** ממליץ על חזרה אחת עם כל הדיבור **בלי יצירה** (ה-PM אומר את המשפט ולא יוצר), ורק בטייק האחרון יוצרים. אם צריך טייק נוסף אחרי שכבר נוצרו טיקטים: דניאל מוחק אותם ב-UI. Linear לא ממחזר מפתחות, אז המספר עולה, והתגים, הפרומפטים וכותרות הפאנלים צריכים להתעדכן |

**שורה 164**

- לפני: | מי עושה מה | **Competitor Research**: ‏`[KAN-8 Help Center]` מראה איך אחרים פתרו, **רק מה שהוא באמת מוצא**. **ה-PM**: מציע היקף שכולל טופס "צור קשר". **דניאל**: עונה "לא" עם הנימוק. ה-PM מוציא את הטופס מההיקף, ואז עובר ל-KAN-9 ול-KAN-10 |
- אחרי: | מי עושה מה | **Competitor Research**: ‏`[DAS-5 Help Center]` מראה איך אחרים פתרו, **רק מה שהוא באמת מוצא**. **ה-PM**: מציע היקף שכולל טופס "צור קשר". **דניאל**: עונה "לא" עם הנימוק. ה-PM מוציא את הטופס מההיקף, ואז עובר ל-DAS-6 ול-DAS-7 |

**שורה 166**

- לפני: | ⏱ / ⏩ | ההודעה של דניאל וה"לא" באמת, בזמן אמת. המתנה לבוטים מואצת ⏩. ההודעות של KAN-9 ו-KAN-10 נחתכות החוצה |
- אחרי: | ⏱ / ⏩ | ההודעה של דניאל וה"לא" באמת, בזמן אמת. המתנה לבוטים מואצת ⏩. ההודעות של DAS-6 ו-DAS-7 נחתכות החוצה |

**שורה 167**

- לפני: | 🎯 | ההודעה "לא." של דניאל, ומיד אחריה "טופס יוצא מההיקף. עדכנתי את KAN-8." |
- אחרי: | 🎯 | ההודעה "לא." של דניאל, ומיד אחריה "טופס יוצא מההיקף. עדכנתי את DAS-5." |

**שורה 197**

- לפני: | על המסך | **Dell:** חלון iTerm אחד עם שלושה פאנלים: "KAN-8 · Help Center", "KAN-9 · Download", "KAN-10 · Empty results". שורת התפריטים **גלויה**, עם שעון ושניות. **MacBook:** חצי שמאלי Jira board, וחצי ימני חדר "Product Team", מוקלט ב-QuickTime. **iPhone:** הקלטת מסך של דניאל כשהוא מאשר מהטלפון. זה גם חומר לשקף 29 |
- אחרי: | על המסך | **Dell:** חלון iTerm אחד עם שלושה פאנלים: "DAS-5 · Help Center", "DAS-6 · Download", "DAS-7 · Empty results". שורת התפריטים **גלויה**, עם שעון ושניות. **MacBook:** חצי שמאלי Linear board, וחצי ימני חדר "Product Team", מוקלט ב-QuickTime. **iPhone:** הקלטת מסך של דניאל כשהוא מאשר מהטלפון. זה גם חומר לשקף 29 |

**שורה 199**

- לפני: | מדרגים את ההתחלות (BRIEF §9) | KAN-8 מתחיל ב-T+0. ‏KAN-9 מתחיל כש-KAN-8 מציג תוכנית, בערך T+2 דקות. ‏KAN-10 מתחיל בערך T+4. כך בכל רגע כל פאנל נמצא בשלב אחר, וקל לקרוא את המסך |
- אחרי: | מדרגים את ההתחלות (BRIEF §9) | DAS-5 מתחיל ב-T+0. ‏DAS-6 מתחיל כש-DAS-5 מציג תוכנית, בערך T+2 דקות. ‏DAS-7 מתחיל בערך T+4. כך בכל רגע כל פאנל נמצא בשלב אחר, וקל לקרוא את המסך |

**שורה 200**

- לפני: … ת Screen Studio ואת שתי הקלטות ה-QuickTime, ומוחאים כף מול השעון. 2) ה-PM מריץ את `rec3-iterm.sh`. 3) מדביקים את פרומפט KAN-8, ‏Claude מציג תוכנית, וה-PM שולח אותה לדניאל. 4) דניאל עונה "go" בטלפון, וה-PM מקליד "go". 5) אותו דבר עם KAN-9 ו-KAN-10, בהפרש. 6) הבנייה רצה. בניסוי, ה-Help Center לקח בערך 20 דקות מהפרומפט ועד ה-commit (13:44 עד 14:04, ‏22.11). 7) ה-subagents רצים. 8) …
- אחרי: … ת Screen Studio ואת שתי הקלטות ה-QuickTime, ומוחאים כף מול השעון. 2) ה-PM מריץ את `rec3-iterm.sh`. 3) מדביקים את פרומפט DAS-5, ‏Claude מציג תוכנית, וה-PM שולח אותה לדניאל. 4) דניאל עונה "go" בטלפון, וה-PM מקליד "go". 5) אותו דבר עם DAS-6 ו-DAS-7, בהפרש. 6) הבנייה רצה. בניסוי, ה-Help Center לקח בערך 20 דקות מהפרומפט ועד ה-commit (13:44 עד 14:04, ‏22.11). 7) ה-subagents רצים. 8)  …

**שורה 205**

- לפני: | איפוס | ⚠️ **פעולות גלויות, רק אחרי "כן" של דניאל.** סוגרים את שלושת ה-PRs בלי merge, ומוחקים את ה-branches המרוחקים (אחרי שמגבים אותם ל-`backup/take1-*`). ‏`git worktree remove --force ~/shadcn-admin-kan{8,9,10}` ‏+ `git branch -D feat/help-center feat/download-report feat/empty-states`. מחזירים את הטיקטים ל-To Do (transition id 11) |
- אחרי: | איפוס | ⚠️ **פעולות גלויות, רק אחרי "כן" של דניאל.** סוגרים את שלושת ה-PRs בלי merge, ומוחקים את ה-branches המרוחקים (אחרי שמגבים אותם ל-`backup/take1-*`). ‏`git worktree remove --force ~/shadcn-admin-kan{8,9,10}` ‏+ `git branch -D feat/help-center feat/download-report feat/empty-states`. מחזירים את הטיקטים ל-Todo (transition id 11) |

**שורה 213**

- לפני: | מצב פתיחה | ה-PR של ה-Help Center מתוך V4 פתוח (כנראה #14), ה-CI ירוק, ה-preview ב-Vercel מוכן, ו-Chrome "REC" מחובר ל-Vercel. ה-session של KAN-8 עדיין חי בפאנל |
- אחרי: | מצב פתיחה | ה-PR של ה-Help Center מתוך V4 פתוח (כנראה #14), ה-CI ירוק, ה-preview ב-Vercel מוכן, ו-Chrome "REC" מחובר ל-Vercel. ה-session של DAS-5 עדיין חי בפאנל |

**שורה 214**

- לפני: | על המסך | Dell, בשלושה שלבים: א) Chrome מפוצל, Figma (כיוון B) משמאל וה-preview מימין. ב) GitHub, לשונית Files או Conversation, עם ההערה. ג) iTerm, הפאנל של KAN-8 **מוגדל לכל החלון** (Cmd+Shift+Enter), עם התיקון. ואחר כך שוב ה-preview |
- אחרי: | על המסך | Dell, בשלושה שלבים: א) Chrome מפוצל, Figma (כיוון B) משמאל וה-preview מימין. ב) GitHub, לשונית Files או Conversation, עם ההערה. ג) iTerm, הפאנל של DAS-5 **מוגדל לכל החלון** (Cmd+Shift+Enter), עם התיקון. ואחר כך שוב ה-preview |

**שורה 230**

- לפני: | על המסך | Dell: ‏Slack ב-Chrome, בערוץ #dev-handoff. אחר כך לוח ה-Jira |
- אחרי: | על המסך | Dell: ‏Slack ב-Chrome, בערוץ #dev-handoff. אחר כך לוח ה-Linear |

**שורה 232**

- לפני: | ⏱ / ⏩ | ההודעה נוחתת בזמן אמת. ב-Jira מרעננים את הלוח אחרי המעבר (לוח team-managed לא תמיד מתעדכן לבד), והעורך חותך את הרענון |
- אחרי: | ⏱ / ⏩ | ההודעה נוחתת בזמן אמת. ב-Linear מרעננים את הלוח אחרי המעבר (לוח team-managed לא תמיד מתעדכן לבד), והעורך חותך את הרענון |

**שורה 238**

- לפני: | ומיד אחר כך (לא מצולם, נרשם) | G2 אמיתי גם ל-KAN-9 ול-KAN-10: דניאל פותח את ה-preview של כל אחד, וה-PM מעביר אותם ל-Approved. בלי זה אין מספר "ready for dev" לשקף 28. אפשר להקליט את ה-MacBook כ-B-roll |
- אחרי: | ומיד אחר כך (לא מצולם, נרשם) | G2 אמיתי גם ל-DAS-6 ול-DAS-7: דניאל פותח את ה-preview של כל אחד, וה-PM מעביר אותם ל-Approved. בלי זה אין מספר "ready for dev" לשקף 28. אפשר להקליט את ה-MacBook כ-B-roll |

**שורה 248**

- לפני: | על המסך | Dell: משמאל iTerm עם פאנל יחיד, ‏18pt, ‏960 נקודות, עם הכותרת "KAN-8 · Help Center". מימין Chrome "REC" על `localhost:5183/help-center` |
- אחרי: | על המסך | Dell: משמאל iTerm עם פאנל יחיד, ‏18pt, ‏960 נקודות, עם הכותרת "DAS-5 · Help Center". מימין Chrome "REC" על `localhost:5183/help-center` |

**שורה 283**

- לפני: **מי רושם:** ה-PM bot, אוטומטית בזמן הריצה. דניאל לא רושם. אחרי הריצה מאמתים מול ההיסטוריה של Jira, ה-timeline של PRs ב-GitHub, ו-Slack.
- אחרי: **מי רושם:** ה-PM bot, אוטומטית בזמן הריצה. דניאל לא רושם. אחרי הריצה מאמתים מול ההיסטוריה של Linear, ה-timeline של PRs ב-GitHub, ו-Slack.

**שורה 292**

- לפני: | `source` | jira / github / slack / terminal / room / take-log |
- אחרי: | `source` | linear / github / slack / terminal / room / take-log |

**שורה 313**

- לפני: | 7 | **V7** ‏Slack ו-Jira, ואחר כך G2 של KAN-9 ו-KAN-10 (לא מצולם, נרשם) | 30 דק' | סוף הריצה: ה-Approved האחרון |
- אחרי: | 7 | **V7** ‏Slack ו-Linear, ואחר כך G2 של DAS-6 ו-DAS-7 (לא מצולם, נרשם) | 30 דק' | סוף הריצה: ה-Approved האחרון |

**שורה 438**

- לפני: (new line)
- אחרי: - 2026-11-23: switched Jira -> Linear (Atlassian connector auth kept failing).

## demo-kit/RUN-SHEET.md · 8 שורות

**שורה 17**

- לפני: **כלל התגית:** כל הודעה של בוט בחדר מתחילה בתגית הטיקט, למשל `[KAN-8 Help Center]`, `[KAN-9 Download]`, `[KAN-10 Empty states]`.
- אחרי: **כלל התגית:** כל הודעה של בוט בחדר מתחילה בתגית הטיקט, למשל `[DAS-5 Help Center]`, `[DAS-6 Download]`, `[DAS-7 Empty states]`.

**שורה 18**

- לפני: **מה מראה את המקביליות:** V4, בסוף ההרצאה: עמודה לכל פיצ'ר (Help Center, Download button, Empty results), בכל עמודה הטרמינל והטיקט שלה, ושעון אחד. לוח ה-Jira נשאר חומר גלם להקלטה. את החדר רואים רק בזומים קצרים ברגעי השער.
- אחרי: **מה מראה את המקביליות:** V4, בסוף ההרצאה: עמודה לכל פיצ'ר (Help Center, Download button, Empty results), בכל עמודה הטרמינל והטיקט שלה, ושעון אחד. לוח ה-Linear נשאר חומר גלם להקלטה. את החדר רואים רק בזומים קצרים ברגעי השער.

**שורה 61**

- לפני: - [ ] הטיקטים לא קיימים ב-Jira לפני הצילום (הוחלט 21.11, 18:42: KAN-8, KAN-9 ו-KAN-10, שנוצרו מראש, נמחקים). הנוסח נשאר ב-`tickets/01-03`, וה-PM bot יוצר מהם את הטיקטים מול המצלמה, בפרויקט KAN עם התווית `design-ai-8-demo`.
- אחרי: - [ ] הטיקטים לא קיימים ב-Linear לפני הצילום (הוחלט 21.11, 18:42: DAS-5, DAS-6 ו-DAS-7, שנוצרו מראש, נמחקים). הנוסח נשאר ב-`tickets/01-03`, וה-PM bot יוצר מהם את הטיקטים מול המצלמה, בצוות DAS עם התווית `design-ai-8-demo`.

**שורה 62**

- לפני: - [ ] Jira לא ממחזר מפתחות: הטיקטים החדשים יקבלו מספרים חדשים, לא KAN-8/9/10. אחרי שהבוט יוצר אותם, מעדכנים לפי המספרים החדשים את התגיות בחדר, את הקישורים ב-`tickets/` ואת הפרומפטים.
- אחרי: - [ ] Linear לא ממחזר מפתחות: הטיקטים החדשים יקבלו מספרים חדשים, לא DAS-5/6/7. אחרי שהבוט יוצר אותם, מעדכנים לפי המספרים החדשים את התגיות בחדר, את הקישורים ב-`tickets/` ואת הפרומפטים.

**שורה 71**

- לפני: - [ ] לוח ה-Jira פתוח ומסונן לתווית `design-ai-8-demo`, כך שרואים את שלושת הטיקטים זזים.
- אחרי: - [ ] לוח ה-Linear פתוח ומסונן לתווית `design-ai-8-demo`, כך שרואים את שלושת הטיקטים זזים.

**שורה 76**

- לפני: - [ ] ב-Jira החיפוש `project = KAN AND labels = design-ai-8-demo` לא מחזיר כלום: הטיקטים לא קיימים לפני הטייק.
- אחרי: - [ ] ב-Linear, בצוות DAS, הסינון לפי התווית `design-ai-8-demo` לא מחזיר כלום: הטיקטים לא קיימים לפני הטייק.

**שורה 77**

- לפני: - [ ] ה-PM bot מוכן ליצור את שלושת הטיקטים בסוף ה-Zoom מתוך `tickets/01-03` (פרויקט KAN, תווית `design-ai-8-demo`). אחרי היצירה הלוח המסונן לתווית מראה שלושה כרטיסים.
- אחרי: - [ ] ה-PM bot מוכן ליצור את שלושת הטיקטים בסוף ה-Zoom מתוך `tickets/01-03` (צוות DAS, תווית `design-ai-8-demo`). אחרי היצירה הלוח המסונן לתווית מראה שלושה כרטיסים.

**שורה 117**

- לפני: (new line)
- אחרי: 5. 2026-11-23: switched Jira -> Linear (Atlassian connector auth kept failing).

## demo-kit/README.md · 1 שורות

**שורה 16**

- לפני: | `tickets/` | הנוסח של שלושת הטיקטים. הם לא קיימים ב-Jira לפני הצילום: ה-PM bot יוצר אותם מכאן מול המצלמה |
- אחרי: | `tickets/` | הנוסח של שלושת הטיקטים. הם לא קיימים ב-Linear לפני הצילום: ה-PM bot יוצר אותם מכאן מול המצלמה |

## demo-kit/figma-direction.md · 4 שורות

**שורה 3**

- לפני: In the run, the **Product Designer** bot in the "Product Team" room makes these directions in Figma and writes the UX copy. Daniel picks one per feature (and may adjust it by hand). Every bot message about a feature starts with its tag, e.g. `[KAN-8 Help Center]`.
- אחרי: In the run, the **Product Designer** bot in the "Product Team" room makes these directions in Figma and writes the UX copy. Daniel picks one per feature (and may adjust it by hand). Every bot message about a feature starts with its tag, e.g. `[DAS-5 Help Center]`.

**שורה 11**

- לפני: ## 1. Help Center (KAN-8) · `FIGMA_LINK_HELP_CENTER`
- אחרי: ## 1. Help Center (DAS-5) · `FIGMA_LINK_HELP_CENTER`

**שורה 17**

- לפני: ## 2. Download report (KAN-9) · `FIGMA_LINK_DOWNLOAD`
- אחרי: ## 2. Download report (DAS-6) · `FIGMA_LINK_DOWNLOAD`

**שורה 23**

- לפני: ## 3. Empty states (KAN-10) · `FIGMA_LINK_EMPTY_STATES`
- אחרי: ## 3. Empty states (DAS-7) · `FIGMA_LINK_EMPTY_STATES`

---

# סבב שני: כל השורות

## demo-kit/prompts/01-help-center.md · 6 שורות

**שורה 5**

- לפני: Implement Jira ticket KAN-8: "Help Center: searchable articles by category".
- אחרי: Implement Linear ticket DAS-5: "Help Center: searchable articles by category".

**שורה 20**

- לפני: 8. Commit (Conventional Commits), push the branch and open ONE pull request to `main` titled "feat: help center with searchable articles (KAN-8)". Do not merge.
- אחרי: 8. Commit (Conventional Commits), push the branch and open ONE pull request to `main` titled "feat: help center with searchable articles (DAS-5)". Do not merge.

**שורה 23**

- לפני: - Ticket: KAN-8, https://sworkspace-14640988.atlassian.net/browse/KAN-8 (full text below).
- אחרי: - Ticket: DAS-5, `LINEAR_LINK_DAS_5` (full text below).

**שורה 29**

- לפני: # KAN-8 · Help Center: searchable articles by category
- אחרי: # DAS-5 · Help Center: searchable articles by category

**שורה 31**

- לפני: **Jira:** https://sworkspace-14640988.atlassian.net/browse/KAN-8
- אחרי: **Linear:** `LINEAR_LINK_DAS_5`

**שורה 58**

- לפני: ## What & why  (2-3 lines + KAN-8)
- אחרי: ## What & why  (2-3 lines + DAS-5)

## demo-kit/prompts/02-download-report.md · 6 שורות

**שורה 5**

- לפני: Implement Jira ticket KAN-9: "Dashboard: make the Download button export the report".
- אחרי: Implement Linear ticket DAS-6: "Dashboard: make the Download button export the report".

**שורה 20**

- לפני: 8. Commit (Conventional Commits), push the branch and open ONE pull request to `main` titled "feat: download dashboard report as CSV (KAN-9)". Do not merge.
- אחרי: 8. Commit (Conventional Commits), push the branch and open ONE pull request to `main` titled "feat: download dashboard report as CSV (DAS-6)". Do not merge.

**שורה 23**

- לפני: - Ticket: KAN-9, https://sworkspace-14640988.atlassian.net/browse/KAN-9 (full text below).
- אחרי: - Ticket: DAS-6, `LINEAR_LINK_DAS_6` (full text below).

**שורה 29**

- לפני: # KAN-9 · Dashboard: make the Download button export the report
- אחרי: # DAS-6 · Dashboard: make the Download button export the report

**שורה 31**

- לפני: **Jira:** https://sworkspace-14640988.atlassian.net/browse/KAN-9
- אחרי: **Linear:** `LINEAR_LINK_DAS_6`

**שורה 57**

- לפני: ## What & why  (2-3 lines + KAN-9)
- אחרי: ## What & why  (2-3 lines + DAS-6)

## demo-kit/prompts/03-empty-states.md · 6 שורות

**שורה 5**

- לפני: Implement Jira ticket KAN-10: "Tables: real empty states instead of 'No results.'".
- אחרי: Implement Linear ticket DAS-7: "Tables: real empty states instead of 'No results.'".

**שורה 20**

- לפני: 8. Commit (Conventional Commits), push the branch and open ONE pull request to `main` titled "feat: empty states for tasks and users tables (KAN-10)". Do not merge.
- אחרי: 8. Commit (Conventional Commits), push the branch and open ONE pull request to `main` titled "feat: empty states for tasks and users tables (DAS-7)". Do not merge.

**שורה 23**

- לפני: - Ticket: KAN-10, https://sworkspace-14640988.atlassian.net/browse/KAN-10 (full text below).
- אחרי: - Ticket: DAS-7, `LINEAR_LINK_DAS_7` (full text below).

**שורה 29**

- לפני: # KAN-10 · Tables: real empty states instead of "No results."
- אחרי: # DAS-7 · Tables: real empty states instead of "No results."

**שורה 31**

- לפני: **Jira:** https://sworkspace-14640988.atlassian.net/browse/KAN-10
- אחרי: **Linear:** `LINEAR_LINK_DAS_7`

**שורה 57**

- לפני: ## What & why  (2-3 lines + KAN-10)
- אחרי: ## What & why  (2-3 lines + DAS-7)

## demo-kit/tickets/01-help-center.md · 2 שורות

**שורה 1**

- לפני: # KAN-8 · Help Center: searchable articles by category
- אחרי: # DAS-5 · Help Center: searchable articles by category

**שורה 3**

- לפני: **Jira:** https://sworkspace-14640988.atlassian.net/browse/KAN-8
- אחרי: **Linear:** `LINEAR_LINK_DAS_5`

## demo-kit/tickets/02-download-report.md · 2 שורות

**שורה 1**

- לפני: # KAN-9 · Dashboard: make the Download button export the report
- אחרי: # DAS-6 · Dashboard: make the Download button export the report

**שורה 3**

- לפני: **Jira:** https://sworkspace-14640988.atlassian.net/browse/KAN-9
- אחרי: **Linear:** `LINEAR_LINK_DAS_6`

## demo-kit/tickets/03-empty-states.md · 2 שורות

**שורה 1**

- לפני: # KAN-10 · Tables: real empty states instead of "No results."
- אחרי: # DAS-7 · Tables: real empty states instead of "No results."

**שורה 3**

- לפני: **Jira:** https://sworkspace-14640988.atlassian.net/browse/KAN-10
- אחרי: **Linear:** `LINEAR_LINK_DAS_7`

## demo-kit/meeting/zoom-script.md · 14 שורות

**שורה 4**

- לפני: **הטיקטים:** לא קיימים ב-Jira לפני הצילום. ה-PM bot יוצר אותם בסוף השיחה מתוך הנוסח ב-`tickets/01-03`.
- אחרי: **הטיקטים:** לא קיימים ב-Linear לפני הצילום. ה-PM bot יוצר אותם בסוף השיחה מתוך הנוסח ב-`tickets/01-03`.

**שורה 5**

- לפני: **הצוות:** חדר Grok אחד, "Product Team", עם שלושה בוטים בלבד: PM (מנהל את הכול), Competitor Research ו-Product Designer. שלושת הפיצ'רים הם שלושה טיקטים ב-Jira, לא שלושה חדרים.
- אחרי: **הצוות:** חדר Grok אחד, "Product Team", עם שלושה בוטים בלבד: PM (מנהל את הכול), Competitor Research ו-Product Designer. שלושת הפיצ'רים הם שלושה טיקטים ב-Linear, לא שלושה חדרים.

**שורה 6**

- לפני: **כלל החדר:** כל הודעה של בוט בחדר מתחילה בתגית הטיקט, למשל `[KAN-8 Help Center]`.
- אחרי: **כלל החדר:** כל הודעה של בוט בחדר מתחילה בתגית הטיקט, למשל `[DAS-5 Help Center]`.

**שורה 28**

- לפני: > "מסכם. שלושה טיקטים ב-KAN:
- אחרי: > "מסכם. שלושה טיקטים ב-Linear:

**שורה 34**

- לפני: **על המסך:** תוך כדי המשפט ה-PM bot יוצר את שלושת הטיקטים ב-Jira (פרויקט KAN, תווית `design-ai-8-demo`) מתוך `tickets/01-03`. המשפט נכון כי הטיקטים לא קיימים לפני כן.
- אחרי: **על המסך:** תוך כדי המשפט ה-PM bot יוצר את שלושת הטיקטים ב-Linear (צוות DAS, תווית `design-ai-8-demo`) מתוך `tickets/01-03`. המשפט נכון כי הטיקטים לא קיימים לפני כן.

**שורה 48**

- לפני: **Competitor Research:** `[KAN-8 Help Center]` "ככה אחרים פתרו את זה: חיפוש בראש העמוד, קטגוריות, ולרובם גם טופס 'צור קשר'." *(רק מה שבאמת נמצא בריצה)*
- אחרי: **Competitor Research:** `[DAS-5 Help Center]` "ככה אחרים פתרו את זה: חיפוש בראש העמוד, קטגוריות, ולרובם גם טופס 'צור קשר'." *(רק מה שבאמת נמצא בריצה)*

**שורה 49**

- לפני: **PM:** `[KAN-8 Help Center]` "ההצעה: חיפוש, קטגוריות, מאמרים, ובנוסף טופס 'צור קשר' עם התמיכה. כן?"
- אחרי: **PM:** `[DAS-5 Help Center]` "ההצעה: חיפוש, קטגוריות, מאמרים, ובנוסף טופס 'צור קשר' עם התמיכה. כן?"

**שורה 51**

- לפני: **PM:** `[KAN-8 Help Center]` "טופס יוצא מההיקף. עדכנתי את KAN-8."
- אחרי: **PM:** `[DAS-5 Help Center]` "טופס יוצא מההיקף. עדכנתי את DAS-5."

**שורה 52**

- לפני: **PM:** `[KAN-9 Download]` "CSV בלבד, כמו בפגישה. כן?"
- אחרי: **PM:** `[DAS-6 Download]` "CSV בלבד, כמו בפגישה. כן?"

**שורה 53**

- לפני: **PM:** `[KAN-10 Empty states]` "רכיב אחד ל-Tasks ול-Users, כמו בפגישה. כן?"
- אחרי: **PM:** `[DAS-7 Empty states]` "רכיב אחד ל-Tasks ול-Users, כמו בפגישה. כן?"

**שורה 55**

- לפני: **PM:** `[KAN-8 Help Center]` "מעביר ל-Product Designer לכיוונים ולטקסטים ל-G1." (וכך גם ב-KAN-9 וב-KAN-10)
- אחרי: **PM:** `[DAS-5 Help Center]` "מעביר ל-Product Designer לכיוונים ולטקסטים ל-G1." (וכך גם ב-DAS-6 וב-DAS-7)

**שורה 62**

- לפני: | KAN-8 Help Center | חיפוש, 4 קטגוריות, עמוד מאמר | טופס יצירת קשר (ה"לא" ב-G0), CMS |
- אחרי: | DAS-5 Help Center | חיפוש, 4 קטגוריות, עמוד מאמר | טופס יצירת קשר (ה"לא" ב-G0), CMS |

**שורה 63**

- לפני: | KAN-9 Download | CSV של מה שעל המסך + הודעת אישור | PDF, טווח תאריכים |
- אחרי: | DAS-6 Download | CSV של מה שעל המסך + הודעת אישור | PDF, טווח תאריכים |

**שורה 64**

- לפני: | KAN-10 Empty states | רכיב אחד, Tasks + Users, Clear filters | חשבון חדש בלי נתונים |
- אחרי: | DAS-7 Empty states | רכיב אחד, Tasks + Users, Clear filters | חשבון חדש בלי נתונים |

## demo-kit/meeting/agenda.md · 1 שורות

**שורה 15**

- לפני: **Out of the meeting comes:** a summary on Daniel's phone and 3 new tickets in KAN, created by the PM bot at the end of the call. Right after, in the "Product Team" room: Competitor Research shows how others solved each problem, then the scope check (G0).
- אחרי: **Out of the meeting comes:** a summary on Daniel's phone and 3 new tickets in Linear, created by the PM bot at the end of the call. Right after, in the "Product Team" room: Competitor Research shows how others solved each problem, then the scope check (G0).
