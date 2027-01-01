// Shared by the binary search tree, AVL and red–black simulations.
import { link, type Edge, type Shape, type Tone } from './core.ts';

export interface T {
	id: number;
	k: number;
	l: T | null;
	r: T | null;
	red?: boolean;
}

export const inorder = (t: T | null): T[] => (t ? [...inorder(t.l), t, ...inorder(t.r)] : []);
export const height = (t: T | null): number => (t ? 1 + Math.max(height(t.l), height(t.r)) : -1);
export const balance = (t: T) => height(t.l) - height(t.r);

export interface TreeHints {
	tone?: Record<number, Tone>;
	path?: number[]; // edges leading into these nodes are highlighted
	ring?: number[];
	float?: { id: number; k: number; tone?: Tone; red?: boolean };
	floatAt?: number; // hover beside this node
	bf?: boolean;
	badBf?: number;
	colours?: boolean;
}

export const R = 20;
export function drawTree(root: T | null, h: TreeHints = {}): { nodes: Shape[]; edges: Edge[] } {
	const nodes: Shape[] = [];
	const edges: Edge[] = [];
	const at = new Map<number, { x: number; y: number }>();
	const order = inorder(root);
	const GX = order.length > 11 ? 46 : 54;
	const place = (t: T | null, d: number) => {
		if (!t) return;
		at.set(t.id, { x: order.indexOf(t) * GX, y: d * 64 });
		place(t.l, d + 1);
		place(t.r, d + 1);
	};
	place(root, 0);
	const draw = (t: T | null, side: number) => {
		if (!t) return;
		const p = at.get(t.id)!;
		for (const c of [t.l, t.r]) if (c) edges.push(link(`e${c.id}`, p, at.get(c.id)!, R, { tone: h.path?.includes(c.id) ? 'b' : '' }));
		const tone = h.tone?.[t.id] ?? (h.colours ? (t.red ? 'rbred' : 'rbblack') : '');
		nodes.push({ id: `t${t.id}`, k: 'circle', ...p, r: R, t: String(t.k), tone, ring: h.ring?.includes(t.id) });
		if (h.bf) {
			const b = balance(t);
			nodes.push({ id: `b${t.id}`, k: 'text', x: p.x + side * (R + 6), y: p.y - 14, t: b > 0 ? `+${b}` : b < 0 ? `−${-b}` : '0', anchor: side > 0 ? 'start' : 'end', small: true, tone: t.id === h.badBf ? 'bad' : '' });
		}
		draw(t.l, -1);
		draw(t.r, 1);
	};
	draw(root, 1);
	if (h.float) {
		const p = h.floatAt !== undefined ? at.get(h.floatAt) : undefined;
		const mid = order.length ? ((order.length - 1) * GX) / 2 : 0;
		const top = root ? at.get(root.id)!.x : mid;
		nodes.push({ id: `t${h.float.id}`, k: 'circle', x: p ? p.x + 46 : top + 46, y: p ? p.y - 34 : -50, r: R, t: String(h.float.k), tone: h.float.tone ?? (h.float.red ? 'rbred' : 'b'), z: 2, ring: h.float.red });
	}
	if (!root && !h.float) nodes.push({ id: 'empty', k: 'text', x: 0, y: 0, t: 'The tree is empty', small: true });
	return { nodes, edges };
}
