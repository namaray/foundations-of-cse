import { intIn, recorder, plural, type Shape, type Sim, type Tone } from './core.ts';

// ---------- counting the steps of a loop ----------
export function loops(): Sim {
	interface H { rows: { label: string; cells: number; on: number }[]; cur: number }
	const view = (h: H) => {
		const nodes: Shape[] = [];
		h.rows.forEach((r, i) => {
			const y = i * 34;
			nodes.push({ id: `l${i}`, k: 'text', x: -12, y, t: r.label, small: true, anchor: 'end' });
			for (let j = 0; j < r.cells; j++) {
				const tone: Tone = j < r.on ? (i === h.cur ? 'b' : 'c') : 'dim';
				nodes.push({ id: `c${i}-${j}`, k: 'box', x: 16 + j * 34, y, w: 28, h: 26, tone });
			}
		});
		return { nodes, edges: [] };
	};
	const field = { id: 'n', label: 'n', type: 'int' as const, value: '8' };
	const N = (a: Record<string, string>) => intIn(a, 'n', 1, 12, 'size n');

	return {
		name: 'Counting steps in a loop',
		intro: 'Each square is one run of the loop body. Pick a loop, count the squares, then change n and run it again.',
		groups: [{
			fields: [field],
			ops: [
				{
					id: 'one', label: 'One loop', code: ['for (i = 0; i < n; i++)', '    count++;'],
					run(a) {
						const n = N(a);
						const { frames, snap } = recorder(view);
						const at = (on: number, cur = 0) => ({ rows: [{ label: 'i', cells: n, on }], cur });
						snap(`n = ${n}. Nothing has run yet.`, 0, at(0));
						for (let i = 0; i < n; i++) snap(`i = ${i}: the body runs once.`, 1, at(i + 1), { vars: [['count', String(i + 1)]] });
						snap(`${plural(n, 'step')} for n = ${n}. Double n and the steps double: O(n).`, undefined, at(n, -1), { tone: 'ok', vars: [['count', String(n)]] });
						return frames;
					},
				},
				{
					id: 'nested', label: 'Loop inside a loop', code: ['for (i = 0; i < n; i++)', '    for (j = 0; j < n; j++)', '        count++;'],
					run(a) {
						const n = N(a);
						const { frames, snap } = recorder(view);
						const at = (k: number, cur = k - 1) => ({ rows: Array.from({ length: n }, (_, i) => ({ label: `i = ${i}`, cells: n, on: i < k ? n : 0 })), cur });
						snap(`n = ${n}. Each row is one turn of the outer loop.`, 0, at(0));
						for (let i = 0; i < n; i++) snap(`i = ${i}: the inner loop runs all ${n} times.`, [1, 2], at(i + 1), { vars: [['count', String((i + 1) * n)]] });
						snap(`${n} rows of ${n} make ${plural(n * n, 'step')}. Double n and there are 4 times as many: O(n²).`, undefined, at(n, -1), { tone: 'ok', vars: [['count', String(n * n)]] });
						return frames;
					},
				},
				{
					id: 'tri', label: 'Inner loop stops at i', code: ['for (i = 0; i < n; i++)', '    for (j = 0; j < i; j++)', '        count++;'],
					run(a) {
						const n = N(a);
						const { frames, snap } = recorder(view);
						const at = (k: number, cur = k - 1) => ({ rows: Array.from({ length: n }, (_, i) => ({ label: `i = ${i}`, cells: n, on: i < k ? i : 0 })), cur });
						snap(`n = ${n}. The inner loop now gets longer as i grows.`, 0, at(0));
						let c = 0;
						for (let i = 0; i < n; i++) { c += i; snap(i ? `i = ${i}: the inner loop runs ${plural(i, 'time')}.` : 'i = 0: the inner loop does not run at all.', [1, 2], at(i + 1), { vars: [['count', String(c)]] }); }
						snap(`${plural(c, 'step')}: n(n − 1)/2, about half the square. Half of n² still grows like n², so this is O(n²).`, undefined, at(n, -1), { tone: 'ok', vars: [['count', String(c)]] });
						return frames;
					},
				},
				{
					id: 'log', label: 'i doubles', code: ['for (i = 1; i < n; i *= 2)', '    count++;'],
					run(a) {
						const n = N(a);
						const { frames, snap } = recorder((h: { i: number; done: number[] }) => ({
							nodes: Array.from({ length: n }, (_, j): Shape => ({ id: `c0-${j}`, k: 'box', x: 16 + j * 34, y: 0, w: 28, h: 26, t: String(j), tone: j === h.i ? 'b' : h.done.includes(j) ? 'c' : 'dim' })),
							edges: [],
						}));
						const done: number[] = [];
						snap(`n = ${n}. Watch which values of i are visited.`, 0, { i: -1, done });
						for (let i = 1; i < n; i *= 2) { snap(`i = ${i}: the body runs, then i doubles to ${i * 2}.`, 1, { i, done: [...done] }, { vars: [['count', String(done.length + 1)]] }); done.push(i); }
						snap(`Only ${plural(done.length, 'step')} for n = ${n}, because i jumps further each time. Doubling n adds just 1 step: O(log n).`, undefined, { i: -1, done }, { tone: 'ok', vars: [['count', String(done.length)]] });
						return frames;
					},
				},
			],
		}],
		reset() {},
		view: () => view({ rows: [{ label: 'i', cells: 8, on: 0 }], cur: -1 }),
		legend: [['b', 'running now'], ['c', 'already ran'], ['dim', 'not run']],
	};
}

// ---------- how fast each growth rate grows ----------
const nice = (x: number) => (x < 1000 ? String(Math.round(x * 10) / 10) : Math.round(x).toLocaleString('en-US'));

/** Time at 100 million steps a second, a rough figure for simple compiled code. */
export function duration(log10steps: number): string {
	const s = log10steps - 8;
	if (s < -6) return 'under 1 µs';
	if (s < -3) return `${nice(10 ** (s + 6))} µs`;
	if (s < 0) return `${nice(10 ** (s + 3))} ms`;
	const sec = 10 ** s;
	if (sec < 60) return `${nice(sec)} s`;
	if (sec < 3600) return `${nice(sec / 60)} min`;
	if (sec < 86400) return `${nice(sec / 3600)} hours`;
	if (sec < 86400 * 365) return `${nice(sec / 86400)} days`;
	const years = s - Math.log10(86400 * 365);
	return years < 6 ? `${nice(10 ** years)} years` : years < 10 ? 'millions of years' : 'longer than the universe';
}

export function growth(): Sim {
	const rows: [string, (n: number) => number][] = [
		['log n', (n) => Math.log10(Math.max(1, Math.ceil(Math.log2(n))))],
		['n', (n) => Math.log10(n)],
		['n log n', (n) => Math.log10(n) + Math.log10(Math.max(1, Math.ceil(Math.log2(n))))],
		['n²', (n) => 2 * Math.log10(n)],
		['2ⁿ', (n) => n * Math.log10(2)],
	];
	const steps = (lg: number) => (lg < 15 ? Math.round(10 ** lg).toLocaleString('en-US') : `about 10^${Math.round(lg).toLocaleString('en-US')}`);
	const view = (h: { n: number; shown: number; hot: number }) => {
		const nodes: Shape[] = [
			{ id: 'h0', k: 'text', x: 55, y: 0, t: 'Cost', small: true },
			{ id: 'h1', k: 'text', x: 230, y: 0, t: `Steps when n = ${h.n.toLocaleString('en-US')}`, small: true },
			{ id: 'h2', k: 'text', x: 475, y: 0, t: 'Time at 100 million steps/s', small: true },
		];
		rows.forEach(([name, f], i) => {
			const y = 32 + i * 40;
			const on = i < h.shown;
			const tone: Tone = i === h.hot ? 'b' : on ? '' : 'dim';
			nodes.push({ id: `n${i}`, k: 'box', x: 55, y, w: 90, h: 34, t: name, tone: i === h.hot ? 'b' : 'a' });
			nodes.push({ id: `s${i}`, k: 'box', x: 230, y, w: 250, h: 34, t: on ? steps(f(h.n)) : '', tone });
			nodes.push({ id: `t${i}`, k: 'box', x: 475, y, w: 230, h: 34, t: on ? duration(f(h.n)) : '', tone });
		});
		return { nodes, edges: [] };
	};
	const compare = (n: number) => {
		const { frames, snap } = recorder(view);
		const why = [
			'log n: halve the data each time, as in binary search.',
			'n: look at every item once.',
			'n log n: the cost of a good sort, only a little worse than n.',
			'n²: compare every item with every other item.',
			'2ⁿ: try every subset. This is out of reach even for small n.',
		];
		rows.forEach((_, i) => snap(why[i], undefined, { n, shown: i + 1, hot: i }));
		snap(`Same n = ${n.toLocaleString('en-US')}, very different costs. Try making n ten times larger and see which rows barely change.`, undefined, { n, shown: 5, hot: -1 }, { tone: 'ok' });
		return frames;
	};
	return {
		name: 'How fast costs grow',
		intro: 'Type an input size and compare how many steps each growth rate needs.',
		groups: [{
			fields: [{ id: 'n', label: 'n', type: 'int', value: '1000' }],
			ops: [
				{ id: 'go', label: 'Compare', run: (a) => compare(intIn(a, 'n', 1, 1000000, 'size n')) },
				...[10, 1000, 1000000].map((n) => ({ id: `n${n}`, label: `n = ${n.toLocaleString('en-US')}`, run: () => compare(n) })),
			],
		}],
		reset() {},
		view: () => view({ n: 1000, shown: 0, hot: -1 }),
		suggest: (id) => (/^n\d+$/.test(id) ? { n: id.slice(1) } : {}),
	};
}
