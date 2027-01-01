import { int, intIn, recorder, plural, SimError, type Edge, type Shape, type Sim, type Tone } from './core.ts';

interface Item { id: number; v: number }
const W = 52;

/** Names under the cells (i, low, high...). Names on the same cell share a label. */
function marks(ps: Record<string, number | undefined>, x: (i: number) => number, y: number): { nodes: Shape[]; edges: Edge[] } {
	const at = new Map<number, string[]>();
	for (const [k, i] of Object.entries(ps)) if (i !== undefined) at.set(i, [...(at.get(i) ?? []), k]);
	const nodes: Shape[] = [];
	const edges: Edge[] = [];
	for (const [i, names] of at) {
		const id = names[0];
		nodes.push({ id: `m-${id}`, k: 'text', x: x(i), y: y + 24, t: names.join(', '), tone: 'b' });
		edges.push({ id: `m-${id}`, x1: x(i), y1: y + 13, x2: x(i), y2: y - 6, tone: 'b', arrow: true });
	}
	return { nodes, edges };
}

export function array(): Sim {
	const CAP = 10;
	let uid = 0;
	let a: Item[] = [];
	const load = (vs: number[]) => { a = vs.map((v) => ({ id: uid++, v })); };
	const START = [12, 25, 31, 47, 58, 66, 74];
	load(START);

	interface H { tone?: Record<number, Tone>; pos?: Map<number, number>; ptr?: Record<string, number | undefined>; items?: Item[]; above?: number }
	const view = (h: H = {}) => {
		const nodes: Shape[] = [];
		for (let i = 0; i < CAP; i++) nodes.push({ id: `s${i}`, k: 'box', x: i * W, y: 0, w: W, h: 46, tone: 'dim', bot: String(i) });
		(h.items ?? a).forEach((it, i) => {
			const p = h.pos?.get(it.id) ?? i;
			nodes.push({ id: `v${it.id}`, k: 'box', x: p * W, y: it.id === h.above ? -62 : 0, w: W - 8, h: 38, t: String(it.v), tone: h.tone?.[it.id] ?? '', z: it.id === h.above ? 2 : 1 });
		});
		const m = marks(h.ptr ?? {}, (i) => i * W, 50);
		return { nodes: [...nodes, ...m.nodes], edges: m.edges };
	};
	const sorted = () => a.every((x, i) => !i || a[i - 1].v <= x.v);

	return {
		name: 'Array',
		intro: 'An array with room for 10 numbers. Insert near the front and count how many items have to move.',
		groups: [
			{
				fields: [{ id: 'v', label: 'Value', type: 'int', value: '40' }, { id: 'i', label: 'Index', type: 'int', value: '2' }],
				ops: [
					{
						id: 'insert', label: 'Insert', code: ['for (i = n; i > pos; i--)', '    a[i] = a[i - 1];   // shift right', 'a[pos] = x;', 'n++;'],
						run(f) {
							if (a.length === CAP) throw new SimError('The array is full. A fixed array cannot grow, so delete something first.');
							const v = intIn(f, 'v', -999, 999);
							const pos = intIn(f, 'i', 0, a.length, 'index');
							const { frames, snap } = recorder(view);
							const it = { id: uid++, v };
							const items = [...a, it];
							const where = new Map(a.map((x, i) => [x.id, i]));
							where.set(it.id, pos);
							const n = a.length;
							snap(`Put ${v} at index ${pos}. First make room, starting from the right-hand end.`, 0, { items, pos: new Map(where), above: it.id, tone: { [it.id]: 'b' }, ptr: { pos } });
							for (let i = n; i > pos; i--) {
								const m = a[i - 1];
								where.set(m.id, i);
								snap(`Move ${m.v} from index ${i - 1} to index ${i}.`, 1, { items, pos: new Map(where), above: it.id, tone: { [it.id]: 'b', [m.id]: 'a' }, ptr: { pos, i } }, { vars: [['shifts', String(n - i + 1)]] });
							}
							a.splice(pos, 0, it);
							const s = n - pos;
							snap(s ? `Write ${v} at index ${pos}. It took ${plural(s, 'shift')}; at index 0 it would take ${n}. Insert is O(n).` : `Index ${pos} is the end, so nothing had to move. Inserting at the end is O(1).`, [2, 3], { tone: { [it.id]: 'c' } }, { tone: 'ok', vars: [['shifts', String(s)], ['n', String(n + 1)]] });
							return frames;
						},
					},
					{
						id: 'delete', label: 'Delete at index', code: ['x = a[pos];', 'for (i = pos; i < n - 1; i++)', '    a[i] = a[i + 1];   // shift left', 'n--;'],
						run(f) {
							if (!a.length) throw new SimError('The array is empty, so there is nothing to delete.');
							const pos = intIn(f, 'i', 0, a.length - 1, 'index');
							const { frames, snap } = recorder(view);
							const gone = a[pos];
							const n = a.length;
							snap(`Take out ${gone.v} from index ${pos}.`, 0, { above: gone.id, tone: { [gone.id]: 'bad' }, ptr: { pos } });
							const items = a.filter((x) => x !== gone);
							const where = new Map(a.map((x, i) => [x.id, i]));
							for (let i = pos; i < n - 1; i++) {
								const m = a[i + 1];
								where.set(m.id, i);
								snap(`Move ${m.v} from index ${i + 1} to index ${i} to close the gap.`, 2, { items, pos: new Map(where), tone: { [m.id]: 'a' }, ptr: { i } }, { vars: [['shifts', String(i - pos + 1)]] });
							}
							a = items;
							const s = n - 1 - pos;
							snap(s ? `Done after ${plural(s, 'shift')}. Delete is O(n).` : 'It was the last item, so nothing had to move: O(1).', 3, {}, { tone: 'ok', vars: [['shifts', String(s)], ['n', String(n - 1)]] });
							return frames;
						},
					},
				],
			},
			{
				fields: [{ id: 'key', label: 'Find', type: 'int', value: '58' }],
				ops: [
					{
						id: 'linear', label: 'Linear search', code: ['for (i = 0; i < n; i++)', '    if (a[i] == key) return i;', 'return -1;'],
						run(f) {
							const key = int(f, 'key');
							const { frames, snap } = recorder(view);
							const tone: Record<number, Tone> = {};
							snap(`Look for ${key} from the left, one item at a time.`, 0, {});
							for (let i = 0; i < a.length; i++) {
								const hit = a[i].v === key;
								snap(hit ? `a[${i}] is ${key}. Found it after ${plural(i + 1, 'comparison')}.` : `a[${i}] is ${a[i].v}, not ${key}. Keep going.`, 1, { tone: { ...tone, [a[i].id]: hit ? 'c' : 'b' }, ptr: { i } }, { vars: [['comparisons', String(i + 1)]], tone: hit ? 'ok' : undefined });
								if (hit) return frames;
								tone[a[i].id] = 'dim';
							}
							snap(`${key} is not here, and it took all ${plural(a.length, 'comparison')} to be sure. Worst case O(n).`, 2, { tone }, { tone: 'bad', vars: [['comparisons', String(a.length)]] });
							return frames;
						},
					},
					{
						id: 'binary', label: 'Binary search', code: ['low = 0, high = n - 1;', 'while (low <= high) {', '    mid = (low + high) / 2;', '    if (a[mid] == key) return mid;', '    if (a[mid] < key) low = mid + 1;', '    else high = mid - 1;', '}', 'return -1;'],
						run(f) {
							const key = int(f, 'key');
							if (!sorted()) throw new SimError('Binary search only works on a sorted array. Press “Sort” first.');
							const { frames, snap } = recorder(view);
							let low = 0, high = a.length - 1, c = 0;
							const tone = () => Object.fromEntries(a.map((x, i) => [x.id, (i < low || i > high ? 'dim' : '') as Tone]));
							snap(`The array is sorted, so look for ${key} by halving. The whole array is still possible.`, 0, { ptr: { low, high: Math.max(high, 0) } });
							while (low <= high) {
								const mid = Math.floor((low + high) / 2);
								c++;
								const vars: [string, string][] = [['low', String(low)], ['high', String(high)], ['mid', String(mid)], ['comparisons', String(c)]];
								const x = a[mid];
								if (x.v === key) {
									snap(`mid = ${mid} and a[${mid}] is ${key}. Found it after ${plural(c, 'check')}.`, [2, 3], { tone: { ...tone(), [x.id]: 'c' }, ptr: { mid, low, high } }, { vars, tone: 'ok' });
									return frames;
								}
								snap(`mid = (${low} + ${high}) / 2 = ${mid}. a[${mid}] is ${x.v}, which is ${x.v < key ? 'smaller' : 'larger'} than ${key}.`, [2, x.v < key ? 4 : 5], { tone: { ...tone(), [x.id]: 'b' }, ptr: { mid, low, high } }, { vars });
								if (x.v < key) low = mid + 1;
								else high = mid - 1;
								if (low <= high) snap(`So ${key} can only be to the ${x.v < key ? 'right' : 'left'}. Throw the other half away: ${plural(high - low + 1, 'item')} left.`, x.v < key ? 4 : 5, { tone: tone(), ptr: { low, high } }, { vars: [['low', String(low)], ['high', String(high)], ['comparisons', String(c)]] });
							}
							snap(`low has passed high, so nothing is left: ${key} is not here. It took only ${plural(c, 'check')}. O(log n).`, 7, { tone: tone() }, { tone: 'bad', vars: [['comparisons', String(c)]] });
							return frames;
						},
					},
					{
						id: 'sort', label: 'Sort',
						run() {
							const { frames, snap } = recorder(view);
							const was = sorted();
							a = [...a].sort((p, q) => p.v - q.v);
							snap(was ? 'The array was already sorted.' : 'Sorted, so binary search will work now.', undefined, {}, { tone: 'ok' });
							return frames;
						},
					},
				],
			},
		],
		reset: () => load(START),
		clear: () => load([]),
		view: () => view(),
		legend: [['b', 'looking at'], ['a', 'moving'], ['c', 'result'], ['dim', 'empty or ruled out']],
	};
}

export function dynamic(): Sim {
	let uid = 0;
	let a: Item[] = [];
	let cap = 1;
	let copies = 0;
	let appends = 0;
	let gen = 0;
	const CW = 42;
	const init = () => { a = []; cap = 1; copies = 0; appends = 0; gen++; };
	init();
	interface H { old?: number; moved?: number; hot?: number; wait?: Item }
	const view = (h: H = {}) => {
		const nodes: Shape[] = [];
		const block = (c: number, y: number, g: number, label: string) => {
			nodes.push({ id: `b${g}`, k: 'text', x: -CW / 2, y: y - 32, t: label, small: true, anchor: 'start' });
			for (let i = 0; i < c; i++) nodes.push({ id: `s${g}-${i}`, k: 'box', x: i * CW, y, w: CW, h: 40, tone: 'dim' });
		};
		const copying = h.old !== undefined;
		if (copying) block(h.old!, 0, gen - 1, `old block, capacity ${h.old}`);
		block(cap, copying ? 90 : 0, gen, copying ? `new block, capacity ${cap}` : `capacity ${cap}, ${plural(a.length, 'item')}`);
		a.forEach((it, i) => nodes.push({ id: `v${it.id}`, k: 'box', x: i * CW, y: copying && i < (h.moved ?? 0) ? 90 : 0, w: CW - 6, h: 32, t: String(it.v), tone: it.id === h.hot ? 'b' : copying && i < (h.moved ?? 0) ? 'a' : '', z: 1 }));
		if (h.wait) nodes.push({ id: `v${h.wait.id}`, k: 'box', x: a.length * CW, y: copying ? 45 : -60, w: CW - 6, h: 32, t: String(h.wait.v), tone: 'b', z: 2 });
		return { nodes, edges: [] };
	};
	const code = ['if (n == capacity) {', '    allocate a block twice as big;', '    copy all n items across;', '    free the old block;', '}', 'a[n++] = x;'];
	const append = (v: number, quick: boolean) => {
		if (a.length === 16) throw new SimError('16 items is as far as this picture goes. Press Reset to start again.');
		const { frames, snap } = recorder(view);
		const it = { id: uid++, v };
		const vars = (): [string, string][] => [['appends', String(appends)], ['copies so far', String(copies)], ['copies per append', (copies / Math.max(1, appends)).toFixed(2)]];
		if (a.length === cap) {
			const old = cap;
			if (!quick) snap(`Append ${v}, but all ${plural(cap, 'slot')} ${cap === 1 ? 'is' : 'are'} used.`, 0, { wait: it }, { vars: vars() });
			cap *= 2;
			gen++;
			snap(`Full: allocate a new block of ${cap}, twice as big.`, 1, { old, moved: 0, wait: it }, { vars: vars() });
			copies += a.length;
			snap(`Copy ${a.length === 1 ? 'the 1 item' : `all ${a.length} items`} across. This is the expensive step.`, 2, { old, moved: a.length, wait: it }, { vars: vars() });
		} else if (!quick) snap(`There is a free slot for ${v}.`, 0, { wait: it }, { vars: vars() });
		a.push(it);
		appends++;
		snap(`Write ${v} in slot ${a.length - 1}. So far: ${plural(appends, 'append')} and ${copies} ${copies === 1 ? 'copy' : 'copies'}, always fewer than 2 copies per append. That is O(1) amortized.`, 5, { hot: it.id }, { vars: vars(), tone: 'ok' });
		return frames;
	};
	return {
		name: 'Dynamic array',
		intro: 'This is how vector, ArrayList and Python lists grow. Keep appending and watch when the copying happens.',
		groups: [{
			fields: [{ id: 'v', label: 'Value', type: 'int', value: '1' }],
			ops: [
				{ id: 'append', label: 'Append', code, run: (f) => append(intIn(f, 'v', -99, 999), false) },
				{ id: 'four', label: 'Append 4 more', code, run() { const out = []; if (a.length > 12) throw new SimError('There is only room to draw 16 items. Press Reset to start again.'); for (let k = 0; k < 4; k++) out.push(...append(a.length + 1, true)); return out; } },
			],
		}],
		reset: init,
		view: () => view(),
		suggest: () => ({ v: String(a.length + 1) }),
		legend: [['b', 'new item'], ['a', 'copied'], ['dim', 'free slot']],
	};
}

export function address(): Sim {
	const R = 4, C = 6, S = 46;
	interface H { i?: number; j?: number; order?: 'row' | 'col'; stage?: number }
	const view = (h: H = {}) => {
		const nodes: Shape[] = [];
		const { i = -1, j = -1, order = 'row', stage = 0 } = h;
		const off = (r: number, c: number) => (order === 'row' ? r * C + c : c * R + r);
		const me = i >= 0 ? off(i, j) : -1;
		const tone = (r: number, c: number): Tone => {
			if (r === i && c === j) return 'b';
			if (stage >= 1 && (order === 'row' ? r < i : c < j)) return 'a';
			if (stage >= 2 && (order === 'row' ? r === i && c < j : c === j && r < i)) return 'c';
			return '';
		};
		for (let c = 0; c < C; c++) nodes.push({ id: `c${c}`, k: 'text', x: 190 + c * S, y: -36, t: `j=${c}`, small: true });
		for (let r = 0; r < R; r++) {
			nodes.push({ id: `r${r}`, k: 'text', x: 145, y: r * 36, t: `i=${r}`, small: true });
			for (let c = 0; c < C; c++) {
				nodes.push({ id: `g${r}${c}`, k: 'box', x: 190 + c * S, y: r * 36, w: S, h: 36, t: `${r},${c}`, tone: tone(r, c) });
				const k = off(r, c);
				nodes.push({ id: `m${r}${c}`, k: 'box', x: k * 27, y: 205, w: 27, h: 34, t: `${r}${c}`, small: true, tone: tone(r, c), bot: k % 6 === 0 || k === me ? String(k) : undefined });
			}
		}
		nodes.push({ id: 'ml', k: 'text', x: -13, y: 172, t: `Memory, ${order === 'row' ? 'row by row' : 'column by column'} (offset below)`, small: true, anchor: 'start' });
		return { nodes, edges: [] };
	};
	const go = (order: 'row' | 'col') => (f: Record<string, string>) => {
		const i = intIn(f, 'i', 0, R - 1, 'row i'), j = intIn(f, 'j', 0, C - 1, 'column j');
		const B = intIn(f, 'b', 0, 99999, 'base address'), w = intIn(f, 'w', 1, 16, 'element size');
		const { frames, snap } = recorder(view);
		const full = order === 'row' ? i * C : j * R;
		const rest = order === 'row' ? j : i;
		const k = full + rest;
		snap(`Find A[${i}][${j}]. Memory is one long line, filled ${order === 'row' ? 'row by row' : 'column by column'}.`, 0, { i, j, order });
		snap(order === 'row' ? `First skip ${plural(i, 'full row')} of ${C}: ${i} × ${C} = ${full} items.` : `First skip ${plural(j, 'full column')} of ${R}: ${j} × ${R} = ${full} items.`, 1, { i, j, order, stage: 1 }, { vars: [['skipped', String(full)]] });
		snap(order === 'row' ? `Then ${plural(j, 'item')} along row ${i}. Offset = ${full} + ${j} = ${k}.` : `Then ${plural(i, 'item')} down column ${j}. Offset = ${full} + ${i} = ${k}.`, 1, { i, j, order, stage: 2 }, { vars: [['offset', String(k)]] });
		snap(`Each item takes ${plural(w, 'byte')}: address = ${B} + ${w} × ${k} = ${B + w * k}. No searching, so access is O(1).`, 2, { i, j, order, stage: 2 }, { vars: [['offset', String(k)], ['address', String(B + w * k)]], tone: 'ok' });
		return frames;
	};
	return {
		name: '2-D address',
		intro: `A 2-D array with ${R} rows and ${C} columns, indices from 0. See where A[i][j] really sits in memory.`,
		groups: [{
			fields: [
				{ id: 'i', label: 'Row i', type: 'int', value: '2' },
				{ id: 'j', label: 'Column j', type: 'int', value: '3' },
				{ id: 'b', label: 'Base', type: 'int', value: '1000' },
				{ id: 'w', label: 'Bytes each', type: 'int', value: '4' },
			],
			ops: [
				{ id: 'row', label: 'Row-major', code: [`// ${C} columns in each row`, `offset = i * ${C} + j;`, 'address = base + w * offset;'], run: go('row') },
				{ id: 'col', label: 'Column-major', code: [`// ${R} rows in each column`, `offset = j * ${R} + i;`, 'address = base + w * offset;'], run: go('col') },
			],
		}],
		reset() {},
		view: () => view(),
		legend: [['b', 'A[i][j]'], ['a', 'full rows or columns skipped'], ['c', 'items before it']],
	};
}
