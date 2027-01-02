"""Serve a built site over HTTP the way Cloudflare Pages does, for the test tools.
- /projects and /projects.html both serve projects.html, even beside a projects/ folder; unknown paths get 404.html with status 404.
- _redirects apply, so /case-compound leads to /projects/compound.
- /api/report says it can send email, and takes the request.
- POST /api/plan answers with the example of the migration planner.
- POST /api/contact answers 200 JSON, so form flows can be tested without the real function.
Usage in a tool:  with serve(site) as base: page.goto(f'{base}/projects.html')"""
import fnmatch, contextlib, functools, gzip, http.server, io, json, os, socketserver, threading

def _rules(directory):
    """Parse a Cloudflare _headers file into [(path pattern, [(name, value)])]."""
    f = os.path.join(directory, '_headers'); rules = []
    if os.path.exists(f):
        for line in open(f):
            if not line.strip() or line.lstrip().startswith('#'): continue
            if not line[0].isspace(): rules.append((line.strip(), []))
            elif rules and ':' in line: k, v = line.strip().split(':', 1); rules[-1][1].append((k.strip(), v.strip()))
    return rules

def _redirects(directory):
    """The _redirects file as {from: to}. Old addresses work in tests as they do on Cloudflare."""
    f = os.path.join(directory, '_redirects')
    rows = [l.split() for l in open(f) if l.strip() and not l.startswith('#')] if os.path.exists(f) else []
    return {r[0]: r[1] for r in rows if len(r) > 1}

class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def end_headers(self):
        path = self.path.split('?')[0]
        for pat, hs in _rules(self.directory):
            if fnmatch.fnmatchcase(path, pat):
                for k, v in hs:
                    if k.lower() == 'strict-transport-security' or 'upgrade-insecure' in v: v = v.replace('; upgrade-insecure-requests', '')
                    if k.lower() != 'strict-transport-security': self.send_header(k, v)
        if getattr(self, '_gzpending', False): self.send_header('Content-Encoding', 'gzip'); self._gzpending = False
        super().end_headers()
    def send_head(self):
        asked = self.path.split('?')[0].split('#')[0]
        to = _redirects(self.directory).get(asked[:-5] if asked.endswith('.html') else asked)
        if to and to != '/' and to != asked:
            self.send_response(301); self.send_header('Location', to); self.send_header('Content-Length', '0'); self.end_headers(); return None
        path = self.translate_path(self.path.split('?')[0].split('#')[0])
        if (not os.path.exists(path) or os.path.isdir(path)) and not path.endswith('/') and os.path.exists(path + '.html'):
            self.path = self.path.split('?')[0] + '.html'
        elif not os.path.exists(path) and not os.path.isdir(path):
            nf = os.path.join(self.directory, '404.html')
            if os.path.exists(nf):
                body = open(nf, 'rb').read()
                self.send_response(404); self.send_header('Content-Type', 'text/html; charset=utf-8')
                self.send_header('Content-Length', str(len(body))); self.end_headers()
                self.wfile.write(body); return None
        f = super().send_head()
        return f
    def copyfile(self, source, outputfile):
        outputfile.write(getattr(self, '_gz', None) or source.read())
    def send_header(self, k, v):
        if k == 'Content-Length' and getattr(self, '_gzlen', None) is not None: v = str(self._gzlen)
        super().send_header(k, v)
    def guess_type(self, path):
        t = super().guess_type(path)
        self._gz = self._gzlen = None
        if 'gzip' in (self.headers.get('Accept-Encoding') or '') and t.split(';')[0] in ('text/html', 'text/css', 'text/javascript', 'application/javascript', 'image/svg+xml', 'application/json', 'text/plain', 'application/xml'):
            try:
                with open(path, 'rb') as fh: self._gz = gzip.compress(fh.read(), 6)
                self._gzlen = len(self._gz); self._gzpending = True
            except OSError: pass
        return t
    def end_headers_gz(self): pass
    def do_GET(self):
        if self.path != '/api/report': return super().do_GET()
        body = b'{"ready": true}'
        self.send_response(200); self.send_header('Content-Type', 'application/json'); self.send_header('Content-Length', str(len(body))); super().end_headers(); self.wfile.write(body)
    def do_POST(self):
        n = int(self.headers.get('Content-Length') or 0); sent = self.rfile.read(n)
        body = json.dumps({'ok': True}).encode() if self.path.startswith('/api/contact') else b'{}'
        if self.path.startswith('/api/plan'):      # the planner's scan: the example of the page under another name
            data = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../src/data/migration-planner.json')
            if os.path.exists(data):
                fact = {**json.load(open(data))['example'], 'site': 'scanned.test'}; asked = json.loads(sent or b'{}')
                body = json.dumps(fact['reads'] if 'read' in asked else ([{'path': p, 'status': 404 if i == 1 else 200, 'hops': 0, 'end': p} for i, p in enumerate(asked['test'])] if asked['site'] == 'new.test' else fact['tests']) if 'test' in asked else fact['hosts'] if 'hosts' in asked else fact['tags'] if 'tags' in asked else ['/remembered'] if 'past' in asked else {k: v for k, v in fact.items() if k not in ('reads', 'tests', 'old', 'hosts', 'tags')}).encode()
        self.send_response(200 if self.path.startswith(('/api/contact', '/api/plan', '/api/report')) else 404)
        self.send_header('Content-Type', 'application/json'); self.send_header('Content-Length', str(len(body))); self.end_headers()
        self.wfile.write(body)

class Server(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True; allow_reuse_address = True

@contextlib.contextmanager
def serve(site):
    httpd = Server(('127.0.0.1', 0), functools.partial(Handler, directory=os.path.abspath(site)))
    t = threading.Thread(target=httpd.serve_forever, daemon=True); t.start()
    try: yield f'http://127.0.0.1:{httpd.server_address[1]}'
    finally: httpd.shutdown(); httpd.server_close()

if __name__ == '__main__':
    import sys, time
    with serve(sys.argv[1] if len(sys.argv) > 1 else 'dist') as base:
        print(base, flush=True)
        while True: time.sleep(3600)

_running = {}
def url(site, path):
    """URL of `path` in `site`, starting one server per site on first use (stopped when the tool exits)."""
    key = os.path.abspath(site)
    if key not in _running:
        cm = serve(key); _running[key] = (cm, cm.__enter__())
    return f'{_running[key][1]}/{path}'

LOCAL = ('http://127.0.0.1', 'file:')
FONTS = ('https://fonts.googleapis.com', 'https://fonts.gstatic.com')   # the approved baselines loaded Geist from Google Fonts
def local_only(route):
    """Playwright route handler: the site and Geist load, every other third party is blocked so runs are deterministic."""
    u = route.request.url
    route.continue_() if u.startswith(LOCAL + FONTS) else route.abort()
