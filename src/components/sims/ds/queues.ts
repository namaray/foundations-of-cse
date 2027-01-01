import { intIn, link, recorder, plural, type Edge, type Shape, type Sim, type Tone } from './core.ts';

interface Item { id: number; v: number }
const N = 5;

export function linear(): Sim {
	let uid = 0;
	let slots: (Item | null)[] = [];
	let front = 0, rear = -1;
	const reset = () => { slots = Array(N).fill(null); front = 0; rear = -1; };
	const start = () => { reset(); for (const v of [10, 20, 30]) slots[++rear] = { id: uid++, v }; };
	start();
	const X = 70;
	const view = (h: { hot?: number; tone?: Tone; float?: Item } = {}) => {
		const nodes: Shape[] = [];
		const edges: Edge[] = [];
		for (let i = 0; i < N; i++) {
			nodes.push({ id: `s${i}`, k: 'box', x: i * X, y: 0, w: X, h: 48, tone: 'dim', bot: String(i) });
			const it = slots[i];
			if (it) nodes.push({ id: `v${it.id}`, k: 'box', x: i * X, y: 0, w: X - 10, h: 40, t: String(it.v), tone: it.id === h.hot ? h.tone ?? 'b' : 'a', z: 1 });
		}
		if (h.float) nodes.push({ id: `v${h.float.id}`, k: 'box', x: h.tone === 'c' ? -X * 1.3 : N * X + 20, y: 0, w: X - 10, h: 40, t: String(h.float.v), tone: h.tone ?? 'b', z: 2 });
		const mark = (name: string, i: number, dy: number) => {
			nodes.push({ id: name, k: 'text', x: i * X, y: -62 - dy, t: `${name} = ${i}`, tone: 'b' });
			edges.push({ id: name, x1: i * X, y1: -52 - dy, x2: i * X, y2: -27, tone: 'b', arrow: true });
		};
		mark('front', front, 0);
		mark('rear', rear, front === rear || Math.abs(front - rear) === 1 ? 24 : 0);
		return { nodes, edges };
	};
	return {
		name: 'Simple array queue',
		intro: 'The obvious way to build a queue, and its flaw. Dequeue twice, then keep enqueuing until it says full.',
		groups: [{
			fields: [{ id: 'v', label: 'Value', type: 'int', value: '40' }],
			ops: [
				{
					id: 'enq', label: 'Enqueue', code: ['if (rear == MAX - 1) full;', 'q[++rear] = x;'],
					run(f) {
						const it = { id: uid++, v: intIn(f, 'v', -999, 999) };
						const { frames, snap } = recorder(view);
						if (rear === N - 1) {
							const free = slots.filter((s) => !s).length;
							snap(free ? `“Full”, yet ${plural(free, 'slot')} at the front ${free === 1 ? 'is' : 'are'} empty! rear can only move right, so that space is wasted. A circular queue fixes this.` : 'Full: every slot is used.', 0, { float: it, tone: 'bad' }, { tone: 'bad' });
							return frames;
						}
						snap(`Add ${it.v} at the rear. There is a slot after index ${rear}.`, 0, { float: it });
						slots[++rear] = it;
						snap(`Move rear to ${rear} and write ${it.v} there. O(1).`, 1, { hot: it.id }, { tone: 'ok' });
						return frames;
					},
				},
				{
					id: 'deq', label: 'Dequeue', code: ['if (front > rear) empty;', 'return q[front++];'],
					run() {
						const { frames, snap } = recorder(view);
						if (front > rear) { snap('Empty: front has passed rear.', 0, {}, { tone: 'bad' }); return frames; }
						const it = slots[front]!;
						snap(`The front item is ${it.v}. It arrived first, so it leaves first.`, 0, { hot: it.id });
						slots[front] = null;
						front++;
						snap(`Return ${it.v} and move front to ${front}. Slot ${front - 1} is now empty, but this queue will never use it again.`, 1, { float: it, tone: 'c' }, { tone: 'ok' });
						return frames;
					},
				},
			],
		}],
		reset: start,
		clear: reset,
		view: () => view(),
		suggest: (id) => (id === 'enq' ? { v: String(((uid * 10) % 90) + 10) } : {}),
		legend: [['a', 'in the queue'], ['dim', 'free slot']],
	};
}

export function circular(): Sim {
	let uid = 0;
	let slots: (Item | null)[] = [];
	let front = 0, rear = 0;
	const reset = () => { slots = Array(N).fill(null); front = rear = 0; };
	// the same state as the figure in the lesson: slots 3, 4, 0 in use
	const start = () => { reset(); front = rear = 3; for (const v of [10, 20, 30]) { slots[rear] = { id: uid++, v }; rear = (rear + 1) % N; } };
	start();
	const R = 88;
	const at = (i: number, r: number) => { const t = -Math.PI / 2 + (i * 2 * Math.PI) / N; return { x: r * Math.cos(t), y: r * Math.sin(t) }; };
	const view = (h: { hot?: number; tone?: Tone; float?: Item } = {}) => {
		const nodes: Shape[] = [];
		const edges: Edge[] = [];
		for (let i = 0; i < N; i++) {
			const p = at(i, R);
			nodes.push({ id: `s${i}`, k: 'circle', ...p, r: 31, tone: 'dim' });
			edges.push(link(`r${i}`, p, at((i + 1) % N, R), 31));
			const q = at(i, 42);
			nodes.push({ id: `i${i}`, k: 'text', ...q, t: String(i), small: true });
			const it = slots[i];
			if (it) nodes.push({ id: `v${it.id}`, k: 'circle', ...p, r: 26, t: String(it.v), tone: it.id === h.hot ? h.tone ?? 'b' : 'a', z: 1 });
		}
		if (h.float) nodes.push({ id: `v${h.float.id}`, k: 'circle', x: h.tone === 'c' ? -270 : 270, y: 0, r: 26, t: String(h.float.v), tone: h.tone ?? 'b', z: 2 });
		const mark = (names: string, id: string, i: number) => {
			const a = at(i, R + 34), b = at(i, R + 58), c = at(i, R + 70);
			const side = Math.abs(c.x) < 20 ? 'middle' : c.x > 0 ? 'start' : 'end';
			nodes.push({ id, k: 'text', x: c.x, y: c.y, t: names, tone: 'b', anchor: side });
			edges.push({ id, x1: b.x, y1: b.y, x2: a.x, y2: a.y, tone: 'b', arrow: true });
		};
		if (front === rear) mark(`front = rear = ${front}`, 'front', front);
		else { mark(`front = ${front}`, 'front', front); mark(`rear = ${rear}`, 'rear', rear); }
		return { nodes, edges };
	};
	return {
		name: 'Circular queue',
		intro: 'The same array bent into a ring, so slots freed at the front are used again. rear points at the next free slot.',
		groups: [{
			fields: [{ id: 'v', label: 'Value', type: 'int', value: '40' }],
			ops: [
				{
					id: 'enq', label: 'Enqueue', code: ['if ((rear + 1) % N == front) full;', 'q[rear] = x;', 'rear = (rear + 1) % N;'],
					run(f) {
						const it = { id: uid++, v: intIn(f, 'v', -999, 999) };
						const { frames, snap } = recorder(view);
						const nx = (rear + 1) % N;
						if (nx === front) { snap(`Full: (${rear} + 1) % ${N} = ${nx}, which is front. Slot ${rear} stays unused on purpose, so that “full” and “empty” look different.`, 0, { float: it, tone: 'bad' }, { tone: 'bad' }); return frames; }
						snap(`Is there room for ${it.v}? (${rear} + 1) % ${N} = ${nx}, and front is ${front}, so yes.`, 0, { float: it });
						slots[rear] = it;
						snap(`Write ${it.v} in slot ${rear}.`, 1, { hot: it.id });
						const old = rear;
						rear = nx;
						snap(`rear becomes (${old} + 1) % ${N} = ${rear}.${rear === 0 ? ' It wrapped round to the start.' : ''} O(1).`, 2, { hot: it.id }, { tone: 'ok' });
						return frames;
					},
				},
				{
					id: 'deq', label: 'Dequeue', code: ['if (front == rear) empty;', 'x = q[front];', 'front = (front + 1) % N;', 'return x;'],
					run() {
						const { frames, snap } = recorder(view);
						if (front === rear) { snap(`Empty: front and rear are both ${front}.`, 0, {}, { tone: 'bad' }); return frames; }
						const it = slots[front]!;
						snap(`The front item is ${it.v}. It arrived first, so it leaves first.`, [0, 1], { hot: it.id });
						slots[front] = null;
						const old = front;
						front = (front + 1) % N;
						snap(`front becomes (${old} + 1) % ${N} = ${front}.${front === 0 ? ' It wrapped round to the start.' : ''} Slot ${old} can be used again.`, [2, 3], { float: it, tone: 'c' }, { tone: 'ok' });
						return frames;
					},
				},
			],
		}],
		reset: start,
		clear: reset,
		view: () => view(),
		suggest: (id) => (id === 'enq' ? { v: String(((uid * 10) % 90) + 10) } : {}),
		legend: [['a', 'in the queue'], ['dim', 'free slot']],
	};
}
