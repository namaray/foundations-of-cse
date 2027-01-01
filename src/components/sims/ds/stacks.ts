import { intIn, recorder, strip, plural, SimError, type Shape, type Sim, type Tone } from './core.ts';

export function stack(): Sim {
	const MAX = 6;
	let uid = 0;
	let s: { id: number; v: number }[] = [];
	const START = [10, 20, 30];
	const load = (vs: number[]) => { s = vs.map((v) => ({ id: uid++, v })); };
	load(START);
	const view = (h: { hot?: number; tone?: Tone; float?: { id: number; v: number }; top?: number } = {}) => {
		const nodes: Shape[] = [];
		for (let i = 0; i < MAX; i++) {
			nodes.push({ id: `s${i}`, k: 'box', x: 0, y: -i * 40, w: 110, h: 40, tone: 'dim' });
			nodes.push({ id: `i${i}`, k: 'text', x: -72, y: -i * 40, t: String(i), small: true });
		}
		s.forEach((it, i) => nodes.push({ id: `v${it.id}`, k: 'box', x: 0, y: -i * 40, w: 102, h: 33, t: String(it.v), tone: it.id === h.hot ? h.tone ?? 'b' : '', z: 1 }));
		if (h.float) nodes.push({ id: `v${h.float.id}`, k: 'box', x: 170, y: -MAX * 40 + 10, w: 102, h: 33, t: String(h.float.v), tone: h.tone ?? 'b', z: 2 });
		const t = s.length - 1;
		const ty = t < 0 ? 40 : -t * 40;
		nodes.push({ id: 'top', k: 'text', x: 92, y: ty, t: `top = ${t}`, tone: 'b', anchor: 'start' });
		return { nodes, edges: [{ id: 'top', x1: 88, y1: ty, x2: 60, y2: ty, tone: 'b' as Tone, arrow: true }] };
	};
	return {
		name: 'Stack',
		intro: 'Everything happens at the top. Push a few values, then pop them and notice the order they come out.',
		groups: [{
			fields: [{ id: 'v', label: 'Value', type: 'int', value: '40' }],
			ops: [
				{
					id: 'push', label: 'Push', code: ['if (top == MAX - 1) overflow;', 'stack[++top] = x;'],
					run(f) {
						const it = { id: uid++, v: intIn(f, 'v', -999, 999) };
						const { frames, snap } = recorder(view);
						if (s.length === MAX) { snap(`Overflow: all ${MAX} slots are used, so ${it.v} cannot be pushed.`, 0, { float: it, tone: 'bad' }, { tone: 'bad' }); return frames; }
						snap(`Push ${it.v}. There is room, since top is ${s.length - 1} and the last slot is ${MAX - 1}.`, 0, { float: it });
						s.push(it);
						snap(`Move top up to ${s.length - 1} and write ${it.v} there. Nothing else moves: O(1).`, 1, { hot: it.id, tone: 'c' }, { tone: 'ok' });
						return frames;
					},
				},
				{
					id: 'pop', label: 'Pop', code: ['if (top == -1) underflow;', 'return stack[top--];'],
					run() {
						const { frames, snap } = recorder(view);
						if (!s.length) { snap('Underflow: top is −1, so there is nothing to pop.', 0, {}, { tone: 'bad' }); return frames; }
						const it = s[s.length - 1];
						snap(`The top item is ${it.v}. It was pushed last, so it leaves first.`, 0, { hot: it.id });
						s.pop();
						snap(`Return ${it.v} and move top down to ${s.length - 1}. O(1).`, 1, { float: it, tone: 'c' }, { tone: 'ok', vars: [['returned', String(it.v)]] });
						return frames;
					},
				},
				{
					id: 'peek', label: 'Peek', code: ['return stack[top];'],
					run() {
						const { frames, snap } = recorder(view);
						if (!s.length) { snap('The stack is empty, so there is no top item.', 0, {}, { tone: 'bad' }); return frames; }
						const it = s[s.length - 1];
						snap(`The top item is ${it.v}. Peek only looks; nothing is removed.`, 0, { hot: it.id, tone: 'c' }, { tone: 'ok', vars: [['top item', String(it.v)]] });
						return frames;
					},
				},
			],
		}],
		reset: () => load(START),
		clear: () => load([]),
		view: () => view(),
		suggest: (id) => (id === 'push' ? { v: String(s.length * 10 + 10) } : {}),
	};
}

// ---------- reading a list of symbols with a stack ----------
interface Tape { tokens: string[]; i: number; stack: string[]; out?: string[]; outLabel?: string; hot?: Tone; }
function tapeView(h: Tape) {
	const nodes: Shape[] = strip('in', 'Input', h.tokens, 0, 0, (i) => (i === h.i ? h.hot ?? 'b' : i < h.i ? 'dim' : ''));
	nodes.push(...strip('st', 'Stack', h.stack, 0, 58, (i) => (i === h.stack.length - 1 ? 'a' : '')));
	if (h.stack.length) nodes.push({ id: 'st-top', k: 'text', x: Math.max(...nodes.filter((n) => /^st-\d/.test(n.id)).map((n) => n.x + (n.w ?? 0) / 2)) + 10, y: 58, t: '← top', small: true, anchor: 'start' });
	if (h.out) nodes.push(...strip('out', h.outLabel ?? 'Output', h.out, 0, 116, () => 'c'));
	return { nodes, edges: [] };
}

export function brackets(): Sim {
	const START = '{ [ ( ) ] }';
	const pair: Record<string, string> = { ')': '(', ']': '[', '}': '{' };
	return {
		name: 'Balanced brackets',
		intro: 'Type any text with brackets. Openers are pushed, and each closer must match the top of the stack.',
		groups: [{
			fields: [{ id: 's', label: 'Text', type: 'text', value: START, wide: true, maxlength: 24 }],
			ops: [
				{
					id: 'check', label: 'Check', code: ['for each symbol c:', '    if c is ( [ {   push(c)', '    if c is ) ] }', '        if empty or top does not match: not balanced', '        pop()', 'balanced if the stack is empty'],
					run(f) {
						const tokens = [...(f.s ?? '')].filter((c) => c.trim());
						if (!tokens.length) throw new SimError('Type something with brackets, such as (a + [b]).');
						const { frames, snap } = recorder(tapeView);
						const st: string[] = [];
						snap('Read from left to right with an empty stack.', 0, { tokens, i: -1, stack: [] });
						for (let i = 0; i < tokens.length; i++) {
							const c = tokens[i];
							if ('([{'.includes(c)) { st.push(c); snap(`${c} opens, so push it.`, 1, { tokens, i, stack: [...st] }); continue; }
							if (!pair[c]) { snap(`${c} is not a bracket. Skip it.`, 0, { tokens, i, stack: [...st] }); continue; }
							const top = st[st.length - 1];
							if (top !== pair[c]) {
								snap(top ? `${c} needs ${pair[c]} on top, but the top is ${top}. Not balanced.` : `${c} closes, but the stack is empty: nothing was opened. Not balanced.`, 3, { tokens, i, stack: [...st], hot: 'bad' }, { tone: 'bad' });
								return frames;
							}
							st.pop();
							snap(`${c} matches the ${top} on top, so pop it.`, [2, 4], { tokens, i, stack: [...st], hot: 'c' });
						}
						if (st.length) snap(`The input is finished but ${st.join(' ')} ${st.length === 1 ? 'was' : 'were'} never closed. Not balanced.`, 5, { tokens, i: tokens.length, stack: st }, { tone: 'bad' });
						else snap('The input is finished and the stack is empty: balanced.', 5, { tokens, i: tokens.length, stack: st }, { tone: 'ok' });
						return frames;
					},
				},
			],
		}],
		reset() {},
		view: () => tapeView({ tokens: START.split(' '), i: -1, stack: [] }),
		legend: [['b', 'reading'], ['a', 'top of the stack'], ['c', 'matched']],
	};
}

const prec: Record<string, number> = { '+': 1, '-': 1, '*': 2, '/': 2, '^': 3 };

/** Splits an infix expression and checks that operands and operators alternate properly. */
export function parseInfix(text: string): string[] {
	const tokens = text.match(/\d+|[A-Za-z]|[-+*/^()]|\S/g) ?? [];
	if (!tokens.length) throw new SimError('Type an expression such as A + B * C.');
	if (tokens.length > 21) throw new SimError('That is a bit long to draw. Use at most 21 symbols.');
	let depth = 0;
	let want = true; // expecting an operand
	for (const t of tokens) {
		if (/^\w+$/.test(t) && t !== '_') { if (!want) throw new SimError(`There is no operator before ${t}.`); want = false; }
		else if (t === '(') { if (!want) throw new SimError('There is no operator before “(”.'); depth++; }
		else if (t === ')') { if (want) throw new SimError('Something is missing before “)”.'); if (--depth < 0) throw new SimError('There is a “)” without a “(”.'); }
		else if (prec[t]) { if (want) throw new SimError(`Something is missing before ${t}.`); want = true; }
		else throw new SimError(`“${t}” is not allowed. Use letters, numbers, + − * / ^ and round brackets.`);
	}
	if (want) throw new SimError('The expression ends with an operator.');
	if (depth) throw new SimError('A “(” is never closed.');
	return tokens;
}

export function infix(): Sim {
	const START = 'A + B * C - D / E';
	return {
		name: 'Infix to postfix',
		intro: 'Operands go straight to the output. Operators wait on the stack until something of lower precedence arrives.',
		groups: [{
			fields: [{ id: 's', label: 'Infix', type: 'text', value: START, wide: true }],
			ops: [{
				id: 'convert', label: 'Convert', code: ['operand:  write it to the output', '(:        push it', '):        pop to the output until (', 'operator: pop while top has higher or equal precedence', '          then push it', 'end:      pop everything left'],
				run(f) {
					const tokens = parseInfix(f.s ?? '');
					const { frames, snap } = recorder(tapeView);
					const st: string[] = [], out: string[] = [];
					const h = (i: number): Tape => ({ tokens, i, stack: [...st], out: [...out] });
					snap('Scan from left to right.', undefined, h(-1));
					tokens.forEach((t, i) => {
						if (/\w/.test(t)) { out.push(t); snap(`${t} is an operand: write it out.`, 0, h(i)); }
						else if (t === '(') { st.push(t); snap('Push ( and wait for its ).', 1, h(i)); }
						else if (t === ')') {
							const moved: string[] = [];
							while (st[st.length - 1] !== '(') { const x = st.pop()!; moved.push(x); out.push(x); }
							st.pop();
							snap(`Pop ${moved.length ? moved.join(', then ') : 'nothing'} until (, then drop both brackets.`, 2, h(i));
						} else {
							const moved: string[] = [];
							while (st.length && st[st.length - 1] !== '(' && (prec[st[st.length - 1]] > prec[t] || (prec[st[st.length - 1]] === prec[t] && t !== '^'))) { const x = st.pop()!; moved.push(x); out.push(x); }
							const top = st[st.length - 1];
							const why = !top ? 'the stack is empty' : top === '(' ? '( stops the popping' : t === '^' && top === '^' ? '^ groups from the right, so an equal ^ stays' : `${top} has lower precedence than ${t}`;
							st.push(t);
							snap(moved.length ? `${moved.join(' and ')} ${moved.length > 1 ? 'have' : 'has'} higher or equal precedence than ${t}, so pop to the output. Then push ${t}.` : `Push ${t}: ${why}.`, moved.length ? [3, 4] : 4, h(i));
						}
					});
					if (st.length) { const left = [...st].reverse(); while (st.length) out.push(st.pop()!); snap(`End of input: pop what is left, ${left.join(', then ')}.`, 5, h(tokens.length)); }
					snap(`Postfix: ${out.join(' ')}. The operands kept their order and no brackets are needed.`, undefined, h(tokens.length), { tone: 'ok' });
					return frames;
				},
			}],
		}],
		reset() {},
		view: () => tapeView({ tokens: parseInfix(START), i: -1, stack: [], out: [] }),
		legend: [['b', 'reading'], ['a', 'top of the stack'], ['c', 'output']],
	};
}

const show = (x: number) => String(Math.round(x * 100) / 100);
export function postfix(): Sim {
	const START = '5 3 + 8 2 - *';
	return {
		name: 'Evaluate postfix',
		intro: 'Numbers are pushed. An operator pops two numbers and pushes the answer. Put spaces between the symbols.',
		groups: [{
			fields: [{ id: 's', label: 'Postfix', type: 'text', value: START, wide: true }],
			ops: [{
				id: 'eval', label: 'Evaluate', code: ['number:   push it', 'operator: right = pop();', '          left = pop();', '          push(left op right);', 'end:      the answer is the only item left'],
				run(f) {
					const tokens = (f.s ?? '').trim().split(/\s+/).filter(Boolean);
					if (!tokens.length) throw new SimError('Type a postfix expression such as 5 3 +.');
					if (tokens.length > 17) throw new SimError('That is a bit long to draw. Use at most 17 symbols.');
					const odd = tokens.find((t) => !/^-?\d{1,4}$/.test(t) && !prec[t]);
					if (odd) throw new SimError(`“${odd}” is not a number or operator. Put spaces between symbols, as in 5 3 +.`);
					const { frames, snap } = recorder(tapeView);
					const st: number[] = [];
					const h = (i: number, hot?: Tone): Tape => ({ tokens, i, stack: st.map(show), hot });
					snap('Scan from left to right with an empty stack.', undefined, h(-1));
					for (let i = 0; i < tokens.length; i++) {
						const t = tokens[i];
						if (!prec[t]) { st.push(Number(t)); snap(`${t} is a number: push it.`, 0, h(i)); continue; }
						if (st.length < 2) { snap(`${t} needs two numbers, but the stack has ${plural(st.length, 'item')}. This is not valid postfix.`, 1, h(i, 'bad'), { tone: 'bad' }); return frames; }
						const r = st.pop()!, l = st.pop()!;
						if (t === '/' && r === 0) { st.push(l, r); snap(`${show(l)} / 0 is not defined, so stop here.`, 3, h(i, 'bad'), { tone: 'bad' }); return frames; }
						const v = t === '+' ? l + r : t === '-' ? l - r : t === '*' ? l * r : t === '/' ? l / r : l ** r;
						if (!Number.isFinite(v) || Math.abs(v) > 1e9) { st.push(l, r); snap('That number is too large to show here.', 3, h(i, 'bad'), { tone: 'bad' }); return frames; }
						st.push(v);
						snap(`Pop ${show(r)} (right), then ${show(l)} (left). ${show(l)} ${t} ${show(r)} = ${show(v)}, so push ${show(v)}.`, [1, 2, 3], h(i));
					}
					if (st.length > 1) snap(`${st.length} numbers are left, so an operator is missing. This is not valid postfix.`, 4, h(tokens.length), { tone: 'bad' });
					else snap(`One item is left: the answer is ${show(st[0])}.`, 4, h(tokens.length), { tone: 'ok' });
					return frames;
				},
			}],
		}],
		reset() {},
		view: () => tapeView({ tokens: START.split(' '), i: -1, stack: [] }),
		legend: [['b', 'reading'], ['a', 'top of the stack']],
	};
}
