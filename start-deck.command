#!/bin/bash
# Double-click this file to present.
# It starts the deck's own local server (serve.py), keeps the Mac awake while this window
# is open, and opens the deck in Chrome. No internet needed, and the Claude app is not needed.
#
# 14.12.2026: this file always starts a server of its own, on its own port (4181 and up).
# It used to reuse whatever already answered on 4180. That is the port the Claude app's preview
# server uses, and the app can stop that server on its own: on 14.12 it did, mid-rehearsal,
# and the thank-you slide came up without its clip. Port 4180 is never used here.
cd "$(dirname "$0")" || exit 1
ranges() { curl -sI --max-time 2 "http://localhost:$1/index.html" | grep -qi '^accept-ranges'; }
taken()  { lsof -nP -iTCP:$1 -sTCP:LISTEN >/dev/null 2>&1; }

PORT=${DECK_PORT:-4181}
for _ in 1 2 3 4 5 6 7 8; do taken $PORT || break; PORT=$((PORT + 1)); done      # a window of this file left open keeps its port: take the next one
if taken $PORT; then echo "Ports 4181 to 4189 are all taken. Close the other deck windows and try again."; read -r -p "Press Enter to close."; exit 1; fi

python3 serve.py $PORT &
SERVER=$!
for _ in 1 2 3 4 5 6 7 8 9 10; do ranges $PORT && break; sleep 0.5; done
if ! ranges $PORT; then echo "The server did not start. Is python3 installed?"; read -r -p "Press Enter to close."; exit 1; fi
echo "The deck's own server is running on port $PORT."

caffeinate -dims -w $$ &          # no sleep, no screen dimming, until this window closes
URL="http://localhost:$PORT/stage.html"          # the whole show: the opening remarks, then the flight talk
[ -n "$DECK_NO_OPEN" ] || open -a "Google Chrome" "$URL" 2>/dev/null || open "$URL"      # DECK_NO_OPEN=1: start the server only (used when testing this file)

echo
echo "Show:          $URL   (opening remarks, then the flight talk)"
echo "Flight only:   http://localhost:$PORT/index.html"
echo "Clicker check: http://localhost:$PORT/rehearsal/clicker-test.html"
echo
echo "In the deck: click the page once, then F (or the clicker's start button) for full screen. P opens the presenter view."
echo "Keep this window open during the talk. Close it when you are done."
echo
trap 'kill "$SERVER" 2>/dev/null' EXIT HUP INT TERM      # closing this window stops the server with it
wait "$SERVER"
