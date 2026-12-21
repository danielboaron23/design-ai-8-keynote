"""Build the offline folder for a USB stick: Design-AI-8-USB/
It holds the same full-quality stage copy that goes to the private Vercel link (speaker notes and presenter view included),
the deck's own local server, and a double-click launcher for Mac and for Windows. No internet is needed to present from it.

  python3 -I build-usb.py        then copy the folder Design-AI-8-USB to the stick

The launchers need Python 3 on the presenting computer (the server is serve.py; the browser needs byte ranges for the videos).
"""
import os, shutil, subprocess, sys

SRC = os.path.dirname(os.path.abspath(__file__))
STAGE = os.path.join(SRC, "_stage-vercel")
OUT = os.path.join(SRC, "Design-AI-8-USB")
DECK = os.path.join(OUT, "deck")

subprocess.run([sys.executable, "-I", os.path.join(SRC, "build-stage.py")], check=True, stdout=subprocess.DEVNULL)
if os.path.isdir(OUT):
    shutil.rmtree(OUT)
shutil.copytree(STAGE, DECK, ignore=shutil.ignore_patterns(".vercel", ".gitignore", "vercel.json", ".DS_Store"))
shutil.copy2(os.path.join(SRC, "rehearsal", "clicker-test.html"), os.path.join(DECK, "clicker-test.html"))

# the server: the same serve.py, but it listens on this computer only (no firewall question on Windows)
srv = open(os.path.join(SRC, "serve.py"), encoding="utf-8").read()
a = "Server(('', port), Handler).serve_forever()"
assert srv.count(a) == 1
open(os.path.join(DECK, "serve.py"), "w", encoding="utf-8").write(srv.replace(a, "Server(('127.0.0.1', port), Handler).serve_forever()"))

MAC = r'''#!/bin/bash
# Design AI 8.0 · double-click to present (Mac). No internet needed.
# Starts the deck's own small server from this folder, keeps the Mac awake, and opens the show in Chrome.
cd "$(dirname "$0")/deck" || { echo "The folder 'deck' is missing next to this file."; read -r -p "Press Enter to close."; exit 1; }
PORT=4190
if lsof -nP -iTCP:$PORT -sTCP:LISTEN >/dev/null 2>&1; then PORT=4191; fi
if ! python3 --version >/dev/null 2>&1; then
  echo "Python 3 is not installed on this Mac."
  echo "Install it from https://www.python.org/downloads/ (two minutes), then double-click this file again."
  read -r -p "Press Enter to close."; exit 1
fi
python3 serve.py $PORT &
SERVER=$!
trap 'kill $SERVER 2>/dev/null' EXIT
up() { curl -sI --max-time 2 "http://localhost:$PORT/stage.html" | grep -qi '^accept-ranges'; }
for _ in 1 2 3 4 5 6 7 8 9 10 11 12; do up && break; sleep 0.5; done
if ! up; then echo "The server did not start."; read -r -p "Press Enter to close."; exit 1; fi
caffeinate -dims -w $$ &
URL="http://localhost:$PORT/stage.html"
if [ -z "$DECK_NO_OPEN" ]; then open -a "Google Chrome" "$URL" 2>/dev/null || open "$URL"; fi
echo
echo "Show:          $URL   (opening remarks, then the flight talk)"
echo "Clicker check: http://localhost:$PORT/clicker-test.html"
echo
echo "In the show: click the page once, then F for full screen. P opens the presenter view."
echo "KEEP THIS WINDOW OPEN during the talk. Close it when you are done."
echo
wait $SERVER
'''
WIN = "\r\n".join(r'''@echo off
rem Design AI 8.0 - double-click to present (Windows). No internet needed.
rem Starts the deck's own small server from this folder and opens the show in the browser. Needs Python 3.
title Design AI 8.0 - keep this window open
cd /d "%~dp0deck" || (echo The folder "deck" is missing next to this file. & pause & exit /b 1)
set PORT=4190
set PY=
py -3 --version >nul 2>nul && set "PY=py -3"
if not defined PY python --version >nul 2>nul && set "PY=python"
if not defined PY python3 --version >nul 2>nul && set "PY=python3"
if not defined PY goto nopython
start "Design AI 8.0 deck server - do not close" /min %PY% serve.py %PORT%
timeout /t 3 /nobreak >nul
start "" "http://localhost:%PORT%/stage.html"
echo.
echo Show:          http://localhost:%PORT%/stage.html   (opening remarks, then the flight talk)
echo Clicker check: http://localhost:%PORT%/clicker-test.html
echo.
echo Use Chrome. In the show: click the page once, then F for full screen. P opens the presenter view.
echo A second, minimized window is the server. KEEP BOTH WINDOWS OPEN during the talk.
echo When you are done, close both windows.
echo.
pause
exit /b 0
:nopython
echo Python 3 is not installed on this computer.
echo 1. Install it from https://www.python.org/downloads/  (tick "Add python.exe to PATH" in the installer)
echo 2. Double-click this file again.
echo.
pause
exit /b 1
'''.splitlines()) + "\r\n"
README = '''Design AI 8.0 · המצגת להצגה בלי אינטרנט
==========================================

מה יש כאן
---------
START-MAC.command      דאבל-קליק ב-Mac
START-WINDOWS.bat      דאבל-קליק ב-Windows
deck                   המצגת עצמה (לא לפתוח קבצים מתוכה ישירות)

איך מציגים
----------
1. מעתיקים את כל התיקייה למחשב שמציג (לא להציג ישר מהדיסק און קי, זה איטי).
2. דאבל-קליק על קובץ ההפעלה שמתאים למחשב.
3. נפתח חלון שחור קטן, ואחריו הדפדפן עם המצגת. את החלון השחור משאירים פתוח עד סוף ההרצאה.
4. לוחצים פעם אחת על העמוד, ואז F למסך מלא.

מקשים
-----
חץ ימינה / רווח / קליקר    קדימה
חץ שמאלה                   אחורה
F                          מסך מלא
P                          תצוגת מציג בחלון נפרד (הערות, השקף הבא, שעון)
B (בחלון המציג)            מצב מסך במה: אותיות גדולות למסך שמול הבמה, השעון מתחיל לבד
F (בחלון המציג)            מסך מלא לחלון המציג

המצגת היא רצף אחד: דברי הפתיחה, ואחריהם ההרצאה. אחרי השקף האחרון של הפתיחה, הקליק הבא ממשיך להרצאה.

מה צריך במחשב
-------------
- דפדפן Chrome.
- Python 3. ב-Mac הוא בדרך כלל כבר מותקן. ב-Windows מתקינים מ-https://www.python.org/downloads/
  ומסמנים בהתקנה "Add python.exe to PATH". אם חסר, קובץ ההפעלה יגיד את זה.
- לבטל שינה ושומר מסך במחשב למשך ההרצאה (ב-Mac קובץ ההפעלה עושה את זה לבד).

אם macOS חוסם את הקובץ: קליק ימני על START-MAC.command, ואז Open.

בדיקת קליקר: אחרי ההפעלה, לפתוח בדפדפן את הכתובת שמופיעה בחלון השחור ליד "Clicker check".

חשוב
----
- התיקייה כוללת את הערות הדובר. היא מיועדת לדניאל ולטכנאי בלבד, לא להעביר הלאה.
- אין צורך באינטרנט. הכול, כולל הסרטונים, נמצא בתיקייה.
- קובץ ההפעלה ל-Windows לא נבדק על מחשב Windows אמיתי. לבדוק אותו על המחשב של האולם לפני הכנס.

-----
English, short: copy the whole folder to the presenting computer, double-click START-MAC.command or START-WINDOWS.bat,
keep the small window open, use Chrome, press F for full screen and P for the presenter view. Needs Python 3. No internet needed.
'''
open(os.path.join(OUT, "START-MAC.command"), "w", encoding="utf-8", newline="\n").write(MAC)
os.chmod(os.path.join(OUT, "START-MAC.command"), 0o755)
open(os.path.join(OUT, "START-WINDOWS.bat"), "w", encoding="ascii", newline="").write(WIN)
open(os.path.join(OUT, "README.txt"), "w", encoding="utf-8-sig", newline="\r\n").write(README)

size = n = 0
for d, _, fs in os.walk(OUT):
    for f in fs:
        size += os.path.getsize(os.path.join(d, f)); n += 1
print("USB folder:", OUT, "| files:", n, "| %.0f MB" % (size / 1e6))
