import { int, intIn, recorder, plural, SimError, type Edge, type Shape, type Sim, type Tone } from './core.ts';

interface N { id: number; v: number }
const GAP = 96;
const NULL = -1;

interface H {
	pos?: Map<number, [number, number]>;
	next?: Map<number, number>; // id -> id, or NULL
	tone?: Record<number, Tone>;
	hotEdge?: number[]; // edges leaving these nodes
	ptr?: Record<string, number | undefined>; // name -> node id or NULL
	nodes?: N[];
}

/** Draws a chain of two-part nodes, its pointers and the named variables underneath. */
function draw(list: N[], h: H) {
	const all = h.nodes ?? list;
	const pos = new Map<number, [number, number]>(list.map((n, i) => [n.id, [i * GAP, 0]]));
	for (const [k, p] of h.pos ?? []) pos.set(k, p);
	const next = new Map<number, number>(list.map((n, i) => [n.id, list[i + 1]?.id ?? NULL]));
	for (const [k, v] of h.next ?? []) next.set(k, v);
	const nullX = Math.max(list.length, 1) * GAP - 12;
	const nodes: Shape[] = [];
	const edges: Edge[] = [];
	let nullUsed = false;
	for (const n of all) {
		const [x, y] = pos.get(n.id)!;
		const tone = h.tone?.[n.id] ?? '';
		nodes.push({ id: `d${n.id}`, k: 'box', x: x - 11, y, w: 42, h: 38, t: String(n.v), tone });
		nodes.push({ id: `p${n.id}`, k: 'box', x: x + 20, y, w: 20, h: 38, t: '•', tone });
		const to = next.get(n.id)!;
		const hot = h.hotEdge?.includes(n.id);
		const e: Partial<Edge> = { tone: hot ? 'b' : '', arrow: true };
		if (to === NULL) {
			if (y !== 0) continue; // a new node that is not linked yet
			const first = list[0]?.id === n.id && list.length > 1;
			if (first) { nodes.push({ id: 'null-l', k: 'text', x: x - 62, y, t: 'NULL', small: true }); edges.push({ id: `n${n.id}`, x1: x - 32, y1: y, x2: x - 42, y2: y, ...e }); continue; }
			nullUsed = true;
			edges.push({ id: `n${n.id}`, x1: x + 20, y1: y, x2: nullX - 20, y2: 0, ...e });
			continue;
		}
		const [tx, ty] = pos.get(to)!;
		if (ty === y && tx > x + GAP + 1) edges.push({ id: `n${n.id}`, x1: x + 20, y1: y - 19, x2: tx - 11, y2: ty - 21, bend: -34, ...e });
		else if (ty === y && tx > x) edges.push({ id: `n${n.id}`, x1: x + 20, y1: y, x2: tx - 34, y2: ty, ...e });
		else if (ty === y) edges.push({ id: `n${n.id}`, x1: x + 20, y1: y - 19, x2: tx - 6, y2: ty - 21, bend: 20, ...e });
		else edges.push({ id: `n${n.id}`, x1: x + 20, y1: y, x2: tx - (ty < y ? 11 : 34), y2: ty < y ? ty + 21 : ty, ...e });
	}
	if (nullUsed || !all.length) nodes.push({ id: 'null', k: 'text', x: all.length ? nullX : 30, y: 0, t: 'NULL', small: true });
	// named pointers, stacked when two share a node
	const stack = new Map<number, number>();
	for (const [name, id] of Object.entries(h.ptr ?? {})) {
		if (id === undefined) continue;
		const [x, y] = id === NULL ? [all.length ? nullX : 30, 0] : pos.get(id)!;
		const k = stack.get(id) ?? 0;
		stack.set(id, k + 1);
		const px = id === NULL ? x : x - 4;
		nodes.push({ id: `v-${name}`, k: 'text', x: px, y: y + 52 + k * 18, t: name, tone: 'b' });
		if (!k) edges.push({ id: `v-${name}`, x1: px, y1: y + 42, x2: px, y2: y + (id === NULL ? 12 : 23), tone: 'b', arrow: true });
	}
	return { nodes, edges };
}

export function singly(): Sim {
	const MAX = 7;
	let uid = 0;
	let list: N[] = [];
	const load = (vs: number[]) => { list = vs.map((v) => ({ id: uid++, v })); };
	const START = [10, 20, 30, 40];
	load(START);
	const view = (h: H = {}) => draw(list, { ...h, ptr: { ...(h.ptr ?? {}), head: h.ptr && 'head' in h.ptr ? h.ptr.head : list[0]?.id ?? NULL } });
	const room = () => { if (list.length >= MAX) throw new SimError(`${MAX} nodes is as many as fit in this picture. Delete one first.`); };
	const fresh = (f: Record<string, string>) => { room(); return { id: uid++, v: intIn(f, 'v', -999, 999) }; };

	return {
		name: 'Singly linked list',
		intro: 'Each node stores a value and a pointer to the next node. Watch which pointers change, and in what order.',
		groups: [
			{
				fields: [{ id: 'v', label: 'Value', type: 'int', value: '25' }, { id: 'after', label: 'After node', type: 'int', value: '20' }],
				ops: [
					{
						id: 'after', label: 'Insert after', code: ['n = new_node(x);', 'n->next = prev->next;', 'prev->next = n;'],
						run(f) {
							room();
							const key = int(f, 'after', 'node to insert after');
							const i = list.findIndex((n) => n.v === key);
							if (i < 0) throw new SimError(`There is no node ${key} to insert after.`);
							const n = fresh(f);
							const prev = list[i], nxt = list[i + 1];
							const { frames, snap } = recorder(view);
							const nodes = [...list, n];
							const pos = new Map<number, [number, number]>([[n.id, [(i + 0.5) * GAP, 92]]]);
							const tone: Record<number, Tone> = { [prev.id]: 'a', [n.id]: 'b' };
							snap(`prev is the node ${prev.v}. Make a new node for ${n.v}. It is not linked to anything yet.`, 0, { nodes, pos, next: new Map([[n.id, NULL]]), tone, ptr: { prev: prev.id } });
							const step1 = new Map([[n.id, nxt?.id ?? NULL]]);
							snap(`First: point the new node at ${nxt ? nxt.v : 'NULL'}, so the rest of the list cannot be lost.`, 1, { nodes, pos, next: step1, tone, hotEdge: [n.id], ptr: { prev: prev.id } });
							snap(`Second: point ${prev.v} at the new node. The list is joined again.`, 2, { nodes, pos, next: new Map([...step1, [prev.id, n.id]]), tone, hotEdge: [prev.id], ptr: { prev: prev.id } });
							list.splice(i + 1, 0, n);
							snap(`${n.v} is in place. Only two pointers changed and no node moved in memory: O(1).`, undefined, { tone: { [n.id]: 'c' } }, { tone: 'ok' });
							return frames;
						},
					},
					{
						id: 'head', label: 'Insert at head', code: ['n = new_node(x);', 'n->next = head;', 'head = n;'],
						run(f) {
							const n = fresh(f);
							const old = list[0]?.id ?? NULL;
							const { frames, snap } = recorder(view);
							const nodes = [...list, n];
							const pos = new Map<number, [number, number]>([[n.id, [-GAP * 0.95, 92]]]);
							snap(`Make a new node for ${n.v}.`, 0, { nodes, pos, next: new Map([[n.id, NULL]]), tone: { [n.id]: 'b' }, ptr: { head: old } });
							snap(old === NULL ? 'The list is empty, so its next is NULL.' : `Point it at the current head, ${list[0].v}.`, 1, { nodes, pos, next: new Map([[n.id, old]]), tone: { [n.id]: 'b' }, hotEdge: [n.id], ptr: { head: old } });
							list.unshift(n);
							snap(`Move head to the new node. However long the list is, this takes the same few steps: O(1).`, 2, { tone: { [n.id]: 'c' } }, { tone: 'ok' });
							return frames;
						},
					},
					{
						id: 'tail', label: 'Insert at tail', code: ['n = new_node(x);', 'if (!head) { head = n; return; }', 'p = head;', 'while (p->next) p = p->next;', 'p->next = n;'],
						run(f) {
							const n = fresh(f);
							const { frames, snap } = recorder(view);
							const nodes = [...list, n];
							const pos = new Map<number, [number, number]>([[n.id, [list.length * GAP, 92]]]);
							const base = { nodes, pos, next: new Map([[n.id, NULL]]) };
							snap(`Make a new node for ${n.v}.`, 0, { ...base, tone: { [n.id]: 'b' } });
							list.forEach((p, i) => {
								const last = i === list.length - 1;
								snap(last ? `${p.v} has next = NULL, so it is the last node.` : i ? `Keep walking: p is now ${p.v}.` : `Start at the head, ${p.v}, and walk to the end.`, i ? 3 : [2, 3], { ...base, tone: { [n.id]: 'b', [p.id]: 'a' }, ptr: { p: p.id } });
							});
							const k = list.length;
							list.push(n);
							snap(k ? `Point the last node at ${n.v}. Walking there took ${plural(k, 'step')}, so this is O(n) unless you also keep a tail pointer.` : `The list was empty, so ${n.v} becomes the head.`, k ? 4 : 1, { tone: { [n.id]: 'c' }, hotEdge: k ? [list[k - 1].id] : [] }, { tone: 'ok' });
							return frames;
						},
					},
				],
			},
			{
				fields: [{ id: 'key', label: 'Key', type: 'int', value: '30' }],
				ops: [
					{
						id: 'delete', label: 'Delete', code: ['cur = head; prev = NULL;', 'while (cur && cur->data != key)', '    { prev = cur; cur = cur->next; }', 'if (!cur) return;', 'if (prev) prev->next = cur->next;', 'else head = cur->next;', 'free(cur);'],
						run(f) {
							const key = int(f, 'key', 'key');
							if (!list.length) throw new SimError('The list is empty.');
							const { frames, snap } = recorder(view);
							for (let i = 0; i < list.length; i++) {
								const cur = list[i], prev = list[i - 1];
								const ptr = { cur: cur.id, prev: prev?.id };
								if (cur.v !== key) { snap(`cur is ${cur.v}, not ${key}. Remember it as prev and move on.`, i ? [1, 2] : [0, 1, 2], { tone: { [cur.id]: 'a' }, ptr }); continue; }
								snap(`cur is ${key}: this is the one to delete.`, 1, { tone: { [cur.id]: 'bad' }, ptr });
								const nxt = list[i + 1];
								if (prev) snap(`Point ${prev.v} past it, at ${nxt ? nxt.v : 'NULL'}. Now nothing leads to ${key}.`, 4, { tone: { [cur.id]: 'bad' }, ptr, pos: new Map([[cur.id, [i * GAP, 70]]]), next: new Map([[prev.id, nxt?.id ?? NULL]]), hotEdge: [prev.id] });
								else snap(`It is the head, so move head to ${nxt ? nxt.v : 'NULL'}.`, 5, { tone: { [cur.id]: 'bad' }, ptr: { cur: cur.id, head: nxt?.id ?? NULL } });
								list.splice(i, 1);
								snap(`Free the node. The pointer change was O(1); finding the node was O(n).`, 6, {}, { tone: 'ok' });
								return frames;
							}
							snap(`Reached NULL without finding ${key}, so nothing is deleted.`, 3, { ptr: { cur: NULL } }, { tone: 'bad' });
							return frames;
						},
					},
					{
						id: 'search', label: 'Search', code: ['p = head;', 'while (p && p->data != key)', '    p = p->next;', 'return p;'],
						run(f) {
							const key = int(f, 'key', 'key');
							const { frames, snap } = recorder(view);
							for (let i = 0; i < list.length; i++) {
								const p = list[i];
								const hit = p.v === key;
								snap(hit ? `p is ${key}. Found it after visiting ${plural(i + 1, 'node')}.` : `p is ${p.v}, not ${key}. Follow its next pointer.`, hit ? 3 : i ? [1, 2] : [0, 1, 2], { tone: { [p.id]: hit ? 'c' : 'b' }, ptr: { p: p.id } }, { tone: hit ? 'ok' : undefined });
								if (hit) return frames;
							}
							snap(`p is NULL: ${key} is not in the list. There is no way to jump ahead, so search is O(n) even if the list is sorted.`, 3, { ptr: { p: NULL } }, { tone: 'bad' });
							return frames;
						},
					},
				],
			},
			{
				label: 'Classic problems',
				fields: [],
				ops: [
					{
						id: 'reverse', label: 'Reverse', code: ['prev = NULL; cur = head;', 'while (cur) {', '    next = cur->next;   // save the rest', '    cur->next = prev;   // turn the link', '    prev = cur;', '    cur = next;', '}', 'return prev;'],
						run() {
							if (list.length < 2) throw new SimError('Add at least two nodes to reverse.');
							const { frames, snap } = recorder(view);
							const links = new Map<number, number>();
							const tone: Record<number, Tone> = {};
							const head = list[0].id;
							snap('cur starts at the head and prev at NULL. Each step turns one link around.', 0, { ptr: { head, cur: head } });
							list.forEach((cur, i) => {
								const nxt = list[i + 1], prev = list[i - 1];
								links.set(cur.id, prev?.id ?? NULL);
								tone[cur.id] = 'c';
								snap(`Save next (${nxt ? nxt.v : 'NULL'}), then point ${cur.v} back at ${prev ? prev.v : 'NULL'}.`, [2, 3], { next: new Map(links), tone: { ...tone, [cur.id]: 'b' }, hotEdge: [cur.id], ptr: { head, prev: prev?.id, cur: cur.id, next: nxt?.id } });
								if (nxt) snap(`Move along: prev is ${cur.v}, cur is ${nxt.v}.`, [4, 5], { next: new Map(links), tone: { ...tone }, ptr: { head, prev: cur.id, cur: nxt.id } });
							});
							list = [...list].reverse();
							snap('cur is NULL, so prev is the new head. One pass and three pointers: O(n) time, O(1) extra space.', 7, {}, { tone: 'ok' });
							return frames;
						},
					},
					{
						id: 'middle', label: 'Find the middle', code: ['slow = fast = head;', 'while (fast && fast->next) {', '    slow = slow->next;', '    fast = fast->next->next;', '}', 'return slow;'],
						run() {
							if (!list.length) throw new SimError('The list is empty.');
							const { frames, snap } = recorder(view);
							let s = 0, q = 0;
							const at = (i: number) => list[i]?.id ?? NULL;
							snap('Both pointers start at the head. slow moves 1 node at a time, fast moves 2.', 0, { ptr: { slow: at(0), fast: at(0) } });
							while (q < list.length && q + 1 < list.length) { s++; q += 2; snap(`slow moves to ${list[s].v}; fast moves two, to ${list[q]?.v ?? 'NULL'}.`, [2, 3], { tone: { [list[s].id]: 'b' }, ptr: { slow: at(s), fast: at(q) } }); }
							snap(`fast has reached the end, so slow is at the middle: ${list[s].v}. One pass, no counting.`, 5, { tone: { [list[s].id]: 'c' }, ptr: { slow: at(s), fast: at(q) } }, { tone: 'ok' });
							return frames;
						},
					},
				],
			},
		],
		reset: () => load(START),
		clear: () => load([]),
		view: () => view(),
		suggest: (id) => (['after', 'head', 'tail'].includes(id) ? { v: String(10 + ((uid * 17) % 89)) } : {}),
		legend: [['b', 'looking at'], ['a', 'prev, or already visited'], ['c', 'result']],
	};
}

export function cycle(): Sim {
	let n = 7, back = 3;
	const ids = () => Array.from({ length: n }, (_, i) => i);
	const view = (h: { slow?: number; fast?: number; met?: boolean } = {}) => {
		const list = ids().map((i) => ({ id: i, v: i + 1 }));
		const tone: Record<number, Tone> = {};
		if (h.slow !== undefined) tone[h.slow] = h.met ? 'c' : 'a';
		if (h.fast !== undefined && h.fast >= 0 && !h.met) tone[h.fast] = 'b';
		const s = draw(list, { tone, ptr: { slow: h.slow, fast: h.fast } });
		if (back >= 0) {
			s.nodes = s.nodes.filter((x) => x.id !== 'null');
			s.edges = s.edges.filter((e) => e.id !== `n${n - 1}`);
			const a = (n - 1) * GAP + 20, b = back * GAP - 6;
			s.edges.push(back === n - 1
				? { id: 'back', x1: a, y1: -19, x2: b - 10, y2: -21, bend: 26, arrow: true }
				: { id: 'back', x1: a, y1: -19, x2: b, y2: -21, bend: 24 + (n - 1 - back) * 9, arrow: true });
		}
		return s;
	};
	return {
		name: 'Cycle detection',
		intro: 'Does the last node link back into the list? Floyd’s method finds out with two pointers and no extra memory.',
		groups: [{
			fields: [
				{ id: 'n', label: 'Nodes', type: 'int', value: '7' },
				{ id: 'to', label: 'Last node links to (0 = NULL)', type: 'int', value: '4' },
			],
			ops: [{
				id: 'floyd', label: 'Run slow and fast', code: ['slow = fast = head;', 'while (fast && fast->next) {', '    slow = slow->next;', '    fast = fast->next->next;', '    if (slow == fast) return 1;', '}', 'return 0;'],
				run(f) {
					const nn = intIn(f, 'n', 1, 8, 'number of nodes');
					const to = intIn(f, 'to', 0, nn, 'node the last one links to');
					n = nn;
					back = to - 1;
					const { frames, snap } = recorder(view);
					const step = (i: number) => (i < 0 ? -1 : i + 1 < n ? i + 1 : back >= 0 ? back : -1);
					let s = 0, q = 0, k = 0;
					const name = (i: number) => (i < 0 ? 'NULL' : `node ${i + 1}`);
					snap('Both start at node 1. slow moves 1 link each turn, fast moves 2.', 0, { slow: 0, fast: 0 });
					while (q >= 0 && step(q) >= 0) {
						s = step(s);
						q = step(step(q));
						k++;
						if (s === q) { snap(`Turn ${k}: they meet at ${name(s)}, so there is a cycle. Inside it, fast gains one link on slow every turn, so it must catch up.`, [2, 3, 4], { slow: s, fast: q, met: true }, { tone: 'ok', vars: [['turns', String(k)]] }); return frames; }
						snap(`Turn ${k}: slow is at ${name(s)}, fast is at ${name(q)}.`, [2, 3], { slow: s, fast: q }, { vars: [['turns', String(k)]] });
					}
					snap('fast ran off the end, so the list stops at NULL: no cycle.', 6, { slow: s, fast: q }, { tone: 'ok', vars: [['turns', String(k)]] });
					return frames;
				},
			}],
		}],
		reset: () => { n = 7; back = 3; },
		view: () => view(),
		legend: [['a', 'slow'], ['b', 'fast'], ['c', 'they meet']],
	};
}
