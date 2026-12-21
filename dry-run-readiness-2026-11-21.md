# בדיקת מוכנות לריצה היבשה · 21.11.2026 (טיוטה חלקית)

> **סטטוס: חלקי.** המק של דניאל לא היה מחובר בזמן הבדיקה (בערך 15:40–16:00 שעון ישראל), אז BRIEF.md ו-index.html לא נקראו מחדש מהדיסק, ובדיקות המק (clone מקומי, `claude`, גרסת git) לא רצו. התנאים למטה לקוחים מ-BRIEF §9/§10 כפי שנקראו ב-14:39 (Task 1c). בדיקה לקריאה בלבד: לא נוצרו branches, worktrees או PRs, לא נדחף כלום ולא שונו הגדרות ב-GitHub או ב-Vercel.

## ה-repo: `danielboaron23/shadcn-admin` (נבדק מ-clone לקריאה בלבד במחשב של Grok Bot)

| בדיקה | ממצא |
|---|---|
| main | ציבורי, ברירת מחדל `main`. ה-commit האחרון `d5578ca` (19.11, 20:39 שעון ישראל). 9 ה-commits האחרונים הם של Cursor Agent מ-19.11, כולם `chore:` של pnpm/CI ואחד "remove course documentation and .spring folder". |
| CI | `ci.yml` (lint, prettier, build) על push ו-PR ל-main. הריצה האחרונה על main **הצליחה** (d5578ca); שתי הקודמות נכשלו. |
| PRs פתוחים | **9**: #3–#10 (`feature/reports/01…08`, 29.4) ו-#2 (`spring-changes-…`, 15.3). |
| Branches מרוחקים | 12 מלבד main (8 reports, 2 spring, `test`). |
| הגנת branch על main | לא ניתנת לבדיקה בלי הרשאה (ה-API מחזיר "Requires authentication"). |
| פיצ'ר 1: Help Center | קיים: `src/routes/_authenticated/help-center/index.tsx` מציג רק `<ComingSoon />`. |
| פיצ'ר 2: כפתור Download | קיים: `src/features/dashboard/index.tsx:40` `<Button>Download</Button>`, בלי onClick. |
| פיצ'ר 3: "No results." | קיים: `src/features/tasks/components/tasks-table.tsx:186` ו-`src/features/users/components/users-table.tsx:183`. |
| חפיפת קבצים | שלושת הפיצ'רים בקבצים שונים, אין חפיפה. |
| `.claude/skills` ו-`CLAUDE.md` | **חסרים** ב-main. |
| `vercel.json` | קיים (rewrite ל-SPA). |

## שירותים

| שירות | ממצא |
|---|---|
| Vercel | אין פרויקט שמחובר ל-repo הזה (סינון לפי repoUrl וחיפוש "shadcn" מחזירים 0) בצוות `danielboaron23s-projects`, שבו 25 פרויקטים אחרים. |
| Jira | אתר `sworkspace-14640988.atlassian.net`. פרויקט אחד: **KAN "studio.os"** (software, simplified), 7 issues מאוקטובר. הסטטוס **"Ready for Dev Review" לא קיים** באתר (הסטטוסים שנראו: To Do, Live). |
| Slack | **אין Slack מחובר** ל-Grok Bot (אין connector מותקן). |
| GitHub (connector) | מחובר. |

## מול התנאים (BRIEF §9, §10)

| תנאי | מצב | הצעד הכי קטן |
|---|---|---|
| שלושת הפיצ'רים מאושרים | **מוכן** (אושרו 21.11) | – |
| תיקיית עבודה נפרדת לכל פיצ'ר (worktree) | **לא נבדק** (המק לא מחובר). git תומך ב-worktree מגרסה 2.5 | כשהמק מחובר: לבדוק `git --version` ו-clone מקומי; אחר כך `git worktree add ../shadcn-admin-f1 -b feat/help-center` ×3 (רק אחרי אישור) |
| clone מקומי + `claude` CLI | **לא נבדק** | להריץ `which claude && claude --version` ולחפש `shadcn-admin` ב-~ |
| כמה sessions לכל פיצ'ר | **צריך החלטה של דניאל** | לבחור 1 או 4 לפיצ'ר (4 = 12 במקביל). ההמלצה: 1 לפיצ'ר בריצה היבשה, ולמדוד |
| דירוג ההתחלות | **מוכן כתוכנית** | לקבוע מי פיצ'ר 1 (Help Center, הפיצ'ר לעומק) |
| חותמות זמן | **חסר** | תבנית טבלה בקובץ ה-dry-run; Jira ו-GitHub נותנים את רובן; Slack לא מחובר ל-Grok Bot |
| מסך נקי להקלטה | **דניאל** | נא לא להפריע + שולחן עבודה ריק לפני ההתחלה |
| מי פותח את ה-sessions (שאלה 1) | **צריך החלטה של דניאל** | להחליט לפני הריצה, משפיע על שקפים 7, 10, 16, 17 |
| Skill ו-`CLAUDE.md` ב-repo (§10) | **חסר** | `CLAUDE.md` קצר ב-main לפני הריצה; ה-Skill עצמו נוצר בתוך ה-PR של הריצה |
| מקור הקומפוננטות (§10) | **צריך החלטה של דניאל** | `@designai/design-system` או `src/components/ui` |
| 9 PRs ישנים (§10) | **צריך "כן" של דניאל** | לסגור את #2–#10 (בלי למחוק branches) |
| 9 ה-commits של Cursor Agent (§10) | **צריך החלטה של דניאל** | סיפור או ניקוי + branch protection |
| Vercel (§10) | **חסר** | לייבא את ה-repo ל-Vercel (Vite) כדי שכל PR יקבל preview; להחליף כותרת ו-og מ-"Shadcn Admin" |
| Jira ל-3 טיקטים | **חלקי** | KAN קיים; להוסיף סטטוס "Ready for Dev Review" ל-workflow (או להשתמש בסטטוס קיים ולעדכן את השקפים) |
| Slack להעברה (V7) | **חסר** | לחבר Slack ל-Grok Bot/לבוטים ולבחור ערוץ ומפתח |
