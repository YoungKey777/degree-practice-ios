#!/usr/bin/env python3
"""Inject the iOS 16.4+ navigator.audioSession hint into the bundled web page.

WKWebView's Web Audio runs in an out-of-process audio session that defaults to
"ambient", so it obeys the Ring/Silent switch. Setting
`navigator.audioSession.type = "playback"` (Safari/WebKit 16.4+) makes Web Audio
behave like media playback and ignore the silent switch.
"""
import sys

SNIPPET = """<script>
(function () {
  function arm() {
    try {
      if ('audioSession' in navigator) {
        if (navigator.audioSession.type === 'playback') {
          navigator.audioSession.type = 'ambient';
        }
        navigator.audioSession.type = 'playback';
      }
    } catch (e) {}
  }
  arm();
  window.addEventListener('pageshow', arm);
  document.addEventListener('visibilitychange', function () {
    if (!document.hidden) arm();
  });
})();
</script>
"""


def main():
    path = sys.argv[1]
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()
    if 'navigator.audioSession' in html:
        print('patch-html: snippet already present, skipping')
        return
    marker = '</head>'
    idx = html.find(marker)
    if idx == -1:
        html = SNIPPET + html
    else:
        html = html[:idx] + SNIPPET + html[idx:]
    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print('patch-html: injected audio session snippet into', path)


if __name__ == '__main__':
    main()
