#!/usr/bin/env python3
"""Local server for the deck:  python3 serve.py [port]   (default port 4180)

Use this instead of `python3 -m http.server`. That one cannot answer byte-range
requests, so the browser has to keep one connection open for every video it has
started. A browser allows six connections per site; after about six demo clips
nothing else loads (found 25.11.2026: the deck froze after the review clip).

This server answers ranges (so videos stream, seek, and play in Safari and on
iPhone), keeps connections alive, and tells the browser to re-check every file,
so an edit is visible on the next reload.
"""
import os
import re
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

GONE = (BrokenPipeError, ConnectionResetError, ConnectionAbortedError)


class Handler(SimpleHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'
    _left = None

    def send_head(self):
        self._left = None
        path = self.translate_path(self.path)
        m = re.match(r'bytes=(\d*)-(\d*)$', (self.headers.get('Range') or '').strip())
        if not (m and (m.group(1) or m.group(2)) and os.path.isfile(path)):
            return super().send_head()
        size = os.path.getsize(path)
        if m.group(1):
            start = int(m.group(1))
            end = int(m.group(2)) if m.group(2) else size - 1
        else:                                   # "bytes=-N": the last N bytes
            start, end = max(0, size - int(m.group(2))), size - 1
        end = min(end, size - 1)
        if start > end:
            self.send_response(416)
            self.send_header('Content-Range', 'bytes */%d' % size)
            self.send_header('Content-Length', '0')
            self.end_headers()
            return None
        f = open(path, 'rb')
        f.seek(start)
        self._left = end - start + 1
        self.send_response(206)
        self.send_header('Content-Type', self.guess_type(path))
        self.send_header('Content-Range', 'bytes %d-%d/%d' % (start, end, size))
        self.send_header('Content-Length', str(self._left))
        self.send_header('Last-Modified', self.date_time_string(os.path.getmtime(path)))
        self.end_headers()
        return f

    def copyfile(self, source, outputfile):
        try:
            if self._left is None:
                return super().copyfile(source, outputfile)
            left = self._left
            while left > 0:
                buf = source.read(min(256 * 1024, left))
                if not buf:
                    break
                outputfile.write(buf)
                left -= len(buf)
        except GONE:                            # the browser stopped a download: normal for video
            self.close_connection = True

    def end_headers(self):
        self.send_header('Accept-Ranges', 'bytes')
        self.send_header('Cache-Control', 'no-cache')
        super().end_headers()

    def handle(self):
        try:
            super().handle()
        except GONE:
            pass


class Server(ThreadingHTTPServer):
    daemon_threads = True

    def handle_error(self, request, client_address):
        if not isinstance(sys.exc_info()[1], GONE):
            super().handle_error(request, client_address)


if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 4180
    print('deck: http://localhost:%d/' % port, flush=True)
    Server(('', port), Handler).serve_forever()
