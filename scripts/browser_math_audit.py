#!/usr/bin/env python3
"""Optional local browser audit of every article's MathJax output.

Requires Chrome and the optional ``websockets`` Python package. This script
starts an HTTP server on localhost, opens one headless browser, and checks
that every source math wrapper has exactly one rendered SVG equation.
"""
from __future__ import annotations

import json
import os
import pathlib
import shutil
import subprocess
import tempfile
import threading
import time
import urllib.request
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

try:
  from websockets.sync.client import connect
except ImportError as exc:
  raise SystemExit('Install optional browser-audit dependency: python -m pip install websockets') from exc

ROOT = pathlib.Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'


def chrome_binary():
  choices = [
    os.environ.get('CHROME_BIN'),
    shutil.which('chrome'), shutil.which('chromium'), shutil.which('google-chrome'),
    r'C:\Program Files\Google\Chrome\Application\chrome.exe',
    r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
  ]
  for choice in choices:
    if choice and pathlib.Path(choice).is_file():
      return choice
  raise SystemExit('Chrome or Edge not found; set CHROME_BIN to its executable path')


class QuietHandler(SimpleHTTPRequestHandler):
  def log_message(self, *_args):
    pass


def main():
  pages = sorted((DIST / 'years').glob('*/index.html')) + sorted((DIST / 'concepts').glob('*/index.html'))
  server = ThreadingHTTPServer(('127.0.0.1', 0), partial(QuietHandler, directory=str(DIST)))
  threading.Thread(target=server.serve_forever, daemon=True).start()
  failures = []
  total = 0
  with tempfile.TemporaryDirectory(dir=ROOT) as profile:
    browser = subprocess.Popen([
      chrome_binary(), '--headless=new', '--disable-gpu', '--no-sandbox',
      '--remote-debugging-port=0', '--remote-allow-origins=*',
      '--user-data-dir=' + profile, 'about:blank',
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
      portfile = pathlib.Path(profile) / 'DevToolsActivePort'
      for _ in range(100):
        if portfile.exists():
          break
        time.sleep(.1)
      port = int(portfile.read_text().splitlines()[0])
      targets = json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json'))
      endpoint = next(target['webSocketDebuggerUrl'] for target in targets if target['type'] == 'page')
      with connect(endpoint, origin='http://localhost', max_size=None) as ws:
        sequence = 0
        events = []

        def command(method, params=None):
          nonlocal sequence
          sequence += 1
          current = sequence
          ws.send(json.dumps({'id': current, 'method': method, 'params': params or {}}))
          while True:
            message = json.loads(ws.recv(timeout=45))
            if message.get('id') == current:
              if 'error' in message:
                raise RuntimeError(message['error'])
              return message.get('result', {})
            events.append(message)

        command('Page.enable')
        command('Runtime.enable')
        for index, path in enumerate(pages, 1):
          relative = path.relative_to(DIST).as_posix()
          events.clear()
          command('Page.navigate', {'url': f'http://127.0.0.1:{server.server_port}/{relative}'})
          while not any(event.get('method') == 'Page.loadEventFired' for event in events):
            events.append(json.loads(ws.recv(timeout=45)))
          result = command('Runtime.evaluate', {
            'expression': '''(async () => {
              if (!window.MathJax || !MathJax.startup) return {error: 'MathJax missing'};
              await MathJax.startup.promise;
              const article = document.querySelector('article#article-body');
              if (!article) return {error: 'Article missing'};
              const wrappers = article.querySelectorAll('.math-inline, .equation');
              const svg = article.querySelectorAll('mjx-container');
              const errors = [...article.querySelectorAll('mjx-merror')].map(x => x.textContent.slice(0, 100));
              return {expected: wrappers.length, rendered: svg.length, errors};
            })()''',
            'awaitPromise': True,
            'returnByValue': True,
          })
          value = result.get('result', {}).get('value', {})
          total += value.get('rendered', 0)
          if value.get('error') or value.get('expected') != value.get('rendered') or value.get('errors'):
            failures.append((relative, value))
          if index % 50 == 0:
            print(f'{index}/{len(pages)} pages checked', flush=True)
    finally:
      browser.terminate()
      try:
        browser.wait(timeout=10)
      except subprocess.TimeoutExpired:
        browser.kill()
      server.shutdown()
      server.server_close()
  print(f'Checked {len(pages)} article pages; {total} rendered equations; {len(failures)} failures')
  for failure in failures[:50]:
    print(failure)
  if failures:
    raise SystemExit(1)


if __name__ == '__main__':
  main()
