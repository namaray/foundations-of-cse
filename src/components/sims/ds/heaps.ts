import { intIn, link, recorder, plural, SimError, type Edge, type Shape, type Sim, type Tone } from './core.ts';

interface Item { id: number; v: number }

function heap(max: boolean): Sim {
	const CAP = 15;
	const START = max ? [90, 70, 80, 20, 60, 50] : [10, 20, 15, 40, 30, 50];
	let uid = 0;
	let a: Item[] = [];
	const load = (vs: number[]) => { a = vs.map((v) => ({ id: uid++, v })); };
	load(START);
	const before = (p: number, q: number) => (max ? p > q : p < q); // p belongs above q
	const big = max ? 'larger' : 'smaller';
	const small = max ? 'smaller' : 'larger';

	interface H { tone?: Record<number, Tone>; size?: number; edge?: number }
	const view = (h: H = {}) => {
		const n = h.size ?? a.length; // the rest of the array is sorted output
		const nodes: Shape[] = [];
		const edges: Edge[] = [];
		const levels = Math.max(1, Math.ceil(Math.log2(a.length + 1)));
		const width = Math.max(2 ** (levels - 1) * 54, 200);
		const at = (i: number) => { const d = Math.floor(Math.log2(i + 1)); return { x: ((i + 1 - 2 ** d + 0.5) * width) / 2 ** d, y: d * 60 }; };
		const CW = a.length > 11 ? 42 : 48;
		const ax = width / 2 - ((a.length - 1) * CW) / 2;
		const ay = (levels - 1) * 60 + 74;
		a.forEach((it, i) => {
			const tone = h.tone?.[it.id] ?? '';
			if (i < n) {
				nodes.push({ id: `t${it.id}`, k: 'circle', ...at(i), r: 19, t: String(it.v), tone });
				nodes.push({ id: `i${i}`, k: 'text', x: at(i).x + 25, y: at(i).y - 15, t: String(i), small: true });
				if (i) edges.push(link(`e${i}`, at(Math.floor((i - 1) / 2)), at(i), 19, { tone: h.edge === i ? 'b' : '' }));
			}
			nodes.push({ id: `s${i}`, k: 'text', x: ax + i * CW, y: ay + 32, t: String(i), small: true });
			nodes.push({ id: `a${it.id}`, k: 'box', x: ax + i * CW, y: ay, w: CW - 2, h: 36, t: String(it.v), tone: tone || (i >= n ? 'c' : '') });
		});
		if (!a.length) nodes.push({ id: 'empty', k: 'text', x: 0, y: 0, t: 'The heap is empty', small: true });
		return { nodes, edges };
	};
	type Snap = ReturnType<typeof recorder<H>>['snap'];
	const swap = (i: number, j: number) => { [a[i], a[j]] = [a[j], a[i]]; };

	/** Sifts a[i] down inside the first n items. Returns the number of swaps. */
	function down(i: number, n: number, snap: Snap, line: number[]) {
		let swaps = 0;
		for (;;) {
			const l = 2 * i + 1, r = l + 1;
			if (l >= n) { snap(swaps ? `${a[i].v} has no children now, so it stops here.` : `${a[i].v} has no children, so it can stay.`, line[0], { tone: { [a[i].id]: 'c' }, size: n }); return swaps; }
			const c = r < n && before(a[r].v, a[l].v) ? r : l;
			const kids = r < n ? `The children of ${a[i].v} are ${a[l].v} and ${a[r].v}; the ${big} is ${a[c].v}.` : `The only child of ${a[i].v} is ${a[l].v}.`;
			if (!before(a[c].v, a[i].v)) { snap(`${kids} ${a[i].v} is not ${small}, so it stays.`, line[0], { tone: { [a[i].id]: 'c', [a[c].id]: 'a' }, size: n }); return swaps; }
			snap(`${kids} ${a[i].v} is ${small}, so they must swap.`, line[0], { tone: { [a[i].id]: 'b', [a[c].id]: 'a' }, size: n, edge: c });
			swap(i, c);
			swaps++;
			snap(`Swap ${a[c].v} with ${a[i].v}.`, line[1], { tone: { [a[c].id]: 'b' }, size: n, edge: c });
			i = c;
		}
	}
	function build(snap: Snap, line: number, downLine: number[]) {
		const n = a.length;
		let swaps = 0;
		for (let i = Math.floor(n / 2) - 1; i >= 0; i--) {
			snap(`Index ${i}, value ${a[i].v}: sift it down.`, line, { tone: { [a[i].id]: 'b' } });
			swaps += down(i, n, snap, downLine);
		}
		return swaps;
	}
	const isHeap = () => a.every((x, i) => !i || !before(x.v, a[Math.floor((i - 1) / 2)].v));
	const need = () => { if (!isHeap()) throw new SimError('This is not a heap at the moment. Press “Build heap” first.'); };
	const list = (f: Record<string, string>) => {
		const parts = (f.list ?? '').split(/[\s,]+/).filter(Boolean);
		if (!parts.length || parts.some((p) => !/^-?\d{1,3}$/.test(p))) throw new SimError('Type whole numbers separated by spaces or commas, such as 4, 10, 3, 5, 1.');
		if (parts.length > CAP) throw new SimError(`Use at most ${CAP} numbers.`);
		return parts.map(Number);
	};

	return {
		name: max ? 'Max-heap' : 'Min-heap',
		intro: `Every parent is at least as ${max ? 'large' : 'small'} as its children. The tree and the array below it are the same data, drawn twice.`,
		groups: [
			{
				fields: [{ id: 'v', label: 'Value', type: 'int', value: max ? '85' : '12' }],
				ops: [
					{
						id: 'insert', label: 'Insert', code: ['a[n++] = x;  i = n - 1;', `while (i > 0 && a[i] ${max ? '>' : '<'} a[parent(i)]) {`, '    swap(a[i], a[parent(i)]);', '    i = parent(i);', '}'],
						run(f) {
							need();
							if (a.length === CAP) throw new SimError(`${CAP} items is as many as fit in this picture. Extract one first.`);
							const it = { id: uid++, v: intIn(f, 'v', -99, 999) };
							const { frames, snap } = recorder(view);
							a.push(it);
							let i = a.length - 1, swaps = 0;
							snap(`Put ${it.v} in the next free slot, index ${i}. The shape stays complete.`, 0, { tone: { [it.id]: 'b' } });
							while (i > 0) {
								const p = Math.floor((i - 1) / 2);
								if (!before(a[i].v, a[p].v)) { snap(`Its parent is ${a[p].v}, at index (${i} − 1) / 2 = ${p}. ${it.v} is not ${big}, so stop.`, 1, { tone: { [it.id]: 'c', [a[p].id]: 'a' } }); break; }
								snap(`Its parent is ${a[p].v}, at index (${i} − 1) / 2 = ${p}. ${it.v} is ${big}, so they must swap.`, 1, { tone: { [it.id]: 'b', [a[p].id]: 'a' }, edge: i });
								swap(i, p);
								swaps++;
								i = p;
								snap(`Swap. ${it.v} is now at index ${i}${i ? '' : ', the root'}.`, [2, 3], { tone: { [it.id]: 'b' } });
							}
							snap(`Done with ${plural(swaps, 'swap')}. It can never need more than the height of the tree: O(log n).`, undefined, { tone: { [it.id]: 'c' } }, { tone: 'ok' });
							return frames;
						},
					},
					{
						id: 'extract', label: max ? 'Extract max' : 'Extract min', code: ['x = a[0];', 'a[0] = a[--n];   // last item to the root', `while it is ${small} than its ${big} child:`, '    swap them;', 'return x;'],
						run() {
							need();
							if (!a.length) throw new SimError('The heap is empty.');
							const { frames, snap } = recorder(view);
							const top = a[0];
							snap(`The ${max ? 'largest' : 'smallest'} item is always at the root: ${top.v}.`, 0, { tone: { [top.id]: 'b' } });
							const last = a.pop()!;
							if (a.length) { a[0] = last; snap(`Move the last item, ${last.v}, to the root and shrink the heap by one.`, 1, { tone: { [last.id]: 'b' } }); down(0, a.length, snap, [2, 3]); }
							snap(`Return ${top.v}. Only one path was walked: O(log n).`, 4, {}, { tone: 'ok', vars: [['returned', String(top.v)]] });
							return frames;
						},
					},
				],
			},
			{
				fields: [{ id: 'list', label: 'Numbers', type: 'text', value: '4, 10, 3, 5, 1', wide: true }],
				ops: [
					{
						id: 'build', label: 'Build heap', code: ['// leaves are already heaps', 'for (i = n/2 - 1; i >= 0; i--)', '    sift_down(i):', `        compare with the ${big} child;`, '        swap if needed, and repeat;'],
						run(f) {
							load(list(f));
							const { frames, snap } = recorder(view);
							const n = a.length;
							snap(`The numbers as they are, not yet a heap. The last parent is at index ${n}/2 − 1 = ${Math.floor(n / 2) - 1}.`, n > 1 ? [0, 1] : 0, {});
							const s = build(snap, 1, [3, 4]);
							snap(`A heap after ${plural(s, 'swap')}. Most nodes are near the bottom and barely move, so building is O(n).`, undefined, {}, { tone: 'ok' });
							return frames;
						},
					},
					{
						id: 'sort', label: 'Heapsort', code: ['build a heap;', 'for (end = n - 1; end > 0; end--) {', '    swap(a[0], a[end]);', '    sift_down(0) in the first end items;', '}'],
						run(f) {
							const vs = list(f);
							if (vs.length > 9) throw new SimError('Use at most 9 numbers for heapsort, or the animation gets very long.');
							load(vs);
							const { frames, snap } = recorder(view);
							snap(`Sort ${vs.join(', ')}. First turn the numbers into a ${max ? 'max' : 'min'}-heap.`, 0, {});
							build(snap, 0, [0, 0]);
							snap(`It is a heap, so the ${max ? 'largest' : 'smallest'} number is at the root.`, 0, { tone: a.length ? { [a[0].id]: 'b' } : {} });
							for (let end = a.length - 1; end > 0; end--) {
								swap(0, end);
								snap(`Swap the root, ${a[end].v}, with the last heap item. ${a[end].v} is now in its final place.`, 2, { size: end, tone: { [a[0].id]: 'b' } });
								if (end > 1) down(0, end, snap, [3, 3]);
							}
							snap(`Sorted in ${max ? 'increasing' : 'decreasing'} order, inside the same array: O(n log n) time, O(1) extra space.`, undefined, { size: 0 }, { tone: 'ok' });
							return frames;
						},
					},
				],
			},
		],
		reset: () => load(START),
		clear: () => load([]),
		view: () => view(isHeap() ? {} : { size: 0 }),
		suggest: (id) => (id === 'insert' ? { v: String(max ? 10 + ((uid * 37) % 89) : 1 + ((uid * 23) % 60)) } : {}),
		legend: [['b', 'moving'], ['a', 'compared with'], ['c', 'in place']],
	};
}
export const maxHeap = () => heap(true);
export const minHeap = () => heap(false);
