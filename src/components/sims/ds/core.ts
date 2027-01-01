// Shared types and helpers for the data structure simulations.
// A simulation turns each operation into a list of frames (plain data), and
// player.ts draws them. Nothing here touches the page, so the logic can be
// tested on its own.

/** '' plain, a = blue, b = amber (look here), c = teal (done), dim = empty, bad = problem. */
export type Tone = '' | 'a' | 'b' | 'c' | 'dim' | 'bad' | 'rbred' | 'rbblack' | 'none';

export interface Shape {
	id: string;
	k: 'box' | 'circle' | 'text';
	x: number; // centre
	y: number;
	w?: number;
	h?: number;
	r?: number;
	t?: string;
	tone?: Tone;
	top?: string; // small label above
	bot?: string; // small label below
	ring?: boolean; // amber outline, for nodes whose fill already means something
	small?: boolean;
	anchor?: 'start' | 'middle' | 'end';
	z?: number; // drawn later = on top
}

export interface Edge {
	id: string;
	x1: number;
	y1: number;
	x2: number;
	y2: number;
	tone?: Tone;
	arrow?: boolean;
	dash?: boolean;
	bend?: number; // curve sideways by this much
	t?: string; // label at the middle
}

export interface Scene {
	nodes: Shape[];
	edges: Edge[];
}

export interface Frame extends Scene {
	say: string;
	line?: number | number[]; // highlighted line(s) of the operation's code
	tone?: 'ok' | 'bad';
	vars?: [string, string][];
}

export interface Field {
	id: string;
	label: string;
	type: 'int' | 'text' | 'select';
	value: string;
	min?: number;
	max?: number;
	options?: [string, string][];
	wide?: boolean;
	maxlength?: number;
}

export interface Op {
	id: string;
	label: string;
	primary?: boolean;
	code?: string[];
	/** Changes the structure and returns the steps to show. Throw SimError for bad input. */
	run(a: Record<string, string>): Frame[];
}

export interface Group {
	label?: string;
	fields: Field[];
	ops: Op[];
}

export interface Sim {
	name: string;
	intro: string;
	groups: Group[];
	/** Back to the starting example. */
	reset(): void;
	/** Empty structure, when building from scratch makes sense. */
	clear?(): void;
	/** The structure at rest. */
	view(): Scene;
	/** New values to put in the input boxes after an operation. */
	suggest?(opId: string): Record<string, string>;
	legend?: [Tone, string][];
}

export class SimError extends Error {}

export function int(a: Record<string, string>, key: string, name = 'value'): number {
	const s = (a[key] ?? '').trim();
	if (!/^-?\d+$/.test(s)) throw new SimError(`Type a whole number for the ${name}.`);
	return Number(s);
}

export function intIn(a: Record<string, string>, key: string, lo: number, hi: number, name = 'value'): number {
	const n = int(a, key, name);
	if (n < lo || n > hi) throw new SimError(`The ${name} must be from ${lo} to ${hi}.`);
	return n;
}

/** Line between two circles (or boxes treated as circles), trimmed to their borders. */
export function link(
	id: string,
	A: { x: number; y: number },
	B: { x: number; y: number },
	r = 20,
	extra: Partial<Edge> = {},
): Edge {
	const dx = B.x - A.x;
	const dy = B.y - A.y;
	const L = Math.hypot(dx, dy) || 1;
	const end = extra.arrow ? r + 3 : r;
	return {
		id,
		x1: A.x + (dx / L) * r,
		y1: A.y + (dy / L) * r,
		x2: B.x - (dx / L) * end,
		y2: B.y - (dy / L) * end,
		...extra,
	};
}

/** Collects frames: `snap(say, line, drawing options, frame extras)`. */
export function recorder<H>(view: (h: H) => Scene) {
	const frames: Frame[] = [];
	const snap = (say: string, line: number | number[] | undefined, h: H, extra: Partial<Frame> = {}) => {
		const scene = view(h);
		frames.push({ ...scene, ...extra, nodes: [...scene.nodes, ...(extra.nodes ?? [])], edges: [...scene.edges, ...(extra.edges ?? [])], say, line });
	};
	return { frames, snap };
}

/** A row of small labelled boxes, e.g. an output list, a queue or a stack. */
export function strip(id: string, label: string, items: string[], x: number, y: number, tones: (i: number) => Tone = () => ''): Shape[] {
	const out: Shape[] = [{ id: `${id}-label`, k: 'text', x, y, t: label, small: true, anchor: 'start' }];
	let cx = x + label.length * 7 + 14;
	items.forEach((t, i) => {
		const w = Math.max(28, t.length * 9 + 12);
		out.push({ id: `${id}-${i}`, k: 'box', x: cx + w / 2, y, w, h: 28, t, tone: tones(i) });
		cx += w + 4;
	});
	if (!items.length) out.push({ id: `${id}-empty`, k: 'text', x: cx, y, t: '(empty)', small: true, anchor: 'start' });
	return out;
}

export const plural = (n: number, one: string, many = `${one}s`) => `${n} ${n === 1 ? one : many}`;
