import { intIn, recorder, plural, SimError, type Edge, type Shape, type Sim, type Tone } from './core.ts';
import { balance, drawTree, inorder, type T, type TreeHints } from './binary.ts';

const MAX = 15;
const key = (f: Record<string, string>, id = 'k') => intIn(f, id, -999, 999, 'key');
const bfText = (b: number) => (b > 0 ? `+${b}` : b < 0 ? `−${-b}` : '0');

// ---------- AVL ----------
export function avl(): Sim {
	let uid = 0;
	let root: T | null = null;
	const QUEUE = [25, 28, 40, 50, 35, 5, 3]; // 10, 20, 30, 25, 28 is the lesson's example
	const view = (h: TreeHints = {}) => drawTree(root, { bf: true, ...h });
	const set = (p: T | null, old: T, now: T | null) => { if (!p) root = now; else if (p.l === old) p.l = now; else p.r = now; };
	const rotR = (z: T, p: T | null) => { const y = z.l!; z.l = y.r; y.r = z; set(p, z, y); return y; };
	const rotL = (z: T, p: T | null) => { const y = z.r!; z.r = y.l; y.l = z; set(p, z, y); return y; };

	/** Walks back up `path` (root first), fixing what is out of balance. */
	type Snap = ReturnType<typeof recorder<TreeHints>>['snap'];
	function rebalance(path: T[], inserting: boolean, snap: Snap | null) {
		let fixes = 0;
		for (let i = path.length - 1; i >= 0; i--) {
			const z = path[i], p = path[i - 1] ?? null;
			const b = balance(z);
			if (Math.abs(b) < 2) { snap?.(`Back up to ${z.k}: balance ${bfText(b)}, fine.`, 1, { tone: { [z.id]: 'a' } }); continue; }
			const left = b > 0;
			const y = (left ? z.l : z.r)!;
			const inner = left ? balance(y) < 0 : balance(y) > 0;
			const name = left ? (inner ? 'LR' : 'LL') : inner ? 'RL' : 'RR';
			const x = (left ? (inner ? y.r : y.l) : inner ? y.l : y.r)!;
			const line = { LL: 2, RR: 3, LR: 4, RL: 5 }[name];
			snap?.(`${z.k} has balance ${bfText(b)}: too heavy on the ${left ? 'left' : 'right'}. From ${z.k} the long path goes ${left ? 'left' : 'right'} to ${y.k}, then ${(left ? !inner : inner) ? 'left' : 'right'} to ${x.k}: the ${name} case.`, line, { tone: { [z.id]: 'bad', [y.id]: 'b', [x.id]: 'b' }, path: [y.id, x.id], badBf: z.id });
			if (inner) {
				if (left) rotL(y, z); else rotR(y, z);
				snap?.(`First rotate ${left ? 'left' : 'right'} at ${y.k}, which puts all three in a straight line.`, line, { tone: { [z.id]: 'bad', [x.id]: 'b', [y.id]: 'b' }, badBf: z.id });
			}
			const top = left ? rotR(z, p) : rotL(z, p);
			fixes++;
			snap?.(`Rotate ${left ? 'right' : 'left'} at ${z.k}. ${top.k} moves up, ${z.k} moves down, and left-to-right order is unchanged.`, line, { tone: { [top.id]: 'c', [z.id]: 'c', [(inner ? y : x).id]: 'c' } });
			if (inserting) break;
		}
		return fixes;
	}
	function insert(k: number, snap: Snap | null) {
		const n: T = { id: uid++, k, l: null, r: null };
		const path: T[] = [];
		let t = root;
		while (t) {
			path.push(t);
			const left = k < t.k;
			snap?.(`${k} is ${left ? 'smaller' : 'larger'} than ${t.k}: go ${left ? 'left' : 'right'}.`, 0, { tone: { [t.id]: 'b' }, path: path.map((p) => p.id), float: n, floatAt: t.id });
			t = left ? t.l : t.r;
		}
		const p = path[path.length - 1];
		if (!p) root = n; else if (k < p.k) p.l = n; else p.r = n;
		snap?.(p ? `Attach ${k} as a leaf. Now walk back up and check each balance factor.` : `${k} becomes the root.`, [0, 1], { tone: { [n.id]: 'c' } });
		return rebalance(path, true, snap);
	}
	const load = (ks: number[]) => { root = null; ks.forEach((k) => insert(k, null)); };
	load([10, 20, 30]);
	const has = (k: number) => inorder(root).some((n) => n.k === k);
	const code = ['insert or delete as in a normal BST;', 'walk back up, checking left height − right height;', 'LL (+2): rotate right', 'RR (−2): rotate left', 'LR: rotate the child left, then the node right', 'RL: rotate the child right, then the node left'];

	return {
		name: 'AVL tree',
		intro: 'The small number beside each node is its balance factor: height of the left side minus height of the right. Insert 25, then 28, to follow the example in this lesson.',
		groups: [
			{
				fields: [{ id: 'k', label: 'Key', type: 'int', value: '25' }],
				ops: [
					{
						id: 'insert', label: 'Insert', code,
						run(f) {
							const k = key(f);
							if (has(k)) throw new SimError(`${k} is already in the tree.`);
							if (inorder(root).length >= MAX) throw new SimError(`${MAX} nodes is as many as fit in this picture. Delete one first.`);
							const { frames, snap } = recorder(view);
							const r = insert(k, snap);
							snap(r ? 'Balanced again. One fix is always enough after an insertion.' : 'Every balance factor is −1, 0 or +1, so no rotation is needed.', undefined, {}, { tone: 'ok' });
							return frames;
						},
					},
				],
			},
			{
				fields: [{ id: 'q', label: 'Key', type: 'int', value: '10' }],
				ops: [
					{
						id: 'delete', label: 'Delete', code,
						run(f) {
							const k = key(f, 'q');
							if (!has(k)) throw new SimError(`${k} is not in the tree.`);
							const { frames, snap } = recorder(view);
							const path: T[] = [];
							let t = root!;
							while (t.k !== k) { path.push(t); t = (k < t.k ? t.l : t.r)!; }
							snap(`Find ${k}${t.l && t.r ? '. It has two children' : ''}.`, 0, { tone: { [t.id]: 'bad' }, path: [...path, t].map((p) => p.id) });
							if (t.l && t.r) {
								const home = t;
								path.push(t);
								let s = t.r;
								while (s.l) { path.push(s); s = s.l; }
								home.k = s.k;
								snap(`Copy in the next larger key, ${s.k}, then delete the old ${s.k} below.`, 0, { tone: { [home.id]: 'c', [s.id]: 'bad' } });
								t = s;
							}
							set(path[path.length - 1] ?? null, t, t.l ?? t.r);
							snap('Removed. Now walk back up and check each balance factor.', [0, 1], {});
							const r = rebalance(path, false, snap);
							snap(r ? `Balanced again after fixing ${plural(r, 'node')}. A deletion may need a fix at every level.` : 'Still balanced, so no rotation is needed.', undefined, {}, { tone: 'ok' });
							return frames;
						},
					},
				],
			},
			{
				label: 'Load',
				fields: [],
				ops: [{ id: 'seven', label: '1 to 7 in order', run() { load([1, 2, 3, 4, 5, 6, 7]); const { frames, snap } = recorder(view); snap('Inserting 1 to 7 in order would make a plain BST a chain of height 6. The AVL tree has height 2.', undefined, {}); return frames; } }],
			},
		],
		reset: () => load([10, 20, 30]),
		clear: () => load([]),
		view: () => view(),
		suggest: (id) => (id === 'insert' ? { k: String(QUEUE.find((k) => !has(k)) ?? '') } : {}),
		legend: [['b', 'looking at'], ['a', 'checked'], ['c', 'just changed']],
	};
}

// ---------- red–black ----------
export function redblack(): Sim {
	let uid = 0;
	let root: T | null = null;
	const QUEUE = [5, 25, 40, 35, 50, 60, 15];
	const view = (h: TreeHints = {}) => drawTree(root, { colours: true, ...h });
	type Snap = ReturnType<typeof recorder<TreeHints>>['snap'];
	const pathTo = (n: T) => { const p: T[] = []; let t = root; while (t && t !== n) { p.push(t); t = n.k < t.k ? t.l : t.r; } return p; };
	const rotate = (z: T, right: boolean) => {
		const p = pathTo(z).pop() ?? null;
		const y = (right ? z.l : z.r)!;
		if (right) { z.l = y.r; y.r = z; } else { z.r = y.l; y.l = z; }
		if (!p) root = y; else if (p.l === z) p.l = y; else p.r = y;
	};
	function insert(k: number, snap: Snap | null) {
		const n: T = { id: uid++, k, l: null, r: null, red: true };
		let t = root;
		const path: T[] = [];
		while (t) {
			path.push(t);
			const left = k < t.k;
			snap?.(`${k} is ${left ? 'smaller' : 'larger'} than ${t.k}: go ${left ? 'left' : 'right'}.`, 0, { ring: [t.id], path: path.map((p) => p.id), float: n, floatAt: t.id });
			t = left ? t.l : t.r;
		}
		const par = path[path.length - 1];
		if (!par) root = n; else if (k < par.k) par.l = n; else par.r = n;
		snap?.(`Attach ${k} as a red leaf. Red keeps every black count the same, so only “no two reds in a row” can break.`, 0, { ring: [n.id] });
		let x = n;
		for (;;) {
			const up = pathTo(x);
			let p = up.pop();
			const g = up.pop();
			if (!p || !p.red || !g) break;
			const left = g.l === p;
			const u = left ? g.r : g.l;
			if (u?.red) {
				snap?.(`${x.k} and its parent ${p.k} are both red. The uncle ${u.k} is red too, so recolouring is enough here.`, 1, { ring: [x.id, p.id, u.id] });
				p.red = u.red = false;
				g.red = true;
				snap?.(`${p.k} and ${u.k} turn black and ${g.k} turns red. Now check ${g.k} against its own parent.`, 1, { ring: [p.id, u.id, g.id] });
				x = g;
				continue;
			}
			const inner = left ? p.r === x : p.l === x;
			snap?.(`${x.k} and its parent ${p.k} are both red, and the uncle is ${u ? `${u.k}, which is black` : 'missing, which counts as black'}. Recolouring alone will not do: rotate.`, inner ? 2 : 3, { ring: [x.id, p.id, g.id] });
			if (inner) {
				rotate(p, !left);
				snap?.(`${g.k}, ${p.k}, ${x.k} bend, so first rotate ${left ? 'left' : 'right'} at ${p.k} to straighten them.`, 2, { ring: [x.id, p.id, g.id] });
				[x, p] = [p, x];
			}
			p.red = false;
			g.red = true;
			rotate(g, left);
			snap?.(`Rotate ${left ? 'right' : 'left'} at ${g.k} and swap colours: ${p.k} is black on top, with ${x.k} and ${g.k} red below it.`, 3, { ring: [x.id, p.id, g.id] });
			break;
		}
		if (root!.red) { root!.red = false; snap?.(`The root must be black, so ${root!.k} turns black.`, 4, { ring: [root!.id] }); }
	}
	const load = (ks: number[]) => { root = null; ks.forEach((k) => insert(k, null)); };
	load([20, 10, 30]);
	const has = (k: number) => inorder(root).some((n) => n.k === k);
	const blacks = () => { let c = 0; for (let t = root; t; t = t.l) if (!t.red) c++; return c; };
	return {
		name: 'Red–black tree',
		intro: 'New keys go in red. If that puts two reds in a row, recolour or rotate. (Insertion only: deletion has many more cases.)',
		groups: [{
			fields: [{ id: 'k', label: 'Key', type: 'int', value: '5' }],
			ops: [{
				id: 'insert', label: 'Insert', code: ['insert as in a BST, coloured red;', 'two reds, uncle red:   recolour, move up two levels', 'uncle black, bent:     rotate the parent first', 'uncle black, straight: rotate the grandparent, swap colours', 'make the root black;'],
				run(f) {
					const k = key(f);
					if (has(k)) throw new SimError(`${k} is already in the tree.`);
					if (inorder(root).length >= MAX) throw new SimError(`${MAX} nodes is as many as fit in this picture. Press Reset to start again.`);
					const { frames, snap } = recorder(view);
					insert(k, snap);
					snap(`All the rules hold: no two reds in a row, and every path down passes ${plural(blacks(), 'black node')}.`, undefined, {}, { tone: 'ok' });
					return frames;
				},
			}],
		}],
		reset: () => load([20, 10, 30]),
		clear: () => load([]),
		view: () => view(),
		suggest: () => ({ k: String(QUEUE.find((k) => !has(k)) ?? '') }),
	};
}

// ---------- B-tree ----------
interface B { id: number; keys: number[]; kids: B[] }
export function btree(): Sim {
	let uid = 0;
	let m = 3;
	let root: B | null = null;
	const KW = 38, GAP = 22;
	interface H { hot?: number; tone?: Tone; keys?: Record<number, Tone>; float?: number; floatAt?: number }
	const all = (b: B | null): number[] => (b ? [...b.keys, ...b.kids.flatMap(all)] : []);
	const view = (h: H = {}) => {
		const nodes: Shape[] = [];
		const edges: Edge[] = [];
		const at = new Map<number, { x: number; y: number }>();
		let cx = 0;
		// centre each parent key over the gap between the two children it separates
		const place = (b: B, d: number): [number, number] => {
			const w = b.keys.length * KW;
			if (!b.kids.length) { const from = cx; cx += w + GAP; at.set(b.id, { x: from + w / 2, y: d * 78 }); return [from, from + w]; }
			const spans = b.kids.map((c) => place(c, d + 1));
			const gaps = b.keys.map((_, i) => (spans[i][1] + spans[i + 1][0]) / 2 - KW * (i - (b.keys.length - 1) / 2));
			at.set(b.id, { x: gaps.reduce((p, g) => p + g, 0) / gaps.length, y: d * 78 });
			return [spans[0][0], spans[spans.length - 1][1]];
		};
		if (root) place(root, 0);
		const draw = (b: B) => {
			const p = at.get(b.id)!;
			const x0 = p.x - (b.keys.length * KW) / 2;
			b.keys.forEach((k, i) => nodes.push({ id: `k${k}`, k: 'box', x: x0 + KW * (i + 0.5), y: p.y, w: KW, h: 34, t: String(k), tone: h.keys?.[k] ?? (b.id === h.hot ? h.tone ?? 'b' : '') }));
			b.kids.forEach((c, i) => { const q = at.get(c.id)!; edges.push({ id: `e${c.id}`, x1: x0 + KW * i, y1: p.y + 17, x2: q.x, y2: q.y - 17 }); draw(c); });
		};
		if (root) draw(root);
		if (h.float !== undefined) { const p = h.floatAt !== undefined ? at.get(h.floatAt) : undefined; nodes.push({ id: `k${h.float}`, k: 'box', x: p?.x ?? 0, y: (p?.y ?? 0) - 44, w: KW, h: 34, t: String(h.float), tone: 'b', z: 2 }); }
		if (!root && h.float === undefined) nodes.push({ id: 'empty', k: 'text', x: 0, y: 0, t: 'The tree is empty', small: true });
		return { nodes, edges };
	};
	type Snap = ReturnType<typeof recorder<H>>['snap'];
	function insert(k: number, snap: Snap | null) {
		if (!root) { root = { id: uid++, keys: [k], kids: [] }; snap?.(`The tree was empty, so ${k} starts the first node.`, 0, { keys: { [k]: 'c' } }); return; }
		const path: B[] = [];
		let b = root;
		while (b.kids.length) {
			path.push(b);
			const i = b.keys.filter((x) => x < k).length;
			snap?.(`In [${b.keys.join(', ')}], ${k} belongs ${i === 0 ? `before ${b.keys[0]}` : i === b.keys.length ? `after ${b.keys[i - 1]}` : `between ${b.keys[i - 1]} and ${b.keys[i]}`}. Go down there.`, 0, { hot: b.id, float: k, floatAt: b.id });
			b = b.kids[i];
		}
		b.keys.push(k);
		b.keys.sort((p, q) => p - q);
		const fits = b.keys.length < m;
		snap?.(`Add ${k} to the leaf, in order.${fits ? ` It has ${plural(b.keys.length, 'key')}, within the limit of ${m - 1}.` : ''}`, 1, { keys: { [k]: 'c' } });
		while (b.keys.length >= m) {
			const mid = Math.floor((m - 1) / 2);
			const up = b.keys[mid];
			snap?.(`Overflow: [${b.keys.join(', ')}] has ${m} keys, but only ${m - 1} are allowed. Its middle key is ${up}.`, 2, { hot: b.id, tone: 'bad', keys: { [up]: 'b' } });
			const right: B = { id: uid++, keys: b.keys.slice(mid + 1), kids: b.kids.slice(mid + 1) };
			b.keys = b.keys.slice(0, mid);
			b.kids = b.kids.slice(0, mid + 1);
			const p = path.pop();
			if (!p) {
				root = { id: uid++, keys: [up], kids: [b, right] };
				snap?.(`Split it. ${up} becomes a new root, so the tree grows one level taller, from the top. All leaves stay at the same depth.`, [3, 4], { keys: { [up]: 'c' } });
				break;
			}
			const i = p.kids.indexOf(b);
			p.keys.splice(i, 0, up);
			p.kids.splice(i + 1, 0, right);
			snap?.(`Split it in two and move ${up} up into the parent.`, 3, { keys: { [up]: 'c' } });
			b = p;
		}
	}
	const load = (ks: number[], order = m) => { m = order; root = null; ks.forEach((k) => insert(k, null)); };
	load([10, 20], 3);
	const fresh = (order: number) => () => { load([10, 20], order); const { frames, snap } = recorder(view); snap(`Order ${order}: each node holds at most ${plural(order - 1, 'key')} and has at most ${order} children. Keep inserting until a node overflows.`, undefined, {}); return frames; };
	const next = () => { const ks = all(root); let k = 30; while (ks.includes(k)) k += 10; return k; };
	return {
		name: 'B-tree',
		intro: 'Nodes hold several keys. When one gets too full it splits, and its middle key moves up. Starts as order 3: at most 2 keys in a node.',
		groups: [
			{
				fields: [{ id: 'k', label: 'Key', type: 'int', value: '30' }],
				ops: [
					{
						id: 'insert', label: 'Insert', code: ['go down to the correct leaf;', 'add the key to that leaf, in order;', 'while a node has too many keys:', '    split it, and move the middle key up;', '    if it was the root, make a new root;'],
						run(f) {
							const k = key(f);
							if (all(root).includes(k)) throw new SimError(`${k} is already in the tree.`);
							if (all(root).length >= 16) throw new SimError('16 keys is as many as fit in this picture. Press Reset to start again.');
							const { frames, snap } = recorder(view);
							insert(k, snap);
							snap('Every node is within its limit and all leaves are at the same depth.', undefined, {}, { tone: 'ok' });
							return frames;
						},
					},
				],
			},
			{
				fields: [{ id: 'q', label: 'Key', type: 'int', value: '20' }],
				ops: [
					{
						id: 'search', label: 'Search', code: ['b = root;', 'look for the key inside b;', 'not there: follow the child between its neighbours;', 'no child: not found;'],
						run(f) {
							const k = key(f, 'q');
							if (!root) throw new SimError('The tree is empty.');
							const { frames, snap } = recorder(view);
							let b: B | undefined = root;
							let reads = 0;
							while (b) {
								reads++;
								if (b.keys.includes(k)) { snap(`Found ${k} after reading ${plural(reads, 'node')}. On a disk, that is ${plural(reads, 'block read')}.`, 1, { hot: b.id, keys: { [k]: 'c' } }, { tone: 'ok' }); return frames; }
								const i: number = b.keys.filter((x) => x < k).length;
								const c: B | undefined = b.kids[i];
								snap(c ? `${k} is not in [${b.keys.join(', ')}]. Follow child ${i + 1}.` : `${k} is not in the leaf [${b.keys.join(', ')}], so it is not in the tree.`, c ? 2 : 3, { hot: b.id, tone: c ? 'b' : 'bad' }, { tone: c ? undefined : 'bad' });
								b = c;
							}
							return frames;
						},
					},
				],
			},
			{
				label: 'Start again with',
				fields: [],
				ops: [3, 4, 5].map((o) => ({ id: `o${o}`, label: `Order ${o}`, run: fresh(o) })),
			},
		],
		reset: () => load([10, 20], 3),
		view: () => view(),
		suggest: (id) => (id === 'search' ? {} : { k: String(next()) }),
		legend: [['b', 'looking at'], ['c', 'just changed']],
	};
}
