import { intIn, link, recorder, plural, SimError, type Edge, type Shape, type Sim, type Tone } from './core.ts';

// ---------- trie ----------
interface Tn { id: number; ch: string; end: boolean; kids: Tn[] }
export function trie(): Sim {
	let uid = 0;
	const make = (ch: string): Tn => ({ id: uid++, ch, end: false, kids: [] });
	let root = make('');
	const kid = (t: Tn, ch: string) => t.kids.find((k) => k.ch === ch);
	const grow = (t: Tn, ch: string) => { const k = make(ch); t.kids.push(k); t.kids.sort((a, b) => (a.ch < b.ch ? -1 : 1)); return k; };
	const add = (w: string) => { let t = root; for (const ch of w) t = kid(t, ch) ?? grow(t, ch); t.end = true; };
	const START = ['car', 'cart', 'cat', 'dog'];
	const load = (ws: string[]) => { root = make(''); ws.forEach(add); };
	load(START);
	const leaves = (t: Tn): number => (t.kids.length ? t.kids.reduce((n, k) => n + leaves(k), 0) : 1);
	const words = (t: Tn, p: string): string[] => [...(t.end ? [p] : []), ...t.kids.flatMap((k) => words(k, p + k.ch))];
	interface H { at?: number; tone?: Tone; path?: number[]; found?: number[] }
	const view = (h: H = {}) => {
		const nodes: Shape[] = [];
		const edges: Edge[] = [];
		let cx = 0;
		const draw = (t: Tn, d: number, p: string): { x: number; y: number } => {
			const ks = t.kids.map((k) => ({ k, at: draw(k, d + 1, p + k.ch) }));
			const x = ks.length ? (ks[0].at.x + ks[ks.length - 1].at.x) / 2 : cx;
			if (!ks.length) cx += 68;
			const me = { x, y: d * 62 };
			const tone: Tone = t.id === h.at ? h.tone ?? 'b' : h.found?.includes(t.id) ? 'c' : h.path?.includes(t.id) ? 'a' : t.end ? 'c' : '';
			nodes.push({ id: `n${t.id}`, k: 'circle', ...me, r: 13, tone, bot: t.end && !ks.length ? p : undefined });
			if (t.end && ks.length) nodes.push({ id: `w${t.id}`, k: 'text', x: x + 19, y: me.y, t: p, small: true, anchor: 'start' });
			if (!d) nodes.push({ id: 'root', k: 'text', x: x + 20, y: -10, t: 'root', small: true, anchor: 'start' });
			for (const { k, at } of ks) edges.push(link(`e${k.id}`, me, at, 13, { t: k.ch, tone: h.path?.includes(k.id) || h.at === k.id ? 'b' : '' }));
			return me;
		};
		draw(root, 0, '');
		return { nodes, edges };
	};
	const word = (f: Record<string, string>, id = 'w') => {
		const w = (f[id] ?? '').trim().toLowerCase();
		if (!/^[a-z]{1,7}$/.test(w)) throw new SimError('Type a word of 1 to 7 letters, a to z.');
		return w;
	};
	type Snap = ReturnType<typeof recorder<H>>['snap'];
	/** Follows w from the root. Returns the last node, or null if a letter is missing. */
	const follow = (w: string, snap: Snap, path: number[]) => {
		let t = root;
		for (let i = 0; i < w.length; i++) {
			const k = kid(t, w[i]);
			if (!k) { snap(`There is no “${w[i]}” branch after ${i ? `“${w.slice(0, i)}”` : 'the root'}, so nothing stored starts with “${w.slice(0, i + 1)}”.`, 2, { at: t.id, tone: 'bad', path }, { tone: 'bad' }); return null; }
			path.push(k.id);
			t = k;
			snap(`Follow “${w[i]}”. So far: “${w.slice(0, i + 1)}”.`, [0, 1], { at: t.id, path: [...path] });
		}
		return t;
	};
	return {
		name: 'Trie',
		intro: 'Each branch is one letter, and filled nodes mark the end of a word. Words with the same beginning share a path.',
		groups: [{
			fields: [{ id: 'w', label: 'Word', type: 'text', value: 'care', maxlength: 7 }],
			ops: [
				{
					id: 'insert', label: 'Insert', code: ['for each letter c of the word:', '    if there is no branch c, make one;', '    follow branch c;', 'mark this node as the end of a word;'],
					run(f) {
						const w = word(f);
						let probe: Tn | undefined = root;
						for (const c of w) { if (!probe) break; probe = kid(probe, c); }
						if (!probe && leaves(root) >= 10) throw new SimError('That is as many branches as fit in this picture. Press Reset or Clear.');
						const { frames, snap } = recorder(view);
						let t = root, made = 0;
						const path: number[] = [];
						[...w].forEach((c, i) => {
							const old = kid(t, c);
							const k = old ?? grow(t, c);
							if (!old) made++;
							path.push(k.id);
							t = k;
							snap(old ? `“${c}” is already there. Share it and move down.` : `No “${c}” branch after ${i ? `“${w.slice(0, i)}”` : 'the root'}, so make one.`, old ? [0, 2] : [1, 2], { at: k.id, path: [...path], tone: old ? 'b' : 'c' });
						});
						const was = t.end;
						t.end = true;
						snap(was ? `“${w}” was stored already.` : `Mark the end of “${w}”. ${made ? `Only ${plural(made, 'new node')} for ${plural(w.length, 'letter')}.` : 'No new nodes at all: it is the start of a longer word.'} Cost: O(L), the length of the word.`, 3, { at: t.id, tone: 'c', path }, { tone: 'ok' });
						return frames;
					},
				},
			],
		}, {
			fields: [{ id: 'q', label: 'Find', type: 'text', value: 'ca', maxlength: 7 }],
			ops: [
				{
					id: 'search', label: 'Search', code: ['for each letter c of the word:', '    follow branch c;', '    if there is none: not found;', 'found only if this node ends a word;'],
					run(f) {
						const w = word(f, 'q');
						const { frames, snap } = recorder(view);
						const path: number[] = [];
						const t = follow(w, snap, path);
						if (!t) return frames;
						if (t.end) snap(`This node ends a word, so “${w}” is stored. It took ${plural(w.length, 'step')}, however many words there are.`, 3, { at: t.id, tone: 'c', path }, { tone: 'ok' });
						else snap(`The path exists, but this node does not end a word. “${w}” is only the beginning of ${words(t, w).map((x) => `“${x}”`).slice(0, 3).join(', ')}.`, 3, { at: t.id, tone: 'bad', path }, { tone: 'bad' });
						return frames;
					},
				},
				{
					id: 'prefix', label: 'Words starting with this', code: ['for each letter c of the prefix:', '    follow branch c;', '    if there is none: no words;', 'collect every word below this node;'],
					run(f) {
						const w = word(f, 'q');
						const { frames, snap } = recorder(view);
						const path: number[] = [];
						const t = follow(w, snap, path);
						if (!t) return frames;
						const below = (x: Tn): number[] => [x.id, ...x.kids.flatMap(below)];
						const ws = words(t, w);
						snap(`Everything below here starts with “${w}”: ${ws.join(', ')}. This is how autocomplete works.`, 3, { path, found: below(t) }, { tone: 'ok' });
						return frames;
					},
				},
			],
		}],
		reset: () => load(START),
		clear: () => load([]),
		view: () => view(),
		suggest: (id) => (id === 'insert' ? { w: ['care', 'do', 'dot', 'cup', 'door'].find((w) => !words(root, '').includes(w)) ?? 'ca' } : {}),
		legend: [['b', 'current'], ['a', 'path so far'], ['c', 'ends a word']],
	};
}

// ---------- segment tree ----------
const START = [2, 5, 1, 4, 3, 6, 2, 7];
export function segment(): Sim {
	const N = 8;
	let a = [...START];
	const sum = (l: number, r: number) => a.slice(l, r + 1).reduce((p, q) => p + q, 0);
	interface H { tone?: Record<string, Tone>; q?: [number, number] }
	const view = (h: H = {}) => {
		const nodes: Shape[] = [];
		const edges: Edge[] = [];
		const W = 74;
		const draw = (l: number, r: number, d: number): { x: number; y: number } => {
			const me = { x: ((l + r) / 2) * W, y: d * 74 };
			const id = `${l}-${r}`;
			nodes.push({ id, k: 'box', ...me, w: 46, h: 32, t: String(sum(l, r)), tone: h.tone?.[id] ?? '', top: l === r ? `[${l}]` : `[${l}..${r}]` });
			if (l < r) {
				const m = (l + r) >> 1;
				for (const c of [draw(l, m, d + 1), draw(m + 1, r, d + 1)]) edges.push({ id: `e${id}-${c.x}`, x1: me.x, y1: me.y + 16, x2: c.x, y2: c.y - 36 });
			}
			return me;
		};
		draw(0, N - 1, 0);
		a.forEach((v, i) => nodes.push({ id: `a${i}`, k: 'box', x: i * W, y: 300, w: W, h: 36, t: String(v), tone: h.q && i >= h.q[0] && i <= h.q[1] ? 'b' : '', bot: String(i) }));
		nodes.push({ id: 'al', k: 'text', x: -W / 2, y: 270, t: 'the array', small: true, anchor: 'start' });
		return { nodes, edges };
	};
	const name = (l: number, r: number) => (l === r ? `[${l}]` : `[${l}..${r}]`);
	return {
		name: 'Segment tree',
		intro: 'Each box holds the sum of its part of the array, and is the sum of the two boxes below it.',
		groups: [
			{
				fields: [{ id: 'l', label: 'From', type: 'int', value: '1' }, { id: 'r', label: 'To', type: 'int', value: '6' }],
				ops: [{
					id: 'query', label: 'Range sum', code: ['sum(node, l, r):', '    node outside l..r:  return 0', '    node inside l..r:   return its value', '    otherwise: ask both children and add'],
					run(f) {
						const l = intIn(f, 'l', 0, N - 1, 'start'), r = intIn(f, 'r', 0, N - 1, 'end');
						if (l > r) throw new SimError('The start must not be after the end.');
						const { frames, snap } = recorder(view);
						const tone: Record<string, Tone> = {};
						const used: number[] = [];
						const q: [number, number] = [l, r];
						snap(`Add up a[${l}] to a[${r}]. Start at the top.`, 0, { q });
						const go = (lo: number, hi: number) => {
							const id = `${lo}-${hi}`;
							const vars = (): [string, string][] => [['total so far', String(used.reduce((p, c) => p + c, 0))]];
							if (hi < l || lo > r) { tone[id] = 'dim'; snap(`${name(lo, hi)} is completely outside. Ignore it.`, 1, { q, tone: { ...tone } }, { vars: vars() }); return; }
							if (l <= lo && hi <= r) { used.push(sum(lo, hi)); tone[id] = 'c'; snap(`${name(lo, hi)} is completely inside. Take its sum, ${sum(lo, hi)}, without looking below.`, 2, { q, tone: { ...tone } }, { vars: vars() }); return; }
							tone[id] = 'a';
							snap(`${name(lo, hi)} is only partly inside. Ask both halves.`, 3, { q, tone: { ...tone, [id]: 'b' } }, { vars: vars() });
							const m = (lo + hi) >> 1;
							go(lo, m);
							go(m + 1, hi);
						};
						go(0, N - 1);
						snap(`${used.join(' + ')}${used.length > 1 ? ` = ${sum(l, r)}` : ''}. Only ${plural(used.length, 'box', 'boxes')} made up the answer: O(log n).`, undefined, { q, tone }, { tone: 'ok', vars: [['sum', String(sum(l, r))]] });
						return frames;
					},
				}],
			},
			{
				fields: [{ id: 'i', label: 'Index', type: 'int', value: '3' }, { id: 'v', label: 'New value', type: 'int', value: '9' }],
				ops: [{
					id: 'update', label: 'Update', code: ['change the leaf;', 'for each box above it:', '    box = left child + right child;'],
					run(f) {
						const i = intIn(f, 'i', 0, N - 1, 'index'), v = intIn(f, 'v', -99, 99);
						const { frames, snap } = recorder(view);
						const path: [number, number][] = [];
						for (let lo = 0, hi = N - 1; ; ) { path.push([lo, hi]); if (lo === hi) break; const m = (lo + hi) >> 1; if (i <= m) hi = m; else lo = m + 1; }
						const old = a[i];
						const before = [...a];
						snap(`Change a[${i}] from ${old} to ${v}.`, 0, { tone: { [`${i}-${i}`]: 'b' }, q: [i, i] });
						a[i] = v;
						// boxes above keep their old sums until they are recomputed
						const stale = (n: number): Shape[] => path.slice(0, path.length - n).map(([lo, hi]) => ({ id: `${lo}-${hi}`, k: 'box', x: 0, y: 0, t: String(before.slice(lo, hi + 1).reduce((p, c) => p + c, 0)) }));
						const show = (n: number, say: string, line: number, tone: Record<string, Tone>) => {
							snap(say, line, { tone, q: [i, i] });
							const fr = frames[frames.length - 1];
							for (const s of stale(n)) { const t = fr.nodes.find((x) => x.id === s.id)!; t.t = s.t; }
						};
						show(1, `The leaf [${i}] is now ${v}.`, 0, { [`${i}-${i}`]: 'c' });
						for (let k = path.length - 2, n = 2; k >= 0; k--, n++) {
							const [lo, hi] = path[k], m = (lo + hi) >> 1;
							show(n, `${name(lo, hi)} = ${sum(lo, m)} + ${sum(m + 1, hi)} = ${sum(lo, hi)}.`, 2, { [`${lo}-${hi}`]: 'c', [`${lo}-${m}`]: 'a', [`${m + 1}-${hi}`]: 'a' });
						}
						snap(`Only the ${path.length} boxes on one path changed: O(log n).`, undefined, { tone: Object.fromEntries(path.map(([lo, hi]) => [`${lo}-${hi}`, 'c' as Tone])) }, { tone: 'ok' });
						return frames;
					},
				}],
			},
		],
		reset: () => { a = [...START]; },
		view: () => view(),
		legend: [['b', 'looking at'], ['a', 'split or added'], ['c', 'used or changed'], ['dim', 'ignored']],
	};
}

// ---------- Fenwick tree ----------
export function fenwick(): Sim {
	const N = 8;
	let a = [0, ...START]; // 1-indexed
	const low = (i: number) => i & -i;
	const bit = (i: number) => { let s = 0; for (let j = i - low(i) + 1; j <= i; j++) s += a[j]; return s; };
	const bin = (i: number) => i.toString(2).padStart(4, '0');
	const span = (i: number) => (low(i) === 1 ? `a[${i}]` : `a[${i - low(i) + 1}..${i}]`);
	interface H { tone?: Record<number, Tone>; cells?: Record<number, Tone>; values?: Record<number, number> }
	const view = (h: H = {}) => {
		const W = 72;
		const nodes: Shape[] = [];
		for (let i = 1; i <= N; i++) {
			const w = low(i) * W;
			nodes.push({ id: `b${i}`, k: 'box', x: i * W + W / 2 - w / 2, y: -Math.log2(low(i)) * 54, w: w - 8, h: 30, t: String(h.values?.[i] ?? bit(i)), tone: h.tone?.[i] ?? '', top: `bit[${i}]` });
			nodes.push({ id: `a${i}`, k: 'box', x: i * W, y: 62, w: W, h: 36, t: String(a[i]), tone: h.cells?.[i] ?? 'dim' });
			nodes.push({ id: `i${i}`, k: 'text', x: i * W, y: 94, t: `${i} = ${bin(i)}`, small: true });
		}
		nodes.push({ id: 'al', k: 'text', x: W / 2 - 8, y: 62, t: 'a', anchor: 'end' });
		return { nodes, edges: [] as Edge[] };
	};
	return {
		name: 'Fenwick tree',
		intro: 'Each bar stores the sum of the cells it covers. Its length is the lowest 1 bit of its index, so bit[6] (0110) covers 2 cells.',
		groups: [
			{
				fields: [{ id: 'i', label: 'Up to index', type: 'int', value: '7' }],
				ops: [{
					id: 'prefix', label: 'Prefix sum', code: ['s = 0;', 'for (; i > 0; i -= i & (-i))', '    s += bit[i];', 'return s;'],
					run(f) {
						const n = intIn(f, 'i', 1, N, 'index');
						const { frames, snap } = recorder(view);
						const tone: Record<number, Tone> = {}, cells: Record<number, Tone> = {};
						let s = 0, c = 0;
						snap(`Add up a[1] to a[${n}] using as few bars as possible.`, 0, { cells: Object.fromEntries(Array.from({ length: n }, (_, j) => [j + 1, '' as Tone])) });
						for (let i = n; i > 0; i -= low(i)) {
							s += bit(i);
							c++;
							for (let j = i - low(i) + 1; j <= i; j++) cells[j] = 'c';
							const nx = i - low(i);
							snap(`i = ${i} (${bin(i)}): add bit[${i}] = ${bit(i)}, which covers ${span(i)}. ${nx ? `Remove the lowest 1 bit: next i = ${nx}.` : 'Removing the lowest 1 bit gives 0, so stop.'}`, [1, 2], { tone: { ...tone, [i]: 'b' }, cells: { ...cells } }, { vars: [['i', String(i)], ['s', String(s)]] });
							tone[i] = 'c';
						}
						snap(`The sum is ${s}, from ${plural(c, 'bar')} instead of ${plural(n, 'cell')}. O(log n).`, 3, { tone, cells }, { tone: 'ok', vars: [['s', String(s)]] });
						return frames;
					},
				}],
			},
			{
				fields: [{ id: 'j', label: 'Index', type: 'int', value: '3' }, { id: 'd', label: 'Add', type: 'int', value: '5' }],
				ops: [{
					id: 'update', label: 'Update', code: [`for (; i <= ${N}; i += i & (-i))`, '    bit[i] += delta;'],
					run(f) {
						const i0 = intIn(f, 'j', 1, N, 'index'), d = intIn(f, 'd', -99, 99, 'amount');
						const { frames, snap } = recorder(view);
						const values: Record<number, number> = {};
						for (let i = 1; i <= N; i++) values[i] = bit(i);
						a[i0] += d;
						const cells: Record<number, Tone> = { [i0]: 'b' };
						const tone: Record<number, Tone> = {};
						snap(`a[${i0}] changes by ${d}. Every bar that covers it must change too.`, 0, { values: { ...values }, cells });
						let c = 0;
						for (let i = i0; i <= N; i += low(i)) {
							values[i] += d;
							c++;
							const nx = i + low(i);
							snap(`bit[${i}] covers ${span(i)}, so it becomes ${values[i]}. Add the lowest 1 bit: next i = ${nx}${nx > N ? `, past ${N}, so stop` : ''}.`, [0, 1], { values: { ...values }, tone: { ...tone, [i]: 'b' }, cells }, { vars: [['i', `${i} (${bin(i)})`]] });
							tone[i] = 'c';
						}
						snap(`${plural(c, 'bar')} updated: O(log n).`, undefined, { tone, cells }, { tone: 'ok' });
						return frames;
					},
				}],
			},
		],
		reset: () => { a = [0, ...START]; },
		view: () => view(),
		legend: [['b', 'this step'], ['c', 'counted or changed']],
	};
}
