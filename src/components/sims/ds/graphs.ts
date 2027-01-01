import { link, recorder, strip, type Edge, type Shape, type Sim, type Tone } from './core.ts';

interface G { at: [number, number][]; edges: [number, number][]; names?: string[] }
const R = 21;

const bigger: G = {
	at: [[0, 80], [120, 10], [120, 150], [250, 10], [250, 150], [380, 80], [500, 80]],
	edges: [[0, 1], [0, 2], [1, 3], [1, 4], [2, 4], [3, 5], [4, 5], [5, 6]],
};
const lesson: G = { at: [[0, 20], [0, 150], [130, 85], [260, 85]], edges: [[0, 1], [0, 2], [1, 2], [2, 3]] };
const pieces: G = { at: [[0, 20], [0, 150], [130, 85], [280, 20], [280, 150], [410, 85]], edges: [[0, 1], [0, 2], [1, 2], [3, 4], [4, 5]] };

export function traverse(): Sim {
	let g = bigger;
	const adj = (u: number) => g.edges.flatMap(([a, b]) => (a === u ? [b] : b === u ? [a] : [])).sort((p, q) => p - q);
	interface H { tone?: Record<number, Tone>; tree?: [number, number][]; hot?: [number, number]; label?: Record<number, string>; out?: number[]; wait?: number[]; waitLabel?: string }
	const view = (h: H = {}) => {
		const P = (i: number) => ({ x: g.at[i][0], y: g.at[i][1] });
		const has = (l: [number, number][] | undefined, a: number, b: number) => !!l?.some(([p, q]) => (p === a && q === b) || (p === b && q === a));
		const edges: Edge[] = g.edges.map(([a, b]) => link(`e${a}-${b}`, P(a), P(b), R, { tone: h.hot && has([h.hot], a, b) ? 'b' : has(h.tree, a, b) ? 'c' : '' }));
		const nodes: Shape[] = g.at.map((_, i) => ({ id: `v${i}`, k: 'circle', ...P(i), r: R, t: String(i), tone: h.tone?.[i] ?? '', top: h.label?.[i] }));
		if (h.out) nodes.push(...strip('out', 'Visited', h.out.map(String), -20, 222, () => 'c'));
		if (h.wait) nodes.push(...strip('w', h.waitLabel!, h.wait.map(String), -20, 264, () => 'a'));
		return { nodes, edges };
	};
	const start = (f: Record<string, string>) => Math.min(Number(f.s), g.at.length - 1);
	const missed = (seen: number) => (seen < g.at.length ? ` ${g.at.length - seen} vertices were never reached, so the graph is not connected.` : '');
	const swap = (to: G, text: string) => () => { g = to; const { frames, snap } = recorder(view); snap(text, undefined, {}); return frames; };

	return {
		name: 'BFS and DFS',
		intro: 'Run both from the same vertex and compare the order. Neighbours are always tried in increasing order.',
		groups: [
			{
				fields: [{ id: 's', label: 'Start at', type: 'select', value: '0', options: [0, 1, 2, 3, 4, 5, 6].map((i) => [String(i), String(i)]) }],
				ops: [
					{
						id: 'bfs', label: 'BFS', code: ['mark s visited; dist[s] = 0; enqueue s', 'while the queue is not empty:', '    u = dequeue', '    for each neighbour v of u:', '        if v is not visited:', '            mark v; dist[v] = dist[u] + 1; enqueue v'],
						run(f) {
							const s = start(f);
							const { frames, snap } = recorder(view);
							const dist: Record<number, number> = { [s]: 0 };
							const tone: Record<number, Tone> = { [s]: 'a' };
							const tree: [number, number][] = [], out: number[] = [], q = [s];
							const h = (x: Partial<H> = {}): H => ({ tone: { ...tone }, tree: [...tree], out: [...out], wait: [...q], waitLabel: 'Queue', label: Object.fromEntries(Object.entries(dist).map(([k, d]) => [k, `dist ${d}`])), ...x });
							snap(`Start at ${s}: distance 0. Put it in the queue.`, 0, h());
							while (q.length) {
								const u = q.shift()!;
								out.push(u);
								tone[u] = 'b';
								snap(`Take ${u} from the front of the queue.`, [1, 2], h());
								for (const v of adj(u)) {
									if (v in dist) { snap(`${v} has been seen already. Skip it.`, [3, 4], h({ hot: [u, v] })); continue; }
									dist[v] = dist[u] + 1;
									tone[v] = 'a';
									tree.push([u, v]);
									q.push(v);
									snap(`${v} is new: distance ${dist[u]} + 1 = ${dist[v]}. It joins the back of the queue.`, 5, h({ hot: [u, v] }));
								}
								tone[u] = 'c';
							}
							snap(`Order: ${out.join(', ')}. Near vertices come before far ones, so each distance is the fewest edges possible.${missed(out.length)}`, 1, h(), { tone: 'ok' });
							return frames;
						},
					},
					{
						id: 'dfs', label: 'DFS', code: ['DFS(u):', '    mark u visited', '    for each neighbour v of u:', '        if v is not visited:', '            DFS(v)', '    return   // backtrack'],
						run(f) {
							const s = start(f);
							const { frames, snap } = recorder(view);
							const seen = new Set<number>();
							const tone: Record<number, Tone> = {};
							const tree: [number, number][] = [], out: number[] = [], st: number[] = [];
							const h = (x: Partial<H> = {}): H => ({ tone: { ...tone }, tree: [...tree], out: [...out], wait: [...st], waitLabel: 'Call stack', ...x });
							const go = (u: number, from?: number) => {
								seen.add(u);
								out.push(u);
								st.push(u);
								if (from !== undefined) { tone[from] = 'a'; tree.push([from, u]); }
								tone[u] = 'b';
								snap(from === undefined ? `Start at ${u} and mark it visited.` : `${u} is new, so go there at once and leave ${from} waiting.`, from === undefined ? [0, 1] : [3, 4], h(from === undefined ? {} : { hot: [from, u] }));
								for (const v of adj(u)) {
									if (v === from) continue;
									if (seen.has(v)) { snap(`From ${u}: ${v} has been visited already. Skip it.`, [2, 3], h({ hot: [u, v] })); continue; }
									go(v, u);
									tone[v] = 'c';
									tone[u] = 'b';
									snap(`Nothing new left at ${v}, so go back to ${u}.`, 5, h());
								}
								st.pop();
							};
							go(s);
							tone[s] = 'c';
							snap(`Order: ${out.join(', ')}. DFS follows one path as deep as it can before trying another.${missed(out.length)}`, undefined, h(), { tone: 'ok' });
							return frames;
						},
					},
				],
			},
			{
				label: 'Graph',
				fields: [],
				ops: [
					{ id: 'g1', label: 'Seven vertices', run: swap(bigger, 'Seven vertices. BFS and DFS give different orders here.') },
					{ id: 'g2', label: 'Lesson example', run: swap(lesson, 'The small example graph from this lesson. Starting at 0, both orders happen to be 0, 1, 2, 3.') },
					{ id: 'g3', label: 'Two pieces', run: swap(pieces, 'This graph is in two pieces. Starting at 0, can either search reach vertex 5?') },
				],
			},
		],
		reset: () => { g = bigger; },
		view: () => view(),
		legend: [['b', 'current'], ['a', 'waiting'], ['c', 'finished']],
	};
}

export function topological(): Sim {
	const names = ['A', 'B', 'C', 'D', 'E', 'F'];
	const at: [number, number][] = [[0, 20], [0, 150], [150, 85], [300, 20], [300, 150], [440, 85]];
	const base: [number, number][] = [[0, 2], [1, 2], [0, 3], [2, 3], [2, 4], [3, 5], [4, 5]];
	let edges = base;
	interface H { tone?: Record<number, Tone>; deg?: number[]; gone?: Set<number>; out?: string[]; wait?: number[] }
	const degrees = () => names.map((_, v) => edges.filter(([, b]) => b === v).length);
	const view = (h: H = {}) => {
		const P = (i: number) => ({ x: at[i][0], y: at[i][1] });
		const deg = h.deg ?? degrees();
		const es: Edge[] = edges.map(([a, b]) => link(`e${a}-${b}`, P(a), P(b), R, { arrow: true, dash: h.gone?.has(a), tone: h.tone?.[a] === 'b' ? 'b' : '' }));
		const nodes: Shape[] = at.map((_, i) => ({ id: `v${i}`, k: 'circle', ...P(i), r: R, t: names[i], tone: h.tone?.[i] ?? '', bot: h.gone?.has(i) ? undefined : `in: ${deg[i]}` }));
		if (h.out) nodes.push(...strip('out', 'Order', h.out, -20, 232, () => 'c'));
		if (h.wait) nodes.push(...strip('w', 'Queue', h.wait.map((i) => names[i]), -20, 274, () => 'a'));
		return { nodes, edges: es };
	};
	return {
		name: 'Topological sort',
		intro: 'An arrow A → C means A must come before C, like a course prerequisite. “in” counts the arrows still pointing at a vertex.',
		groups: [{
			fields: [],
			ops: [
				{
					id: 'kahn', label: 'Run Kahn’s algorithm', code: ['count the arrows into each vertex;', 'enqueue every vertex with in-degree 0;', 'while the queue is not empty:', '    u = dequeue; output u;', '    for each arrow u → v: in[v]--;', '        if in[v] == 0, enqueue v;', 'if some vertex was never output: cycle!'],
					run() {
						const { frames, snap } = recorder(view);
						const deg = degrees();
						const tone: Record<number, Tone> = {};
						const gone = new Set<number>();
						const out: string[] = [];
						const q = names.map((_, i) => i).filter((i) => !deg[i]);
						const h = (): H => ({ tone: { ...tone }, deg: [...deg], gone: new Set(gone), out: [...out], wait: [...q] });
						snap('Count the arrows into each vertex. 0 means nothing has to come before it.', 0, { deg, out: [], wait: [] });
						q.forEach((i) => { tone[i] = 'a'; });
						snap(`${q.map((i) => names[i]).join(' and ')} ${q.length > 1 ? 'have' : 'has'} in-degree 0, so ${q.length > 1 ? 'they go' : 'it goes'} in the queue.`, 1, h());
						while (q.length) {
							const u = q.shift()!;
							out.push(names[u]);
							tone[u] = 'b';
							const hit = edges.filter(([a]) => a === u).map(([, b]) => b);
							const ready: number[] = [];
							for (const v of hit) if (--deg[v] === 0) { ready.push(v); q.push(v); tone[v] = 'a'; }
							snap(`Output ${names[u]}. ${hit.length ? `Its arrows no longer count, so ${hit.map((v) => `${names[v]} drops to ${deg[v]}`).join(' and ')}.${ready.length ? ` ${ready.map((v) => names[v]).join(' and ')} can join the queue.` : ''}` : 'It has no outgoing arrows.'}`, ready.length ? [3, 4, 5] : [3, 4], h());
							tone[u] = 'c';
							gone.add(u);
						}
						if (out.length < names.length) {
							const left = names.filter((_, i) => !gone.has(i));
							left.forEach((n) => { tone[names.indexOf(n)] = 'bad'; });
							snap(`The queue is empty but ${left.join(', ')} were never output. Each of them is waiting for another one: there is a cycle, so no order exists.`, 6, h(), { tone: 'bad' });
						} else snap(`A valid order: ${out.join(', ')}. Every arrow points from earlier to later. O(V + E).`, undefined, h(), { tone: 'ok' });
						return frames;
					},
				},
				{
					id: 'cycle', label: 'Add or remove a cycle',
					run() {
						const on = edges === base;
						edges = on ? [...base, [5, 2]] : base;
						const { frames, snap } = recorder(view);
						snap(on ? 'Added F → C. Now C → D → F → C is a cycle. Run the algorithm and see what gets stuck.' : 'Removed F → C. The graph has no cycle again.', undefined, {});
						return frames;
					},
				},
			],
		}],
		reset: () => { edges = base; },
		view: () => view(),
		legend: [['b', 'output now'], ['a', 'ready, in the queue'], ['c', 'done']],
	};
}
