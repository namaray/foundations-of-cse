import { intIn, recorder, strip, plural, SimError, type Sim, type Tone } from './core.ts';
import { drawTree, height, inorder, type T, type TreeHints } from './binary.ts';

export function bst(): Sim {
	const MAX = 15, DEEP = 7;
	let uid = 0;
	let root: T | null = null;
	const add = (k: number) => {
		const n: T = { id: uid++, k, l: null, r: null };
		if (!root) { root = n; return; }
		let t = root;
		for (;;) { const side = k < t.k ? 'l' : 'r'; const c = t[side]; if (!c) { t[side] = n; return; } t = c; }
	};
	const load = (ks: number[]) => { root = null; ks.forEach(add); };
	const START = [50, 30, 70, 20, 40, 60, 80];
	load(START);
	interface H extends TreeHints { out?: string[]; outLabel?: string; queue?: string[] }
	const view = (h: H = {}) => {
		const s = drawTree(root, h);
		const base = Math.max(height(root), 0) * 64 + 62;
		if (h.out) s.nodes.push(...strip('out', h.outLabel ?? 'Output', h.out, -20, base, () => 'c'));
		if (h.queue) s.nodes.push(...strip('q', 'Queue', h.queue, -20, base + 42, () => 'a'));
		return s;
	};
	const key = (f: Record<string, string>, id = 'k') => intIn(f, id, -999, 999, 'key');

	const walk = (kind: 'pre' | 'in' | 'post') => () => {
		if (!root) throw new SimError('The tree is empty. Insert some keys first.');
		const { frames, snap } = recorder(view);
		const out: string[] = [];
		const tone: Record<number, Tone> = {};
		const say = { pre: 'Node first, then its left side, then its right side.', in: 'Left side first, then the node, then its right side.', post: 'Left side, then right side, and the node last.' }[kind];
		const line = { pre: 1, in: 2, post: 3 }[kind];
		snap(say, 0, { out: [] });
		const visit = (t: T, path: T[]) => {
			const on = Object.fromEntries([...path, t].filter((p) => tone[p.id] !== 'c').map((p) => [p.id, 'a' as Tone]));
			out.push(String(t.k));
			const why = kind === 'pre' ? `Arrive at ${t.k}: print it at once${t.l ? ', then go left' : t.r ? ', then go right' : ''}.`
				: kind === 'in' ? `${t.l ? `Everything left of ${t.k} is printed` : `${t.k} has no left child`}, so print ${t.k}${t.r ? ', then go right' : ''}.`
				: `${t.l || t.r ? `Everything below ${t.k} is printed` : `${t.k} is a leaf`}, so print ${t.k}.`;
			snap(why, line, { tone: { ...on, ...tone, [t.id]: 'b' }, path: [...path, t].map((p) => p.id), out: [...out] });
			tone[t.id] = 'c';
		};
		const go = (t: T | null, path: T[]) => {
			if (!t) return;
			if (kind === 'pre') visit(t, path);
			go(t.l, [...path, t]);
			if (kind === 'in') visit(t, path);
			go(t.r, [...path, t]);
			if (kind === 'post') visit(t, path);
		};
		go(root, []);
		const end = { pre: 'The root always comes out first.', in: 'In a binary search tree, inorder comes out sorted.', post: 'The root always comes out last.' }[kind];
		snap(`Every node is visited once: O(n). ${end}`, undefined, { tone, out }, { tone: 'ok' });
		return frames;
	};
	const walkCode = (kind: 'pre' | 'in' | 'post') => {
		const c = [`${kind}order(t):  if (!t) return;`, `    ${kind}order(t->left);`, `    ${kind}order(t->right);`];
		c.splice({ pre: 1, in: 2, post: 3 }[kind], 0, '    print(t->key);');
		return c;
	};

	return {
		name: 'Binary search tree',
		intro: 'Smaller keys go left, larger keys go right. The starting tree is the one built in this lesson.',
		groups: [
			{
				fields: [{ id: 'k', label: 'Key', type: 'int', value: '65' }],
				ops: [
					{
						id: 'insert', label: 'Insert', code: ['t = root;', 'while (t) {', '    if (key < t->key) go left;', '    else go right;', '}', 'attach a new leaf here;'],
						run(f) {
							const k = key(f);
							const ns = inorder(root);
							if (ns.some((n) => n.k === k)) throw new SimError(`${k} is already in the tree.`);
							if (ns.length >= MAX) throw new SimError(`${MAX} nodes is as many as fit in this picture. Delete one first.`);
							const { frames, snap } = recorder(view);
							const n: T = { id: uid++, k, l: null, r: null };
							if (!root) { root = n; snap(`The tree was empty, so ${k} becomes the root.`, 5, { tone: { [n.id]: 'c' } }, { tone: 'ok' }); return frames; }
							const path: T[] = [];
							let t: T = root;
							for (;;) {
								path.push(t);
								const left = k < t.k;
								const c = left ? t.l : t.r;
								if (path.length >= DEEP && !c) throw new SimError('That branch is already as deep as this picture can show.');
								snap(`${k} is ${left ? 'smaller' : 'larger'} than ${t.k}, so go ${left ? 'left' : 'right'}.${c ? '' : ' There is nothing there.'}`, left ? 2 : 3, { tone: { [t.id]: 'b' }, path: path.map((p) => p.id), float: n, floatAt: t.id });
								if (!c) { if (left) t.l = n; else t.r = n; break; }
								t = c;
							}
							snap(`Attach ${k} as a new leaf after ${plural(path.length, 'comparison')}. The cost is the height of the tree: O(h).`, 5, { tone: { [n.id]: 'c' }, path: [...path, n].map((p) => p.id) }, { tone: 'ok' });
							return frames;
						},
					},
				],
			},
			{
				fields: [{ id: 'q', label: 'Key', type: 'int', value: '50' }],
				ops: [
					{
						id: 'search', label: 'Search', code: ['t = root;', 'while (t && t->key != key)', '    t = (key < t->key) ? t->left : t->right;', 'return t;'],
						run(f) {
							const k = key(f, 'q');
							if (!root) throw new SimError('The tree is empty.');
							const { frames, snap } = recorder(view);
							const total = inorder(root).length;
							const path: T[] = [];
							let t: T | null = root;
							while (t) {
								path.push(t);
								const ids = path.map((p) => p.id);
								if (t.k === k) { snap(`Found ${k} after looking at ${plural(path.length, 'node')} out of ${total}.`, 3, { tone: { [t.id]: 'c' }, path: ids }, { tone: 'ok' }); return frames; }
								const left: boolean = k < t.k;
								const skip = inorder(left ? t.r : t.l).length;
								snap(`${k} is ${left ? 'smaller' : 'larger'} than ${t.k}: go ${left ? 'left' : 'right'}.${skip ? ` That rules out ${plural(skip, 'node')} on the other side.` : ''}`, [1, 2], { tone: { [t.id]: 'b' }, path: ids });
								t = left ? t.l : t.r;
							}
							snap(`Fell off the tree, so ${k} is not here. Only ${plural(path.length, 'node')} had to be checked.`, 3, { path: path.map((p) => p.id) }, { tone: 'bad' });
							return frames;
						},
					},
					{
						id: 'delete', label: 'Delete', code: ['find the node;', 'leaf:         remove it', 'one child:    put the child in its place', 'two children: copy in the smallest key on the right,', '              then delete that key from the right side'],
						run(f) {
							const k = key(f, 'q');
							if (!root) throw new SimError('The tree is empty.');
							const { frames, snap } = recorder(view);
							let parent: T | null = null, t: T | null = root;
							const path: T[] = [];
							while (t && t.k !== k) { path.push(t); snap(`Look for ${k}: it is ${k < t.k ? 'smaller' : 'larger'} than ${t.k}, go ${k < t.k ? 'left' : 'right'}.`, 0, { tone: { [t.id]: 'b' }, path: path.map((p) => p.id) }); parent = t; t = k < t.k ? t.l : t.r; }
							if (!t) { snap(`${k} is not in the tree, so nothing is deleted.`, 0, {}, { tone: 'bad' }); return frames; }
							const unlink = (p: T | null, n: T, c: T | null) => { if (!p) root = c; else if (p.l === n) p.l = c; else p.r = c; };
							if (t.l && t.r) {
								snap(`${k} has two children, so it cannot just be removed.`, 3, { tone: { [t.id]: 'bad' } });
								let p: T = t, s: T = t.r;
								snap(`Find the smallest key on its right side. Go right once, to ${s.k}${s.l ? ', then left as far as possible' : ', which has no left child'}.`, 3, { tone: { [t.id]: 'bad', [s.id]: 'b' }, path: [s.id] });
								while (s.l) { p = s; s = s.l; snap(s.l ? `Left to ${s.k}.` : `Left to ${s.k}, which has no left child. This is the next key after ${k} in sorted order.`, 3, { tone: { [t.id]: 'bad', [s.id]: 'b' } }); }
								t.k = s.k;
								snap(`Copy ${s.k} up. Everything on the left is still smaller and everything on the right is no smaller.`, 3, { tone: { [t.id]: 'c', [s.id]: 'bad' } });
								unlink(p, s, s.r);
								snap(`Delete the old ${s.k}, which has ${s.r ? 'only one child' : 'no children'}, so that part is easy. Done.`, 4, { tone: { [t.id]: 'c' } }, { tone: 'ok' });
								return frames;
							}
							const c = t.l ?? t.r;
							snap(c ? `${k} has one child, ${c.k}.` : `${k} is a leaf.`, c ? 2 : 1, { tone: { [t.id]: 'bad', ...(c ? { [c.id]: 'a' as Tone } : {}) } });
							unlink(parent, t, c);
							snap(c ? `Put ${c.k} in its place, with everything below it.` : 'Remove it. Nothing else changes.', c ? 2 : 1, { tone: c ? { [c.id]: 'c' } : {} }, { tone: 'ok' });
							return frames;
						},
					},
				],
			},
			{
				label: 'Visit every node',
				fields: [],
				ops: [
					{ id: 'pre', label: 'Preorder', code: walkCode('pre'), run: walk('pre') },
					{ id: 'in', label: 'Inorder', code: walkCode('in'), run: walk('in') },
					{ id: 'post', label: 'Postorder', code: walkCode('post'), run: walk('post') },
					{
						id: 'level', label: 'Level order', code: ['enqueue the root;', 'while the queue is not empty:', '    t = dequeue;  print(t->key);', '    enqueue its left and right children;'],
						run() {
							if (!root) throw new SimError('The tree is empty. Insert some keys first.');
							const { frames, snap } = recorder(view);
							const q: T[] = [root];
							const out: string[] = [];
							const tone: Record<number, Tone> = { [root.id]: 'a' };
							const ks = () => q.map((t) => String(t.k));
							snap(`Put the root, ${root.k}, in a queue.`, 0, { tone: { ...tone }, out: [], queue: ks() });
							while (q.length) {
								const t = q.shift()!;
								out.push(String(t.k));
								const cs = [t.l, t.r].filter((c): c is T => !!c);
								for (const c of cs) { q.push(c); tone[c.id] = 'a'; }
								snap(`Take ${t.k} from the front and print it. ${cs.length ? `Add ${cs.map((c) => c.k).join(' and ')} at the back.` : 'It has no children to add.'}`, [2, 3], { tone: { ...tone, [t.id]: 'b' }, out: [...out], queue: ks() });
								tone[t.id] = 'c';
							}
							snap('The queue is empty. The nodes came out level by level, left to right: O(n).', 1, { tone, out, queue: [] }, { tone: 'ok' });
							return frames;
						},
					},
				],
			},
			{
				label: 'Load',
				fields: [],
				ops: [{
					id: 'skew', label: 'Keys in sorted order',
					run() {
						load([10, 20, 30, 40, 50, 60]);
						const { frames, snap } = recorder(view);
						snap('Inserting 10, 20, 30, 40, 50, 60 in order gives a chain. Search for 60 and count the steps: the tree is no better than a linked list, O(n).', undefined, {});
						return frames;
					},
				}],
			},
		],
		reset: () => load(START),
		clear: () => load([]),
		view: () => view(),
		suggest: (id) => (id === 'insert' ? { k: String([35, 45, 75, 15, 55, 85, 25, 90].find((k) => !inorder(root).some((n) => n.k === k)) ?? '') } : {}),
		legend: [['b', 'looking at'], ['a', 'waiting'], ['c', 'done']],
	};
}
