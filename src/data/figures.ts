// Figures in an article. A fenced block in the Markdown becomes a figure in the site's style (css/components/figure.css), and tables,
// and the common questions get their markup here too. The text stays plain text in the file, so it is easy to write, and real HTML text
// on the page, so people, search engines and AI crawlers can read it. In a block: "# Title", "^ note under the figure", **bold**, [link](url).
//   ```short     one takeaway per line, with check marks: the summary at the top
//   ```chart     Label | 38 | 38%   one bar per line, drawn to the number; "*" in front marks the bar the text is about; "max: 100" sets the scale
//   ```flow      Name | what happens   steps from left to right, on phones from top to bottom
//   ```stats     38% | what it counts
//   ```scale     LCP | loading | 2.5 s | 4 s   good, needs work and poor on one line
//   ```pair      "+ Title" (check marks) and "- Title" (crosses) each open a card, the lines under them are its points
//   ```swap      Weak | Better   the same thing written twice
//   ```prompt    # name, then a prompt, a file or a script exactly as it is, with a button that copies it (src/scripts/pages/article.ts)
//   ```script    the same for code: long lines scroll sideways, where a prompt wraps
//   ```file      # name, then the file as it is, columns included
//   ```cta       # title, a line of text, "> Button | address", then "> Link | address": an invitation between two sections, with the author's photo in the button
//   ```offer     the same with the author's name on top and the Clutch rating beside the button
import { createCssVariablesTheme, createHighlighterCoreSync } from 'shiki/core';
import { createJavaScriptRegexEngine } from 'shiki/engine/javascript';
import bash from 'shiki/langs/bash.mjs';
import js from 'shiki/langs/javascript.mjs';
import json from 'shiki/langs/json.mjs';
import { usman } from './authors';

const check = '<span class="check-mark check-mark--raised" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 8.4 6.8 11 12 5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></span>';
const cross = '<span class="check-mark check-mark--raised" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="m5 5 6 6m0-6-6 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></span>';
const inline = (s: string) => s.trim()
  .replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>').replace(/`(.+?)`/g, '<code>$1</code>')
  .replace(/\[(.+?)\]\((.+?)\)/g, (_, t: string, u: string) => `<a href="${u}">${t}</a>`);
const cells = (l: string) => l.split('|').map(inline);

const arrow = '<span class="figure-cta-arrow" aria-hidden="true"><svg viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M2.5 7h9M8 3.5 11.5 7 8 10.5"/></svg></span>';
const photo = `<img src="${usman.photo}" alt="" width="200" height="200" loading="lazy">`;

type Draw = (rows: string[], options: Record<string, string>) => string;
const kinds: Record<string, Draw> = {
  short: rows => `<ul class="figure-short">${rows.map(r => `<li>${check}<span>${inline(r)}</span></li>`).join('')}</ul>`,
  chart: (rows, o) => {
    const data = rows.map(r => { const on = r.startsWith('*'); const [label, value, shown] = cells(on ? r.slice(1) : r); return { on, label, value: Number(value), shown: shown ?? value }; });
    const bad = data.find(d => !Number.isFinite(d.value));
    if (bad) throw new Error(`Figure: "${bad.label}" has no number`);
    const max = o.max ? Number(o.max) : Math.max(...data.map(d => d.value));
    return `<ul class="figure-chart">${data.map(d => `<li${d.on ? ' class="is-on"' : ''}><span class="figure-chart-label">${d.label}</span><span class="figure-chart-value">${d.shown}</span><span class="figure-chart-bar" aria-hidden="true"><i style="width:${Math.max(.5, d.value / max * 100).toFixed(1)}%"></i></span></li>`).join('')}</ul>`;
  },
  flow: rows => `<ol class="figure-flow" style="--flow-count:${rows.length}">${rows.map((r, i) => { const [name, text] = cells(r); return `<li><span class="figure-number" aria-hidden="true">${i + 1}</span><strong>${name}</strong>${text ? `<span>${text}</span>` : ''}</li>`; }).join('')}</ol>`,
  stats: rows => `<ul class="figure-stats">${rows.map(r => { const [value, text] = cells(r); return `<li><strong>${value}</strong><span>${text}</span></li>`; }).join('')}</ul>`,
  scale: rows => `<ul class="figure-scale">${rows.map(r => { const [name, what, good, poor] = cells(r); return `<li><p><strong>${name}</strong> ${what}</p><div class="figure-scale-line"><span>Good<b>${good} or less</b></span><span>Needs work<b>In between</b></span><span>Poor<b>Over ${poor}</b></span></div></li>`; }).join('')}</ul>`,
  pair: rows => {
    const cards: { good: boolean; title: string; points: string[] }[] = [];
    rows.forEach(r => { if (/^[+-] /.test(r)) cards.push({ good: r[0] === '+', title: inline(r.slice(2)), points: [] }); else cards.at(-1)!.points.push(inline(r)); });
    return `<div class="figure-pair">${cards.map(c => `<div${c.good ? '' : ' class="is-against"'}><p class="figure-pair-title">${c.title}</p><ul>${c.points.map(p => `<li>${c.good ? check : cross}<span>${p}</span></li>`).join('')}</ul></div>`).join('')}</div>`;
  },
  swap: rows => `<ul class="figure-swap">${rows.map(r => { const [weak, better] = cells(r); return `<li><p><span>Weak</span>${weak}</p><p><span>Better</span>${better}</p></li>`; }).join('')}</ul>`,
};

// Code on black in color, drawn while the site is built: strings in yellow, words of the language in semibold, comments and punctuation in gray.
const highlighter = createHighlighterCoreSync({ themes: [createCssVariablesTheme()], langs: [js, json, bash], engine: createJavaScriptRegexEngine() });
const unescape = (s: string) => s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, '&');
const escape = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const tokenClass = (t: string, color = '') => /comment|punctuation/.test(color) ? 'code-quiet' : /string|link/.test(color) ? 'code-string' : /keyword/.test(color) && /^\w/.test(t) ? 'code-strong' : '';
function code(lines: string[], title: string): string {
  const lang = lines[0] === '{' ? 'json' : /\.m?js\b/.test(title) ? 'javascript' : /^(node|npm) /.test(lines[0] ?? '') ? 'bash' : '';
  if (!lang) return lines.map(l => /^#+ /.test(l) ? `<span class="code-strong">${l}</span>` : l).join('\n');
  return highlighter.codeToTokensBase(unescape(lines.join('\n')), { lang, theme: 'css-variables' }).map(line => {
    const parts: [string, string][] = [];
    line.forEach(t => { const c = tokenClass(t.content.trim(), t.color), last = parts.at(-1); if (last && (last[0] === c || !t.content.trim())) last[1] += t.content; else parts.push([c, t.content]); });
    return parts.map(([c, t]) => c ? `<span class="${c}">${escape(t)}</span>` : escape(t)).join('');
  }).join('\n');
}

// An invitation inside the article. No figure: it is an aside with links, and its title is no heading, so it stays out of the contents list.
function invitation(kind: string, body: string): string {
  const lines = unescape(body).split('\n').map(l => l.trim()).filter(Boolean);
  const title = lines.find(l => l.startsWith('# '))?.slice(2) ?? '';
  const [button, link] = lines.filter(l => l.startsWith('> ')).map(l => l.slice(2).split('|').map(s => s.trim()));
  const text = lines.filter(l => !/^[#>] /.test(l)).map(inline).join(' ');
  if (!title || !text || !button?.[1]) throw new Error(`Figure: "${title}" needs a title, a text and "> Button | address"`);
  const offer = kind === 'offer';
  const person = offer ? `<div class="figure-cta-person">${photo}<p><strong>${usman.name}</strong>${usman.role}</p></div>` : '';
  const rating = offer ? '<p class="figure-cta-rating"><img class="clutch-stars" src="img/logos/clutch-stars.svg" alt="" width="88" height="16"><strong>5.0</strong><span>on</span><img class="clutch-logo" src="img/logos/clutch.svg" alt="Clutch" width="70" height="20"></p>' : '';
  return `<aside class="figure-cta${offer ? ' figure-cta--offer' : ''}" aria-label="${escape(title)}">${person}<p class="figure-cta-title">${title}</p><p class="figure-cta-text">${text}</p>`
    + `<div class="figure-cta-foot"><a class="button button--primary figure-cta-button${offer ? '' : ' figure-cta-button--photo'}" href="${button[1]}">${offer ? '' : photo}<span>${button[0]}</span>${arrow}</a>${rating}</div>`
    + `${link?.[1] ? `<p class="figure-cta-link"><a href="${link[1]}">${link[0]}</a></p>` : ''}</aside>`;
}

function figure(kind: string, body: string): string {
  if (kind === 'cta' || kind === 'offer') return invitation(kind, body);
  const lines = body.replace(/\n$/, '').split('\n');
  const title = lines[0]?.startsWith('# ') ? inline(lines.shift()!.slice(2)) : '';
  if (kind === 'file') return `<figure class="figure figure--file"><figcaption class="figure-title">${title}</figcaption><pre tabindex="0"><code>${code(lines, title)}</code></pre></figure>`;
  if (kind === 'prompt' || kind === 'script') return `<figure class="figure figure--file figure--copy${kind === 'prompt' ? ' figure--wrap' : ''}"><figcaption class="figure-title">${title}</figcaption><button type="button" class="button button--primary button--sm figure-copy" aria-label="Copy: ${title.replace(/<[^>]+>/g, '')}" hidden>Copy</button><pre tabindex="0"><code>${code(lines, title)}</code></pre></figure>`;
  const draw = kinds[kind];
  if (!draw) throw new Error(`Figure: there is no kind "${kind}"`);
  const options: Record<string, string> = {}, rows: string[] = [];
  let note = '';
  lines.map(l => l.trim()).filter(Boolean).forEach(l => {
    const o = l.match(/^(max): (.+)$/);
    if (l.startsWith('^ ')) note = inline(l.slice(2)); else if (o) options[o[1]!] = o[2]!; else rows.push(l);
  });
  const head = title && `<p class="figure-title">${title}</p>`;
  return `<figure class="figure figure--${kind}">${head}${draw(rows, options)}${note && `<figcaption class="figure-note">${note}</figcaption>`}</figure>`;
}

// On phones each row of a table becomes a small card, so every cell carries the name of its column. The roles keep it a table for screen readers.
function table(html: string): string {
  const names = [...html.matchAll(/<th[^>]*>([\s\S]*?)<\/th>/g)].map(m => m[1]!.replace(/<[^>]+>/g, '').trim());
  return `<div class="figure-table">${html.replace('<table>', '<table role="table">').replace('<thead>', '<thead role="rowgroup">').replace('<tbody>', '<tbody role="rowgroup">')
    .replace(/<tr>/g, '<tr role="row">').replace(/<th(?=[ >])/g, '<th role="columnheader"')
    .replace(/<tr role="row">([\s\S]*?)<\/tr>/g, (row: string) => { let i = 0; return row.replace(/<td(?=[ >])/g, () => `<td role="cell" data-label="${names[i++] ?? ''}"`); })}</div>`;
}

// "Common questions about X": the accordion of the rest of the site (behaviour in site.ts). The answers stay in the page while closed
function questions(html: string): string {
  const at = html.search(/<h2[^>]*>Common questions/);
  if (at < 0) return html;
  const [head = '', ...qs] = html.slice(at).split(/(?=<h3)/);
  return html.slice(0, at) + head + `<div class="accordion-list">${qs.map(q => q.replace(/<h3 id="([^"]+)">([\s\S]*?)<\/h3>([\s\S]*)/, '<div class="accordion toggle-host" id="$1"><h3 class="accordion-heading"><button type="button" class="accordion-trigger" aria-expanded="false" aria-controls="$1-a" id="$1-q">$2<span class="toggle" aria-hidden="true"><i></i><i></i></span></button></h3><div class="accordion-panel" id="$1-a" role="region" aria-labelledby="$1-q"><div>$3</div></div></div>')).join('')}</div>`;
}

export const articleHtml = (html: string): string => questions(html
  .replace(/<pre><code class="language-([a-z]+)">([\s\S]*?)<\/code><\/pre>/g, (_, kind: string, body: string) => figure(kind, body))
  .replace(/<table>[\s\S]*?<\/table>/g, table));
