# הודעות דניאל לחדר Product Team — Design AI 8.0

עותק של SHOT-LIST §14.1 (24.11). דניאל לא נוגע במחשב. בכל תור, Grok Bot שולח את הטקסט המדויק בצ'אט הפרטי + התראה ב-Mac (`cue.sh`). דניאל מדביק בחדר מהטלפון.

**1. G0 — לא לטופס "צור קשר"** (שורה 2, V2). אחרי שה-PM מציע להכניס טופס להיקף של DAS-5. חלון: `rooms "G0 Product Team"`. מקור: SHOT-LIST §V2, "מה דניאל כותב".

```
No. A contact form solves support's problem, not the user's. The user wants an answer, not a queue. Search, categories, and articles. That's it.
```

**2. G0 — כן, שלושתם** (שורה 2, V2). אחרי שההיקף עודכן. חלון: `rooms "G0 Product Team"`. מקור: SHOT-LIST §V2, "כן. שלושתם, ככה."

```
Yes. All three, as scoped.
```

**3. G1 — Help Center** (שורה 3, V3). אחרי שרואים את A / B / C ב-Figma. חלון: קודם `chrome <figma-id> "G1 Figma"`, ואז `rooms "G1 pick"`. מקור: SHOT-LIST §V3 + `figma-direction.md` (תגית `the question first`; בניסוי נבחר B). האות תלויה בחי.

```
Help Center: [B]. The question first. People come here with a question, so search should lead, not a browse-first layout.
```

**4. G1 — Download report** (לפני V4, בחדר). חלון: `rooms "G1 pick"`. מקור: SHOT-LIST §V3 "לאחר מכן" (בניסוי A) + `figma-direction.md` (תגית `one click, one file`). האות תלויה בחי.

```
Download report: [A]. One click, one file. Don't add a menu of options nobody asked for.
```

**5. G1 — Empty states** (לפני V4, בחדר). חלון: `rooms "G1 pick"`. מקור: SHOT-LIST §V3 "לאחר מכן" (בניסוי B) + `figma-direction.md` (תגית `says what happened and what to do`). האות תלויה בחי.

```
Empty states: [B]. It should say what happened and what to do. A plain line in the table still looks broken, and an illustration with two buttons is too much for a search.
```

**6. Go — DAS-5, Help Center** (שורה 5, V4). אחרי שהתוכנית של DAS-5 מוכנה. חלון: `rooms "V4 go"`, ואז `iterm <rec3-id> "V4 go"`. מקור: SHOT-LIST §V4 (סדר הפעולות, Go בהפרש לכל פאנל) + הכיוון שנבחר ב-G1.

```
Go on DAS-5, Help Center. The plan matches the direction we chose — [B], the question first. Start building.
```

**7. Go — DAS-6, Download report** (שורה 5, V4). אחרי שהתוכנית של DAS-6 מוכנה. אותו מעבר חלונות.

```
Go on DAS-6, Download report. The plan matches the direction we chose — [A], one click, one file. Start building.
```

**8. Go — DAS-7, Empty states** (שורה 5, V4). אחרי שהתוכנית של DAS-7 מוכנה. אותו מעבר חלונות.

```
Go on DAS-7, Empty states. The plan matches the direction we chose — [B], it says what happened and what to do. Start building.
```

**9. V6 — הערת ה-review** (שורה 10). אחרי השוואה ל-preview. חלון: `rooms "V6 review comment"`, ואז `chrome <github-id> "V6 review on PR"` כשה-PM מדביק ב-PR. מקור: SHOT-LIST §V6, "Review comment to paste (matches slide #23)". אם ביום הצילום נמצאת בעיה אמיתית אחרת, שולחים לו נוסח חי במקום (V6: "לא מביימים").

```
Every row shows a topic badge, reading time and an arrow. They compete with the title, and the chips above already say the topic. Remove the badge. And add a Skill so this doesn't repeat: never repeat on every row what a filter or header above already shows; next to the title keep one quiet meta item plus the affordance.
```

**10. המשך אחרי התיקון** (שורה 11, אם יש תור). אחרי שהתיקון נחת וה-preview רוענן. חלון: `rooms "PR Review continue"`, ואז חזרה ל-GitHub / לטרמינל לפי המפה. אם אין תור (PR Review וה-PM ממשיכים לבד עד G2), מדלגים. אם ההערה בחי הייתה אחרת, מחליפים את משפט התיקון.

```
The fix looks right. The topic badge is gone, and the Skill is in place so this doesn't repeat. Continue.
```

**11. G2 — מוכן לפיתוח** (שורה 14, V7). רק אחרי שכל ה-checks ירוקים, כולל Security. חלון: `rooms "G2 ready for dev"`. מקור: SHOT-LIST §V7 ("מוכן לפיתוח" / "ready for dev?") + כלל ה-checks מ-§14 שורה 12–14.

```
Ready for development. All checks are green, including Security, the preview matches the direction, and the review comment is fixed.
```

**12. Go — V3b** (שורה 17, טייק נפרד). אחרי שהתוכנית בטרמינל היחיד מוכנה. חלון: `rooms "V3b go"`, ואז `half <iterm-id> <chrome-id> "V3b"`. מקור: כמו הודעה 6, לטייק של ה-Help Center לבד.

```
Go. The plan matches the Help Center direction — [B], the question first. Start building.
```

אם באמצע הבנייה פאנל שואל שאלה (SHOT-LIST §V4, "מה יכול להשתבש"), אין טקסט קבוע: ה-PM שולח לדניאל נוסח חי להדבקה בחדר, עם התראה.

