import { intIn, link, recorder, plural, SimError, type Edge, type Shape, type Sim, type Tone } from './core.ts';

function forest(smart: boolean): Sim {
	const N = 8;
	let parent: number[] = [], rank: number[] = [];
	const reset = () => { parent = Array.from({ length: N }, (_, i) => i); rank = Array(N).fill(0); };
	reset();
	interface H { tone?: Record<number, Tone>; hot?: number[] }
	const view = (h: H = {}) => {
		const nodes: Shape[] = [];
		const edges: Edge[] = [];
		const kids = (p: number) => parent.flatMap((q, i) => (q === p && i !== p ? [i] : []));
		const at: { x: number; y: number }[] = [];
		let cx = 0;
		const place = (v: number, d: number): number => {
			const ks = kids(v);
			let x: number;
			if (!ks.length) { x = cx; cx += 58; }
			else { const xs = ks.map((k) => place(k, d + 1)); x = (xs[0] + xs[xs.length - 1]) / 2; }
			at[v] = { x, y: d * 58 };
			return x;
		};
		for (let i = 0; i < N; i++) if (parent[i] === i) { place(i, 0); cx += 14; }
		for (let i = 0; i < N; i++) {
			const root = parent[i] === i;
			nodes.push({ id: `v${i}`, k: 'circle', ...at[i], r: 19, t: String(i), tone: h.tone?.[i] ?? '', top: root && smart ? `rank ${rank[i]}` : undefined });
			if (!root) edges.push(link(`e${i}`, at[i], at[parent[i]], 19, { arrow: true, tone: h.hot?.includes(i) ? 'b' : '' }));
			const x = 20 + i * 58;
			nodes.push({ id: `p${i}`, k: 'box', x, y: -92, w: 58, h: 34, t: String(parent[i]), tone: h.tone?.[i] ?? '', bot: undefined, top: String(i) });
		}
		nodes.push({ id: 'pl', k: 'text', x: -18, y: -92, t: 'parent', small: true, anchor: 'end' });
		return { nodes, edges };
	};
	type Snap = ReturnType<typeof recorder<H>>['snap'];
	function find(x: number, snap: Snap, lines: { walk: number; root: number; press: number }) {
		const path = [x];
		while (parent[path[path.length - 1]] !== path[path.length - 1]) path.push(parent[path[path.length - 1]]);
		const r = path[path.length - 1];
		const steps = path.length - 1;
		if (!steps) { snap(`find(${x}): ${x} is its own parent, so it is a root.`, lines.root, { tone: { [x]: 'b' } }); return { r, steps }; }
		for (let i = 0; i < steps; i++) snap(`find(${x}): the parent of ${path[i]} is ${path[i + 1]}. ${i + 1 === steps ? `${r} is its own parent, so it is the root.` : 'Keep climbing.'}`, lines.walk, { tone: { ...Object.fromEntries(path.slice(0, i + 1).map((p) => [p, 'a' as Tone])), [path[i + 1]]: 'b' }, hot: path.slice(0, i + 1) });
		if (smart && steps > 1) {
			for (const p of path.slice(0, -2)) parent[p] = r;
			snap(`Path compression: ${path.slice(0, -2).join(' and ')} now ${steps > 2 ? 'point' : 'points'} straight at ${r}. The next find will take 1 step.`, lines.press, { tone: { ...Object.fromEntries(path.slice(0, -1).map((p) => [p, 'c' as Tone])), [r]: 'b' }, hot: path.slice(0, -1) });
		}
		return { r, steps };
	}
	const v = (f: Record<string, string>, k: string) => intIn(f, k, 0, N - 1, 'element');
	const same = (x: number, y: number) => { const up = (i: number): number => (parent[i] === i ? i : up(parent[i])); return up(x) === up(y); };
	const order: [number, number][] = smart ? [[0, 1], [2, 3], [0, 2], [4, 5], [6, 7], [4, 6], [0, 4]] : [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7]];
	return {
		name: smart ? 'Rank + path compression' : 'Without the two tricks',
		intro: smart ? 'Eight elements, each in its own group. Keep pressing Union, then find 7 twice and compare the steps.' : 'The same structure with no heuristics. Keep pressing Union and watch a tall chain grow, then find 0.',
		groups: [
			{
				fields: [{ id: 'x', label: 'x', type: 'int', value: '0' }, { id: 'y', label: 'y', type: 'int', value: '1' }],
				ops: [{
					id: 'union', label: 'Union',
					code: smart ? ['a = find(x); b = find(y);', 'if (a == b) return;      // same group', 'if (rank[a] < rank[b]) swap a and b;', 'parent[b] = a;', 'if (rank[a] == rank[b]) rank[a]++;'] : ['a = find(x); b = find(y);', 'if (a == b) return;      // same group', 'parent[a] = b;'],
					run(f) {
						const x = v(f, 'x'), y = v(f, 'y');
						if (x === y) throw new SimError('Choose two different elements.');
						const { frames, snap } = recorder(view);
						const L = { walk: 0, root: 0, press: 0 };
						let a = find(x, snap, L).r, b = find(y, snap, L).r;
						if (a === b) { snap(`Both have root ${a}, so they are already in the same group. Joining them would close a cycle.`, 1, { tone: { [a]: 'b' } }, { tone: 'bad' }); return frames; }
						if (!smart) { parent[a] = b; snap(`Different roots: hang ${a} under ${b}, with no check of which tree is taller.`, 2, { tone: { [a]: 'a', [b]: 'c' }, hot: [a] }, { tone: 'ok' }); return frames; }
						const tie = rank[a] === rank[b];
						if (rank[a] < rank[b]) [a, b] = [b, a];
						const why = tie ? `both have rank ${rank[a]}, so either can go on top` : `${b} has the smaller rank (${rank[b]} against ${rank[a]}), so it goes underneath`;
						parent[b] = a;
						if (tie) rank[a]++;
						snap(`Different roots: ${why}. ${b} now hangs under ${a}.${tie ? ` The rank of ${a} becomes ${rank[a]}.` : ' No rank changes.'}`, tie ? [3, 4] : [2, 3], { tone: { [a]: 'c', [b]: 'a' }, hot: [b] }, { tone: 'ok' });
						return frames;
					},
				}],
			},
			{
				fields: [{ id: 'z', label: 'Element', type: 'int', value: smart ? '7' : '0' }],
				ops: [{
					id: 'find', label: 'Find', code: smart ? ['if (parent[x] != x)', '    parent[x] = find(parent[x]);   // compress', 'return parent[x];'] : ['while (parent[x] != x)', '    x = parent[x];', 'return x;'],
					run(f) {
						const x = v(f, 'z');
						const { frames, snap } = recorder(view);
						const { r, steps } = find(x, snap, { walk: smart ? 0 : 1, root: 2, press: 1 });
						snap(`find(${x}) = ${r}, after ${plural(steps, 'step')}.${!smart && steps > 2 ? ' Every find from here costs the same again: up to O(n).' : ''}`, 2, { tone: { [r]: 'c' } }, { tone: 'ok', vars: [['steps', String(steps)]] });
						return frames;
					},
				}],
			},
		],
		reset,
		view: () => view(),
		suggest: (id) => { if (id !== 'union') return {}; const p = order.find(([x, y]) => !same(x, y)); return p ? { x: String(p[0]), y: String(p[1]) } : {}; },
		legend: [['b', 'looking at'], ['a', 'on the path'], ['c', 'result']],
	};
}
export const ranked = () => forest(true);
export const naive = () => forest(false);
