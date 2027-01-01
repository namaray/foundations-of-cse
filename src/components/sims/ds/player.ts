// Draws the frames of a simulation and runs its controls.
import type { Edge, Frame, Group, Op, Scene, Shape, Sim } from './core.ts';
import { SimError } from './core.ts';
import { registry } from './registry.ts';

const NS = 'http://www.w3.org/2000/svg';
const MOVE_MS = 380;
let uid = 0;

type Nums = Record<string, number>;
interface Live {
	g: SVGGElement;
	sig: string; // what it is, apart from its position
	cur: Nums;
	from: Nums;
	to: Nums;
	gone: boolean;
	apply: (n: Nums) => void;
}

function svgEl(tag: string, attrs: Record<string, string | number> = {}) {
	const e = document.createElementNS(NS, tag);
	for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, String(v));
	return e;
}

const textClass: Record<string, string> = { a: 'dg-t-a', b: 'dg-t-b', c: 'dg-t-c', dim: 'dg-t-muted', bad: 'ds-t-bad', rbred: 'ds-t-on', rbblack: 'ds-t-on' };
const cellClass: Record<string, string> = { '': 'dg-cell', a: 'dg-cell-a', b: 'dg-cell-b', c: 'dg-cell-c', dim: 'dg-cell-dim', bad: 'ds-bad', rbred: 'ds-rbred', rbblack: 'ds-rbblack', none: 'ds-none' };

function half(s: Shape): [number, number] {
	if (s.k === 'circle') return [s.r ?? 20, s.r ?? 20];
	if (s.k === 'box') return [(s.w ?? 40) / 2, (s.h ?? 40) / 2];
	return [((s.t ?? '').length * (s.small ? 7.2 : 8.6)) / 2, 10];
}

export function bounds(scenes: Scene[]) {
	let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
	const add = (x: number, y: number) => { x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); };
	for (const s of scenes) {
		for (const n of s.nodes) {
			const [hw, hh] = half(n);
			const shift = n.k === 'text' ? (n.anchor === 'start' ? hw : n.anchor === 'end' ? -hw : 0) : 0;
			const lab = Math.max((n.top ?? '').length, (n.bot ?? '').length) * 3.7;
			const w = Math.max(hw, lab);
			add(n.x + shift - w, n.y - hh - (n.top ? 20 : 0));
			add(n.x + shift + w, n.y + hh + (n.bot ? 20 : 0));
		}
		for (const e of s.edges) {
			add(e.x1, e.y1);
			add(e.x2, e.y2);
			if (e.bend) {
				const L = Math.hypot(e.x2 - e.x1, e.y2 - e.y1) || 1;
				add((e.x1 + e.x2) / 2 - ((e.y2 - e.y1) / L) * e.bend, (e.y1 + e.y2) / 2 + ((e.x2 - e.x1) / L) * e.bend);
			}
		}
	}
	if (x0 === Infinity) return { x: 0, y: 0, w: 200, h: 80 };
	return { x: x0 - 14, y: y0 - 12, w: x1 - x0 + 28, h: y1 - y0 + 24 };
}

class Stage {
	private live = new Map<string, Live>();
	private raf = 0;
	private safety = 0;
	private minH = 0;
	private id = `ds${uid++}`;
	private edgeLayer = svgEl('g');
	private nodeLayer = svgEl('g');
	private box = { x: 0, y: 0, w: 200, h: 80 };
	constructor(private svg: SVGSVGElement, private wrap: HTMLElement) {
		const defs = svgEl('defs');
		for (const k of ['', '-a', '-b', '-c', '-bad']) {
			const mk = svgEl('marker', { id: `${this.id}-h${k}`, viewBox: '0 0 10 10', refX: 9, refY: 5, markerWidth: 7, markerHeight: 7, orient: 'auto-start-reverse', markerUnits: 'userSpaceOnUse' });
			mk.setAttribute('markerWidth', '11');
			mk.setAttribute('markerHeight', '11');
			mk.append(svgEl('path', { class: k === '-c' ? 'ds-head-c' : k === '-bad' ? 'ds-head-bad' : `dg-head${k}`, d: 'M0,0 L10,5 L0,10 z' }));
			defs.append(mk);
		}
		svg.append(defs, this.edgeLayer, this.nodeLayer);
		new ResizeObserver(() => this.fit()).observe(wrap);
	}

	/** Make room for every frame of an operation, so the picture doesn't jump about. */
	frameAll(scenes: Scene[], reset = false) {
		const b = bounds(scenes);
		if (reset) this.minH = 0;
		this.minH = Math.max(this.minH, b.h);
		this.box = { ...b, h: this.minH };
		this.fit();
	}

	private fit() {
		const room = this.wrap.clientWidth;
		if (!room) return;
		// shrink a little to fit; beyond that keep the text readable and scroll sideways
		const fit = room / this.box.w;
		const s = fit >= 0.8 ? Math.min(1.12, fit) : 0.9;
		const w = Math.max(this.box.w * s, room);
		const vbW = w / s;
		const x = this.box.x - (vbW - this.box.w) / 2;
		this.svg.setAttribute('viewBox', `${x} ${this.box.y} ${vbW} ${this.box.h}`);
		this.svg.style.width = `${Math.floor(w)}px`;
		this.svg.style.height = `${this.box.h * s}px`;
	}

	show(scene: Scene, animate: boolean) {
		const seen = new Set<string>();
		for (const e of scene.edges) { seen.add(`e:${e.id}`); this.put(`e:${e.id}`, this.edgeSig(e), this.edgeNums(e), () => this.makeEdge(e)); }
		const nodes = [...scene.nodes].sort((p, q) => (p.z ?? 0) - (q.z ?? 0));
		for (const n of nodes) { seen.add(`n:${n.id}`); this.put(`n:${n.id}`, JSON.stringify({ ...n, x: 0, y: 0 }), { x: n.x, y: n.y }, () => this.makeNode(n)); }
		// keep the stacking order of this frame
		for (const n of nodes) this.nodeLayer.append(this.live.get(`n:${n.id}`)!.g);
		for (const [k, l] of this.live) if (!seen.has(k)) { l.gone = true; l.from = { ...l.cur }; l.to = { ...l.cur, o: 0 }; }

		cancelAnimationFrame(this.raf);
		clearTimeout(this.safety);
		if (!animate || document.hidden) { this.at(1); }
		else {
			const t0 = performance.now();
			const tick = (t: number) => {
				const u = Math.min(1, Math.max(0, (t - t0) / MOVE_MS));
				this.at(u < 0.5 ? 2 * u * u : 1 - (-2 * u + 2) ** 2 / 2);
				if (u < 1) this.raf = requestAnimationFrame(tick);
			};
			this.raf = requestAnimationFrame(tick);
			this.safety = window.setTimeout(() => { cancelAnimationFrame(this.raf); this.at(1); }, MOVE_MS + 250);
		}
		this.keepInView(scene, animate);
	}

	/** On narrow screens the picture scrolls sideways: follow the highlighted part. */
	private keepInView(scene: Scene, animate: boolean) {
		if (this.wrap.scrollWidth <= this.wrap.clientWidth + 2) return;
		const hot = scene.nodes.filter((n) => n.tone === 'b' || n.tone === 'bad' || n.ring);
		if (!hot.length) return;
		const vb = this.svg.viewBox.baseVal;
		const s = this.wrap.scrollWidth / vb.width;
		const mid = (hot.reduce((m, n) => m + n.x, 0) / hot.length - vb.x) * s;
		this.wrap.scrollTo({ left: mid - this.wrap.clientWidth / 2, behavior: animate ? 'smooth' : 'auto' });
	}

	private at(u: number) {
		for (const [k, l] of this.live) {
			const n: Nums = {};
			for (const key of Object.keys(l.to)) n[key] = l.from[key] + (l.to[key] - l.from[key]) * u;
			l.cur = n;
			if (u === 1 && l.gone) { l.g.remove(); this.live.delete(k); continue; }
			l.apply(n);
		}
	}

	private put(key: string, sig: string, nums: Nums, make: () => { g: SVGGElement; apply: (n: Nums) => void }) {
		const to = { ...nums, o: 1 };
		const old = this.live.get(key);
		if (old && old.sig === sig) {
			old.from = { ...old.cur };
			old.to = to;
			old.gone = false;
			return;
		}
		const made = make();
		const from = old ? { ...old.cur, o: 1 } : { ...to, o: 0 };
		if (old) old.g.replaceWith(made.g);
		else (key[0] === 'e' ? this.edgeLayer : this.nodeLayer).append(made.g);
		this.live.set(key, { ...made, sig, cur: from, from, to, gone: false });
		made.apply(from);
	}

	private edgeSig(e: Edge) { return `${e.tone ?? ''}|${!!e.arrow}|${!!e.dash}|${e.t ?? ''}`; }
	private edgeNums(e: Edge): Nums { return { x1: e.x1, y1: e.y1, x2: e.x2, y2: e.y2, b: e.bend ?? 0 }; }

	private makeEdge(e: Edge) {
		const g = svgEl('g') as SVGGElement;
		const tone = e.tone === 'a' ? '-a' : e.tone === 'b' ? '-b' : e.tone === 'c' ? '-c' : e.tone === 'bad' ? '-bad' : '';
		const cls = tone === '-c' ? 'ds-line-c' : tone === '-bad' ? 'ds-line-bad' : `dg-line${tone}`;
		const path = svgEl('path', { class: cls + (e.dash ? ' ds-dash' : '') });
		if (e.arrow) path.setAttribute('marker-end', `url(#${this.id}-h${tone})`);
		g.append(path);
		let label: Element | undefined;
		if (e.t) {
			label = svgEl('text', { 'text-anchor': 'middle', class: `ds-elabel ${textClass[e.tone ?? ''] ?? ''}` });
			label.textContent = e.t;
			g.append(label);
		}
		const apply = (n: Nums) => {
			const L = Math.hypot(n.x2 - n.x1, n.y2 - n.y1) || 1;
			const mx = (n.x1 + n.x2) / 2 - ((n.y2 - n.y1) / L) * n.b * 2;
			const my = (n.y1 + n.y2) / 2 + ((n.x2 - n.x1) / L) * n.b * 2;
			path.setAttribute('d', Math.abs(n.b) < 0.5 ? `M${n.x1},${n.y1} L${n.x2},${n.y2}` : `M${n.x1},${n.y1} Q${mx},${my} ${n.x2},${n.y2}`);
			label?.setAttribute('x', String((n.x1 + n.x2) / 2 - ((n.y2 - n.y1) / L) * n.b));
			label?.setAttribute('y', String((n.y1 + n.y2) / 2 + ((n.x2 - n.x1) / L) * n.b));
			g.setAttribute('opacity', String(n.o));
		};
		return { g, apply };
	}

	private makeNode(s: Shape) {
		const g = svgEl('g') as SVGGElement;
		const tone = s.tone ?? '';
		const [hw, hh] = half(s);
		if (s.k === 'box') g.append(svgEl('rect', { x: -hw, y: -hh, width: hw * 2, height: hh * 2, rx: 4, class: cellClass[tone] }));
		if (s.k === 'circle') g.append(svgEl('circle', { r: hw, class: cellClass[tone] }));
		if (s.ring) g.append(s.k === 'circle' ? svgEl('circle', { r: hw + 4, class: 'ds-ring' }) : svgEl('rect', { x: -hw - 3, y: -hh - 3, width: hw * 2 + 6, height: hh * 2 + 6, rx: 6, class: 'ds-ring' }));
		const text = (t: string, y: number, cls: string) => {
			const e = svgEl('text', { y, 'text-anchor': s.anchor ?? 'middle', class: cls });
			e.textContent = t;
			g.append(e);
		};
		if (s.t) text(s.t, 0.5, s.small && !textClass[tone] ? 'dg-t-muted' : `${textClass[tone] ?? ''}${s.small ? ' ds-small' : ''}`);
		if (s.top) text(s.top, -hh - 11, 'dg-t-muted');
		if (s.bot) text(s.bot, hh + 12, 'dg-t-muted');
		const apply = (n: Nums) => {
			g.setAttribute('transform', `translate(${n.x},${n.y})`);
			g.setAttribute('opacity', String(n.o));
		};
		return { g, apply };
	}
}

const SPEED: Record<string, number> = { slow: 1.7, normal: 1, fast: 0.4 };

export async function setup(root: HTMLElement) {
	const $ = <T extends Element>(q: string) => root.querySelector<T>(q)!;
	const ids = (root.dataset.sims || '').split(',');
	const loaded: Record<string, Sim> = {};
	const stage = new Stage($<SVGSVGElement>('.ds-svg'), $<HTMLElement>('.ds-stage'));
	const svg = $<SVGSVGElement>('.ds-svg');
	const say = $<HTMLElement>('.ds-say');
	const vars = $<HTMLElement>('.ds-vars');
	const count = $<HTMLElement>('.ds-count');
	const codeBox = $<HTMLElement>('.ds-code');
	const codeList = $<HTMLElement>('.ds-code ol');
	const codeName = $<HTMLElement>('.ds-code-name');
	const groupsEl = $<HTMLElement>('.ds-groups');
	const legend = $<HTMLElement>('.ds-legend');
	const btn = (act: string) => $<HTMLButtonElement>(`[data-act="${act}"]`);
	const calm = window.matchMedia('(prefers-reduced-motion: reduce)');

	let sim: Sim;
	let frames: Frame[] = [];
	let at = 0;
	let timer = 0;
	let playing = false;

	const speed = () => SPEED[$<HTMLSelectElement>('.ds-speed select').value] ?? 1;

	function schedule() {
		clearTimeout(timer);
		if (!playing) return;
		if (at >= frames.length - 1) { playing = false; buttons(); return; }
		// longer sentences stay on screen longer
		timer = window.setTimeout(() => { at++; draw(); schedule(); }, (900 + 30 * frames[at].say.length) * speed());
	}
	function stop() { playing = false; clearTimeout(timer); }

	function buttons() {
		const n = frames.length;
		btn('first').disabled = btn('back').disabled = at === 0;
		btn('step').disabled = btn('last').disabled = at >= n - 1;
		btn('play').disabled = n < 2;
		btn('play').textContent = playing ? 'Pause' : at >= n - 1 && n > 1 ? 'Replay' : 'Play';
		count.textContent = n > 1 ? `Step ${at + 1} of ${n}` : '';
	}

	function draw(animate = true) {
		const f = frames[at];
		stage.show(f, animate && !calm.matches);
		say.textContent = f.say;
		say.className = `ds-say${f.tone ? ` ${f.tone}` : ''}`;
		svg.setAttribute('aria-label', `${sim.name}: ${f.say}`);
		vars.replaceChildren(...(f.vars ?? []).map(([k, v]) => {
			const s = document.createElement('span');
			const b = document.createElement('b');
			b.textContent = v;
			s.append(`${k} = `, b);
			return s;
		}));
		const hot = new Set(Array.isArray(f.line) ? f.line : f.line === undefined ? [] : [f.line]);
		[...codeList.children].forEach((li, i) => {
			li.classList.toggle('hot', hot.has(i));
			if (hot.has(i)) li.setAttribute('aria-current', 'step');
			else li.removeAttribute('aria-current');
		});
		buttons();
	}

	function setCode(op?: Op) {
		codeBox.hidden = !op?.code?.length;
		codeName.textContent = op ? op.label : '';
		codeList.replaceChildren(...(op?.code ?? []).map((l) => {
			const li = document.createElement('li');
			li.textContent = l;
			return li;
		}));
	}

	function rest(message: string, reset = true) {
		stop();
		setCode();
		frames = [{ ...sim.view(), say: message }];
		at = 0;
		stage.frameAll(frames, reset);
		draw(!reset);
	}

	function values(): Record<string, string> {
		const a: Record<string, string> = {};
		groupsEl.querySelectorAll<HTMLInputElement | HTMLSelectElement>('[data-field]').forEach((e) => { a[e.dataset.field!] = e.value; });
		return a;
	}
	function fill(v?: Record<string, string>) {
		for (const [k, val] of Object.entries(v ?? {})) {
			const e = groupsEl.querySelector<HTMLInputElement>(`[data-field="${k}"]`);
			if (e) e.value = val;
		}
	}

	function run(op: Op) {
		stop();
		let next: Frame[];
		try {
			next = op.run(values());
		} catch (err) {
			if (!(err instanceof SimError)) throw err;
			// the structure is unchanged: show it at rest with the reason
			setCode();
			frames = [{ ...sim.view(), say: err.message, tone: 'bad' }];
			at = 0;
			stage.frameAll(frames);
			draw();
			return;
		}
		setCode(op);
		frames = next;
		at = 0;
		stage.frameAll(frames);
		fill(sim.suggest?.(op.id));
		playing = frames.length > 1 && !calm.matches;
		draw();
		schedule();
	}

	function buildGroup(g: Group) {
		const row = document.createElement('div');
		row.className = 'ds-group';
		if (g.label) {
			const s = document.createElement('span');
			s.className = 'ds-group-label';
			s.textContent = g.label;
			row.append(s);
		}
		for (const f of g.fields) {
			const lab = document.createElement('label');
			lab.className = `ds-field${f.wide ? ' wide' : ''}`;
			const s = document.createElement('span');
			s.textContent = f.label;
			let e: HTMLInputElement | HTMLSelectElement;
			if (f.type === 'select') {
				e = document.createElement('select');
				for (const [v, t] of f.options ?? []) e.add(new Option(t, v));
			} else {
				e = document.createElement('input');
				e.type = 'text';
				if (f.type === 'int') e.inputMode = 'numeric';
				e.autocomplete = 'off';
				e.spellcheck = false;
				e.maxLength = f.maxlength ?? (f.type === 'int' ? 7 : 40);
				e.addEventListener('keydown', (ev) => { if ((ev as KeyboardEvent).key === 'Enter') { ev.preventDefault(); run(g.ops[0]); } });
			}
			e.value = f.value;
			e.dataset.field = f.id;
			lab.append(s, e);
			row.append(lab);
		}
		const box = document.createElement('div');
		box.className = 'ds-ops';
		for (const op of g.ops) {
			const b = document.createElement('button');
			b.type = 'button';
			b.textContent = op.label;
			b.dataset.op = op.id;
			b.addEventListener('click', () => run(op));
			box.append(b);
		}
		row.append(box);
		return row;
	}

	async function choose(id: string) {
		stop();
		root.querySelectorAll<HTMLButtonElement>('.ds-chips button').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.id === id)));
		loaded[id] ??= await registry[id]();
		if (root.dataset.current && root.dataset.want !== id) return; // another tab was chosen meanwhile
		sim = loaded[id];
		root.dataset.current = id;
		$<HTMLElement>('.ds-intro').textContent = sim.intro;
		groupsEl.replaceChildren(...sim.groups.map(buildGroup));
		btn('clear').hidden = !sim.clear;
		legend.replaceChildren(...(sim.legend ?? []).map(([tone, t]) => {
			const li = document.createElement('li');
			const sw = document.createElement('span');
			sw.className = `dg-swatch ${tone || 'plain'}`;
			li.append(sw, t);
			return li;
		}));
		rest('Pick an operation above to see it step by step.');
		root.classList.add('ready');
	}

	root.querySelectorAll<HTMLButtonElement>('.ds-chips button').forEach((b) =>
		b.addEventListener('click', () => { root.dataset.want = b.dataset.id!; choose(b.dataset.id!); }));
	const go = (i: number) => { stop(); at = Math.max(0, Math.min(frames.length - 1, i)); draw(); };
	btn('first').addEventListener('click', () => go(0));
	btn('back').addEventListener('click', () => go(at - 1));
	btn('step').addEventListener('click', () => go(at + 1));
	btn('last').addEventListener('click', () => go(frames.length - 1));
	btn('play').addEventListener('click', () => {
		if (playing) { stop(); buttons(); return; }
		if (at >= frames.length - 1) { at = 0; draw(); }
		playing = true;
		buttons();
		schedule();
	});
	btn('reset').addEventListener('click', () => { sim.reset(); groupsEl.replaceChildren(...sim.groups.map(buildGroup)); rest('Back to the starting example.'); });
	btn('clear').addEventListener('click', () => { sim.clear?.(); rest('Empty. Add something to begin.'); });

	root.dataset.want = ids[0];
	await choose(ids[0]);
}
