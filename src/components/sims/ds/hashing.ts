import { intIn, recorder, strip, plural, SimError, type Edge, type Shape, type Sim, type Tone } from './core.ts';

const M = 7;
const KEYS = [50, 700, 76, 85, 92, 73, 101]; // the worked example in the lesson
const nextKey = (has: (k: number) => boolean) => KEYS.find((k) => !has(k));

export function chaining(): Sim {
	let uid = 0;
	let table: { id: number; k: number }[][] = [];
	const clear = () => { table = Array.from({ length: M }, () => []); };
	const reset = () => { clear(); for (const k of KEYS.slice(0, 3)) table[k % M].push({ id: uid++, k }); };
	reset();
	interface H { slot?: number; tone?: Record<number, Tone>; float?: { id: number; k: number } }
	const view = (h: H = {}) => {
		const nodes: Shape[] = [];
		const edges: Edge[] = [];
		table.forEach((chain, s) => {
			const y = s * 40;
			nodes.push({ id: `i${s}`, k: 'text', x: -38, y, t: String(s), small: true });
			nodes.push({ id: `s${s}`, k: 'box', x: 0, y, w: 46, h: 36, t: chain.length ? '•' : '', tone: s === h.slot ? 'b' : chain.length ? '' : 'dim' });
			chain.forEach((n, j) => {
				const x = 92 + j * 88;
				nodes.push({ id: `k${n.id}`, k: 'box', x, y, w: 54, h: 32, t: String(n.k), tone: h.tone?.[n.id] ?? '' });
				edges.push({ id: `e${n.id}`, x1: j ? x - 61 : 4, y1: y, x2: x - 29, y2: y, arrow: true });
			});
		});
		if (h.float) nodes.push({ id: `k${h.float.id}`, k: 'box', x: 92, y: -56, w: 54, h: 32, t: String(h.float.k), tone: 'b', z: 2 });
		const n = table.reduce((c, t) => c + t.length, 0);
		nodes.push({ id: 'load', k: 'text', x: 330, y: -56, t: `load factor = ${n}/${M} = ${(n / M).toFixed(2)}`, small: true });
		return { nodes, edges };
	};
	const key = (f: Record<string, string>, id = 'k') => intIn(f, id, 0, 9999, 'key');
	const has = (k: number) => table[k % M].some((n) => n.k === k);
	/** Walks the chain for k; returns its position or -1. */
	const scan = (k: number, snap: ReturnType<typeof recorder<H>>['snap'], line: number, float?: H['float']) => {
		const s = k % M;
		const tone: Record<number, Tone> = {};
		for (let j = 0; j < table[s].length; j++) {
			const n = table[s][j];
			if (n.k === k) return j;
			snap(`${n.k} is not ${k}. Follow the chain.`, line, { slot: s, tone: { ...tone, [n.id]: 'b' }, float });
			tone[n.id] = 'dim';
		}
		return -1;
	};
	return {
		name: 'Chaining',
		intro: `A table of ${M} slots with h(k) = k mod ${M}. Keys that collide share a list. The example keys 85, 92, 73 and 101 come next.`,
		groups: [{
			fields: [{ id: 'k', label: 'Key', type: 'int', value: '85' }],
			ops: [
				{
					id: 'insert', label: 'Insert', code: [`s = k % ${M};`, 'walk the list at table[s];', 'if k is there: stop, no duplicates;', 'otherwise add k at the end;'],
					run(f) {
						const k = key(f);
						const s = k % M;
						if (!has(k) && table[s].length >= 5) throw new SimError(`The chain at slot ${s} is as long as this picture can show. Delete a key first.`);
						const { frames, snap } = recorder(view);
						const it = { id: uid++, k };
						snap(`h(${k}) = ${k} mod ${M} = ${s}. Go straight to slot ${s}.`, 0, { slot: s, float: it });
						const j = scan(k, snap, 1, it);
						if (j >= 0) { snap(`${k} is already here, so nothing is added.`, 2, { slot: s, tone: { [table[s][j].id]: 'b' } }, { tone: 'bad' }); return frames; }
						const c = table[s].length;
						table[s].push(it);
						snap(c ? `A collision: slot ${s} already had ${plural(c, 'key')}. ${k} simply joins the list.` : `Slot ${s} was empty, so ${k} starts its list.`, 3, { slot: s, tone: { [it.id]: 'c' } }, { tone: 'ok' });
						return frames;
					},
				},
			],
		}, {
			fields: [{ id: 'q', label: 'Key', type: 'int', value: '50' }],
			ops: [
				{
					id: 'search', label: 'Search', code: [`s = k % ${M};`, 'for each node in table[s]:', '    if (node.key == k) found;', 'not found;'],
					run(f) {
						const k = key(f, 'q'), s = k % M;
						const { frames, snap } = recorder(view);
						snap(`h(${k}) = ${k} mod ${M} = ${s}. Only slot ${s} can hold it.`, 0, { slot: s });
						const j = scan(k, snap, 1);
						if (j >= 0) snap(`Found ${k} after looking at ${plural(j + 1, 'key')}, not the whole table.`, 2, { slot: s, tone: { [table[s][j].id]: 'c' } }, { tone: 'ok' });
						else snap(`The chain at slot ${s} ${table[s].length ? 'ends' : 'is empty'}, so ${k} is not in the table.`, 3, { slot: s }, { tone: 'bad' });
						return frames;
					},
				},
				{
					id: 'delete', label: 'Delete', code: [`s = k % ${M};`, 'find k in the list at table[s];', 'unlink its node;'],
					run(f) {
						const k = key(f, 'q'), s = k % M;
						const { frames, snap } = recorder(view);
						snap(`h(${k}) = ${k} mod ${M} = ${s}.`, 0, { slot: s });
						const j = scan(k, snap, 1);
						if (j < 0) { snap(`${k} is not in the table.`, 1, { slot: s }, { tone: 'bad' }); return frames; }
						snap(`Found ${k}.`, 1, { slot: s, tone: { [table[s][j].id]: 'bad' } });
						table[s].splice(j, 1);
						snap('Unlink it, as in any linked list. No other key is affected.', 2, { slot: s }, { tone: 'ok' });
						return frames;
					},
				},
			],
		}],
		reset,
		clear,
		view: () => view(),
		suggest: (id) => { const k = id === 'insert' ? nextKey(has) : undefined; return k === undefined ? {} : { k: String(k) }; },
		legend: [['b', 'looking at'], ['c', 'result'], ['dim', 'empty slot']],
	};
}

type Kind = 'linear' | 'quadratic' | 'double';
type Cell = { id: number; k: number } | 'gone' | null;

function open(kind: Kind): Sim {
	let uid = 0;
	let t: Cell[] = [];
	const h2 = (k: number) => 5 - (k % 5);
	const slot = (k: number, i: number) => (k + (kind === 'linear' ? i : kind === 'quadratic' ? i * i : i * h2(k))) % M;
	const sum = (k: number, i: number) => {
		const h = k % M;
		if (i === 0) return `h(${k}) = ${k} mod ${M} = ${h}`;
		const add = kind === 'linear' ? `${i}` : kind === 'quadratic' ? `${i}²` : `${i} × ${h2(k)}`;
		return `(${h} + ${add}) mod ${M} = ${slot(k, i)}`;
	};
	const clear = () => { t = Array(M).fill(null); };
	const reset = () => { clear(); for (const k of KEYS.slice(0, 3)) for (let i = 0; i < M; i++) if (!t[slot(k, i)]) { t[slot(k, i)] = { id: uid++, k }; break; } };
	reset();
	const W = 74;
	interface H { at?: number; tried?: number[]; tone?: Tone; float?: { id: number; k: number }; probes?: string[] }
	const view = (h: H = {}) => {
		const nodes: Shape[] = [];
		const edges: Edge[] = [];
		t.forEach((c, i) => {
			const tone: Tone = i === h.at ? h.tone ?? 'b' : h.tried?.includes(i) ? 'a' : !c || c === 'gone' ? 'dim' : '';
			nodes.push({ id: `s${i}`, k: 'box', x: i * W, y: 0, w: W, h: 50, tone, bot: String(i) });
			if (c === 'gone') nodes.push({ id: `g${i}`, k: 'text', x: i * W, y: 0, t: 'deleted', small: true, z: 1 });
			else if (c) nodes.push({ id: `k${c.id}`, k: 'text', x: i * W, y: 0, t: String(c.k), z: 1, tone: i === h.at ? h.tone ?? 'b' : h.tried?.includes(i) ? 'a' : '' });
		});
		const path = [...(h.tried ?? []), ...(h.at !== undefined ? [h.at] : [])];
		for (let j = 1; j < path.length; j++) {
			const a = path[j - 1], b = path[j];
			if (a !== b) edges.push({ id: `j${j}`, x1: a * W, y1: -27, x2: b * W, y2: -29, bend: (b > a ? -1 : 1) * (14 + Math.abs(a - b) * 5), arrow: true, tone: j === path.length - 1 ? 'b' : 'a' });
		}
		if (h.float) nodes.push({ id: `k${h.float.id}`, k: 'text', x: 0, y: -84, t: String(h.float.k), tone: 'b', z: 2 });
		const n = t.filter((c) => c && c !== 'gone').length;
		nodes.push({ id: 'load', k: 'text', x: 6.4 * W, y: -84, t: `load factor = ${n}/${M} = ${(n / M).toFixed(2)}`, small: true, anchor: 'end' });
		if (h.probes?.length) nodes.push(...strip('pr', 'Slots probed', h.probes, -W / 2, 76, () => 'a'));
		return { nodes, edges };
	};
	const key = (f: Record<string, string>, id = 'k') => intIn(f, id, 0, 9999, 'key');
	const has = (k: number) => t.some((c) => c && c !== 'gone' && c.k === k);
	const formula = kind === 'linear' ? `s = (h + i) % ${M};` : kind === 'quadratic' ? `s = (h + i*i) % ${M};` : `s = (h + i * (5 - k % 5)) % ${M};`;
	/** Shared probe loop for search and delete. */
	const find = (k: number, snap: ReturnType<typeof recorder<H>>['snap']) => {
		const tried: number[] = [], probes: string[] = [];
		for (let i = 0; i < M; i++) {
			const s = slot(k, i), c = t[s];
			probes.push(String(s));
			if (!c) { snap(`${sum(k, i)}. Slot ${s} has never been used, so ${k} cannot be further along. Stop.`, 2, { at: s, tried: [...tried], probes: [...probes] }, { tone: 'bad' }); return -1; }
			if (c !== 'gone' && c.k === k) return s;
			snap(c === 'gone' ? `${sum(k, i)}. Slot ${s} is marked “deleted”: keep going, ${k} may be after it.` : `${sum(k, i)}. Slot ${s} holds ${c.k}, not ${k}. Try the next probe.`, [1, 4], { at: s, tried: [...tried], probes: [...probes] });
			tried.push(s);
		}
		snap(`${M} probes without finding ${k}, so it is not in the table.`, 5, { tried, probes }, { tone: 'bad' });
		return -1;
	};
	const findCode = [`for (i = 0; i < ${M}; i++) {`, `    ${formula}`, '    if (slot s was never used) return not found;', '    if (table[s] == k) return s;', '    // taken or “deleted”: try the next i', '}'];
	const names = { linear: 'Linear probing', quadratic: 'Quadratic probing', double: 'Double hashing' };
	const intros = {
		linear: 'If a slot is taken, try the next one along. Watch the filled slots clump together.',
		quadratic: 'Jump 1, 4, 9, … slots from home, so the filled slots clump less.',
		double: 'The jump size depends on the key: h₂(k) = 5 − (k mod 5). Keys with the same home take different paths.',
	};
	return {
		name: names[kind],
		intro: `${intros[kind]} The example keys 85, 92, 73 and 101 come next.`,
		groups: [{
			fields: [{ id: 'k', label: 'Key', type: 'int', value: '85' }],
			ops: [
				{
					id: 'insert', label: 'Insert', code: [`h = k % ${M};`, `for (i = 0; i < ${M}; i++) {`, `    ${formula}`, '    if (slot s is free) { table[s] = k; return; }', '    // taken: try the next i', '}'],
					run(f) {
						const k = key(f);
						if (has(k)) throw new SimError(`${k} is already in the table.`);
						const { frames, snap } = recorder(view);
						const it = { id: uid++, k };
						const tried: number[] = [], probes: string[] = [];
						snap(`Insert ${k}. Its home slot is ${k} mod ${M} = ${k % M}.${kind === 'double' ? ` Its jump is 5 − (${k} mod 5) = ${h2(k)}.` : ''}`, 0, { float: it });
						for (let i = 0; i < M; i++) {
							const s = slot(k, i), c = t[s];
							probes.push(String(s));
							if (!c || c === 'gone') {
								t[s] = it;
								snap(`${i ? `${sum(k, i)}. ` : ''}Slot ${s} is ${c === 'gone' ? 'marked “deleted”, so it can be reused' : 'free'}. Put ${k} there after ${plural(i + 1, 'probe')}.`, [2, 3], { at: s, tried: [...tried], tone: 'c', probes: [...probes] }, { tone: 'ok' });
								return frames;
							}
							snap(`${sum(k, i)}. Slot ${s} is taken by ${c.k}.`, [2, 4], { at: s, tried: [...tried], float: it, probes: [...probes] });
							tried.push(s);
						}
						const full = t.every((c) => c && c !== 'gone');
						snap(full ? 'Every slot is taken. Open addressing cannot hold more keys than slots, so the table must be rehashed into a bigger one.' : `No free slot on this path, though the table is not full. Quadratic probing only promises a slot while the table is less than half full.`, 5, { tried, probes, float: it }, { tone: 'bad' });
						return frames;
					},
				},
			],
		}, {
			fields: [{ id: 'q', label: 'Key', type: 'int', value: '50' }],
			ops: [
				{
					id: 'search', label: 'Search', code: findCode,
					run(f) {
						const k = key(f, 'q');
						const { frames, snap } = recorder(view);
						snap(`Search follows the same path that insert would take for ${k}.`, 0, {});
						const s = find(k, snap);
						if (s >= 0) { const p = frames.length; snap(`Slot ${s} holds ${k}. Found with ${plural(p, 'probe')}.`, 3, { at: s, tone: 'c' }, { tone: 'ok' }); }
						return frames;
					},
				},
				{
					id: 'delete', label: 'Delete', code: [...findCode.slice(0, 3), '    if (table[s] == k) { mark s “deleted”; return; }', ...findCode.slice(4)],
					run(f) {
						const k = key(f, 'q');
						const { frames, snap } = recorder(view);
						snap(`First find ${k} along its probe path.`, 0, {});
						const s = find(k, snap);
						if (s < 0) return frames;
						snap(`Found ${k} in slot ${s}.`, 3, { at: s, tone: 'bad' });
						t[s] = 'gone';
						snap('Mark the slot “deleted” instead of emptying it. An empty slot would stop later searches too early.', 3, { at: s }, { tone: 'ok' });
						return frames;
					},
				},
			],
		}],
		reset,
		clear,
		view: () => view(),
		suggest: (id) => { const k = id === 'insert' ? nextKey(has) : undefined; return k === undefined ? {} : { k: String(k) }; },
		legend: [['b', 'this probe'], ['a', 'already tried'], ['c', 'result'], ['dim', 'free slot']],
	};
}
export const linearProbing = () => open('linear');
export const quadraticProbing = () => open('quadratic');
export const doubleHashing = () => open('double');
