---
title: "Artificial Intelligence: demo class prep"
description: "Demo classes and follow-up questions for Artificial Intelligence."
sidebar:
  label: "Artificial Intelligence"
  order: 9
tableOfContents:
  maxHeadingLevel: 2
---

11 topics you could be asked to teach, with the basics first. Open a topic to see a short class, what to put on the whiteboard, and follow-up questions with answers.

To practise, read the steps once, close the page, and teach the topic aloud. [How to run the session](/demo-class/)

## 1. Intelligent agents and PEAS

**In one sentence:** An agent is anything that senses its surroundings and acts on them to reach a goal.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Intelligent agents and PEAS</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | Is a robot vacuum cleaner intelligent? What does it need to do its job? | Title. Pause for an answer. |
| 2. Define | It must sense and act. It sees dirt and walls, and it moves and cleans. We call this an agent. | sense → think → act |
| 3. Draw | The agent gets information through sensors, and it changes the world through actuators. | The loop |
| 4. PEAS | To describe an agent we ask four questions. How do we measure success? Where is it? How does it act? How does it sense? | P, E, A, S |
| 5. Example | For a self-driving car: safe and fast trip; roads and traffic; steering and brakes; cameras and GPS. | Fill in the table |
| 6. Check | What are the sensors of a chess program? | Take answers. Only the input of the opponent's move. It doesn't need a camera. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,582px)" class="dg" viewBox="0 0 520 180" role="img" aria-labelledby="demo-agent-t"><title id="demo-agent-t">The environment reaches the agent through sensors, and the agent acts through actuators.</title><defs><marker id="ah-demo-agent" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-agent-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-agent-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><path class="dg-line" d="M405,55 V25 H115 V53" marker-end="url(#ah-demo-agent)"/><path class="dg-line" d="M115,125 V155 H405 V127" marker-end="url(#ah-demo-agent)"/><rect class="dg-cell-a" x="40" y="55" width="150" height="70" rx="5"/><text class="dg-t-a" x="115" y="90" text-anchor="middle">Agent: think</text><rect class="dg-cell-c" x="330" y="55" width="150" height="70" rx="5"/><text class="dg-t-c" x="405" y="90" text-anchor="middle">Environment</text><text class="dg-t-strong" x="260" y="12" text-anchor="middle" style="font-size:14px">sensors: what it sees</text><text class="dg-t-strong" x="260" y="170" text-anchor="middle" style="font-size:14px">actuators: what it does</text></svg><figcaption>The loop never stops: sense, think, act, and sense again.</figcaption></figure>

```text
PEAS              SELF-DRIVING CAR       VACUUM ROBOT
Performance       safe, legal, quick     clean floor, low power
Environment       roads, traffic         rooms, furniture
Actuators         steering, brakes       wheels, brush
Sensors           cameras, GPS           dirt and bump sensors
```

### Follow-up questions

**The basics**

1. **What is artificial intelligence?** The field of building machines that do tasks which normally need human intelligence, such as understanding language, planning and recognising images.
2. **What is a rational agent?** One that chooses the action expected to give the best result, based on what it knows. It is not always right, because it cannot know everything.
3. **What are the types of agents?** Simple reflex, model-based, goal-based, utility-based, and learning agents.
4. **What is the Turing test?** A person chats with a human and a machine. If the person cannot tell which is which, the machine passes.

**Going deeper**

5. **What is the difference between a simple reflex and a model-based agent?** A simple reflex agent reacts only to what it senses now. A model-based one also remembers what it cannot see at the moment.
6. **What is the difference between a fully and a partially observable environment?** In chess you see the whole board, so it is fully observable. In poker, or on the road, you don't see everything.
7. **What is the difference between narrow and general AI?** Narrow AI does particular tasks, such as recognising faces. General AI would do any intellectual task that a person can, and it has not been clearly achieved.

**About teaching**

8. **How would you check understanding?** Give each group a different agent, such as a spam filter or a delivery drone, and ask for its PEAS.

**Common mistake:** writing sensors under actuators. Sensors bring information in, and actuators send action out.

Full lesson: [Intelligent Agents](/artificial-intelligence/intelligent-agents/)

</details>

## 2. Uninformed search: BFS and DFS

**In one sentence:** Uninformed search looks for the goal without any hint about where it is, either level by level (BFS) or path by path (DFS).

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Uninformed search: BFS and DFS</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | You lost your keys somewhere in a building. You have no idea where. How do you search? | Title. Pause for an answer. |
| 2. Define | Two ways. Check every room on this floor, then the next floor. Or follow one corridor to its end, then come back. | BFS = wide, DFS = deep |
| 3. BFS | S first, then A and B, then C, D and G. It goes level by level. | S A B C D G |
| 4. DFS | S, A, C, back, D, back, then B, G. It goes deep first. | S A C D B G |
| 5. Compare | BFS finds the path with the fewest steps, but needs a lot of memory. DFS needs little memory, but may find a long path. | The table |
| 6. Check | Why do we call both "uninformed"? | Take answers. They don't know whether they are getting closer to the goal. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 225" role="img" aria-labelledby="demo-search-t"><title id="demo-search-t">The same tree numbered in BFS order and in DFS order.</title><defs><marker id="ah-demo-search" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-search-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-search-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="127.8" y1="43.2" x2="92.2" y2="81.8"/><line class="dg-line" x1="152.2" y1="43.2" x2="187.8" y2="81.8"/><line class="dg-line" x1="71.5" y1="110.8" x2="53.5" y2="144.2"/><line class="dg-line" x1="88.5" y1="110.8" x2="106.5" y2="144.2"/><line class="dg-line" x1="200" y1="113" x2="200" y2="142"/><line class="dg-line" x1="407.8" y1="43.2" x2="372.2" y2="81.8"/><line class="dg-line" x1="432.2" y1="43.2" x2="467.8" y2="81.8"/><line class="dg-line" x1="351.5" y1="110.8" x2="333.5" y2="144.2"/><line class="dg-line" x1="368.5" y1="110.8" x2="386.5" y2="144.2"/><line class="dg-line" x1="480" y1="113" x2="480" y2="142"/><circle class="dg-cell" cx="140" cy="30" r="18"/><text x="140" y="30" text-anchor="middle">S</text><circle class="dg-cell" cx="80" cy="95" r="18"/><text x="80" y="95" text-anchor="middle">A</text><circle class="dg-cell" cx="200" cy="95" r="18"/><text x="200" y="95" text-anchor="middle">B</text><circle class="dg-cell" cx="45" cy="160" r="18"/><text x="45" y="160" text-anchor="middle">C</text><circle class="dg-cell" cx="115" cy="160" r="18"/><text x="115" y="160" text-anchor="middle">D</text><circle class="dg-cell-c" cx="200" cy="160" r="18"/><text class="dg-t-c" x="200" y="160" text-anchor="middle">G</text><text class="dg-t-b" x="167" y="18" text-anchor="middle">1</text><text class="dg-t-b" x="107" y="83" text-anchor="middle">2</text><text class="dg-t-b" x="227" y="83" text-anchor="middle">3</text><text class="dg-t-b" x="72" y="148" text-anchor="middle">4</text><text class="dg-t-b" x="142" y="148" text-anchor="middle">5</text><text class="dg-t-b" x="227" y="148" text-anchor="middle">6</text><text class="dg-t-strong" x="140" y="208" text-anchor="middle">BFS: level by level</text><circle class="dg-cell" cx="420" cy="30" r="18"/><text x="420" y="30" text-anchor="middle">S</text><circle class="dg-cell" cx="360" cy="95" r="18"/><text x="360" y="95" text-anchor="middle">A</text><circle class="dg-cell" cx="480" cy="95" r="18"/><text x="480" y="95" text-anchor="middle">B</text><circle class="dg-cell" cx="325" cy="160" r="18"/><text x="325" y="160" text-anchor="middle">C</text><circle class="dg-cell" cx="395" cy="160" r="18"/><text x="395" y="160" text-anchor="middle">D</text><circle class="dg-cell-c" cx="480" cy="160" r="18"/><text class="dg-t-c" x="480" y="160" text-anchor="middle">G</text><text class="dg-t-b" x="447" y="18" text-anchor="middle">1</text><text class="dg-t-b" x="387" y="83" text-anchor="middle">2</text><text class="dg-t-b" x="507" y="83" text-anchor="middle">5</text><text class="dg-t-b" x="352" y="148" text-anchor="middle">3</text><text class="dg-t-b" x="422" y="148" text-anchor="middle">4</text><text class="dg-t-b" x="507" y="148" text-anchor="middle">6</text><text class="dg-t-strong" x="420" y="208" text-anchor="middle">DFS: deep first</text></svg><figcaption>The amber numbers show when each node is visited. G is the goal.</figcaption></figure>

```text
             BFS                DFS
uses         queue              stack
goes         level by level     deep first
finds        fewest steps       any path
memory       high: O(b^d)       low: O(b × m)

b = children per node,  d = depth of the goal,
m = deepest level
```

### Follow-up questions

**The basics**

1. **What is a state space?** All the situations that can be reached from the start by the possible actions.
2. **What do complete and optimal mean?** Complete: it always finds a solution if there is one. Optimal: it finds the cheapest solution.
3. **Is BFS optimal?** Yes, if every step has the same cost.
4. **Is DFS complete?** Not always. In an infinite or very deep space it can go down a wrong path for ever.

**Going deeper**

5. **What is iterative deepening?** DFS with limit 0, then 1, then 2, and so on. It uses little memory, as DFS does, and finds the nearest goal, as BFS does.
6. **Isn't iterative deepening wasteful?** Only a little. Most nodes are in the last level, so repeating the upper levels costs little.
7. **What is uniform-cost search?** It always expands the path with the lowest cost so far. It is optimal even when steps have different costs.

**About teaching**

8. **How would you show the difference?** Use the same tree twice and number the nodes in the order they are visited. The two number patterns speak for themselves.

**Common mistake:** stopping DFS at the first path and calling it the shortest.

Full lesson: [Uninformed Search](/artificial-intelligence/uninformed-search/)

</details>

## 3. A\* search

**In one sentence:** A\* finds the cheapest path by adding the cost so far to an estimate of the cost that remains.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: A* search</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | You drive to another city. At each crossing, do you look only at the distance already driven, or also at how far you still have to go? | Title. Pause for an answer. |
| 2. Define | Both. A\* adds them: g is the cost so far, and h is a guess of what remains. | f = g + h |
| 3. Trace 1 | From S: A has 1 + 4 = 5, and B has 2 + 5 = 7. The smallest is A. | f(A) = 5, f(B) = 7 |
| 4. Trace 2 | From A to G: 1 + 7 = 8, and h is 0, so 8. But B has 7, which is smaller, so look at B first. | f(G) = 8 through A |
| 5. Finish | From B to G: 2 + 5 = 7. So G gets 7, better than 8. G is now the smallest, and we are done. | S → B → G, cost 7 |
| 6. Check | What if all guesses are 0? | Take answers. Then f = g, and it becomes uniform-cost search. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,515px)" class="dg" viewBox="0 0 460 210" role="img" aria-labelledby="demo-astar-t"><title id="demo-astar-t">Graph S to A 1, S to B 2, A to G 7, B to G 5, with estimates h.</title><defs><marker id="ah-demo-astar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-astar-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-astar-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="68.9" y1="98.3" x2="199.3" y2="52.3" marker-end="url(#ah-demo-astar)"/><line class="dg-line-a" x1="68.9" y1="111.7" x2="199.3" y2="157.7" marker-end="url(#ah-demo-astar-a)"/><line class="dg-line" x1="239" y1="51.3" x2="379.1" y2="98" marker-end="url(#ah-demo-astar)"/><line class="dg-line-a" x1="239" y1="158.7" x2="379.1" y2="112" marker-end="url(#ah-demo-astar-a)"/><text class="dg-t-muted" x="138.1" y="86.6" text-anchor="middle">1</text><text class="dg-t-muted" x="130.1" y="146" text-anchor="middle">2</text><text class="dg-t-muted" x="305.3" y="86.1" text-anchor="middle">7</text><text class="dg-t-muted" x="312.8" y="146.7" text-anchor="middle">5</text><circle class="dg-cell" cx="50" cy="105" r="20"/><text x="50" y="105" text-anchor="middle">S</text><circle class="dg-cell" cx="220" cy="45" r="20"/><text x="220" y="45" text-anchor="middle">A</text><circle class="dg-cell" cx="220" cy="165" r="20"/><text x="220" y="165" text-anchor="middle">B</text><circle class="dg-cell-c" cx="400" cy="105" r="20"/><text class="dg-t-c" x="400" y="105" text-anchor="middle">G</text><text class="dg-t-b" x="50" y="142" text-anchor="middle" style="font-size:14px">h = 6</text><text class="dg-t-b" x="220" y="14" text-anchor="middle" style="font-size:14px">h = 4</text><text class="dg-t-b" x="220" y="199" text-anchor="middle" style="font-size:14px">h = 5</text><text class="dg-t-b" x="400" y="142" text-anchor="middle" style="font-size:14px">h = 0</text></svg><figcaption>The number on each arrow is the real cost. The amber h is the guess of what remains.</figcaption></figure>

```text
f(n) = g(n) + h(n)
       so far   guess of the rest

open                     take
S (0 + 6 = 6)            S
A (1 + 4 = 5)
B (2 + 5 = 7)            A
B (7)   G (8 + 0 = 8)    B
G (7 + 0 = 7)            G    goal

answer: S → B → G   cost 7
```

### Follow-up questions

**The basics**

1. **What is a heuristic?** A quick estimate of the cost from a state to the goal, such as the straight-line distance on a map.
2. **What is an admissible heuristic?** One that never overestimates the real cost. With it, A\* tree search always finds the cheapest path.
3. **How is A\* different from greedy best-first search?** Greedy uses only h, so it is quick but may find a costly path. A\* uses g + h.
4. **How is A\* different from Dijkstra's algorithm?** Dijkstra has no estimate, so it is A\* with h = 0. A good estimate lets A\* look at fewer nodes.

**Going deeper**

5. **What is a consistent heuristic?** One where h never drops by more than the cost of a step: h(n) ≤ cost(n, m) + h(m). Every consistent heuristic is also admissible, if h is 0 at the goal.
6. **What heuristics are used for the 8-puzzle?** The number of misplaced tiles, and the Manhattan distance. Manhattan is better, because it is closer to the real cost without going over it.
7. **What is the main weakness of A\*?** Memory. It keeps all the generated nodes. IDA* uses much less.

**About teaching**

8. **How would you prevent mistakes?** Write every node as g + h = f, never only f. Students then see which part is real and which is a guess.

**Common mistake:** stopping when the goal is first **seen**. Stop only when the goal is **taken** as the smallest. In this example, the first path to G cost 8, and the best is 7.

Full lesson: [Informed Search](/artificial-intelligence/informed-search/)

</details>

## 4. Hill climbing

**In one sentence:** Hill climbing always moves to a better neighbour, and stops when no neighbour is better.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Hill climbing</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | You are on a mountain in thick fog. You want the top. What do you do? | Title. Pause for an answer. |
| 2. Define | Feel around with your foot and step where it goes up. When every side goes down, stop. This is hill climbing. | move to a better neighbour, stop if none |
| 3. Show | Starting here, we go up and stop at this hill. But look: there is a higher one. | The curve with two hills |
| 4. Problem | We are on a local maximum. It is the best nearby, but not the best of all. | local maximum, global maximum |
| 5. Fix | One fix is simple: start again from several random places and keep the best. | random restart |
| 6. Check | Why doesn't it remember the path it took? | Take answers. Only the final state matters, so it needs very little memory. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 210" role="img" aria-labelledby="demo-hill-t"><title id="demo-hill-t">A curve with a small hill on the left and a higher hill on the right.</title><defs><marker id="ah-demo-hill" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-hill-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-hill-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><path class="dg-line-a" d="M20,190 C70,180 90,90 150,90 C210,90 220,165 270,165 C330,165 350,35 420,35 C480,35 500,180 540,190"/><circle class="dg-head-b" cx="60" cy="165" r="7"/><text class="dg-t-b" x="40" y="142" text-anchor="middle">start</text><circle class="dg-head-b" cx="150" cy="90" r="7"/><text class="dg-t-b" x="150" y="66" text-anchor="middle" style="font-size:14px">stops here: local maximum</text><circle class="dg-head" cx="420" cy="35" r="7"/><text class="dg-t-strong" x="420" y="14" text-anchor="middle" style="font-size:14px">global maximum</text></svg><figcaption>From the left side, every step goes up until the small hill. The higher hill is never seen.</figcaption></figure>

```text
current = any start
repeat:
    next = best neighbour of current
    if next is not better than current:
        stop and return current
    current = next

PROBLEMS                     FIXES
local maximum                random restart
flat area (plateau)          sideways moves
narrow ridge                 other kinds of moves
```

### Follow-up questions

**The basics**

1. **What is a local maximum?** A state that is better than all its neighbours, but not the best overall.
2. **What type of algorithm is it?** A local search, and greedy: it looks only at the neighbours and takes the best one.
3. **Is hill climbing complete or optimal?** In general neither. It may stop at a local maximum.
4. **What is a good use for it?** Problems where only the final arrangement matters, such as timetables, N-Queens or layouts.

**Going deeper**

5. **How does simulated annealing improve it?** It sometimes accepts a worse move, so it can leave a local maximum. The chance is large at the start and becomes smaller over time.
6. **How is a genetic algorithm different?** It works with many solutions at once. It combines good ones (crossover) and changes some at random (mutation).
7. **How is gradient descent related?** It is the same idea going downhill: it follows the slope to reduce an error. It is used to train neural networks.

**About teaching**

8. **How would you show it on the board?** Cover the curve with paper, leaving only a small window. Students must decide with only that view.

**Common mistake:** thinking the first top you reach is the answer.

Full lesson: [Informed Search](/artificial-intelligence/informed-search/)

</details>

## 5. Minimax

**In one sentence:** Minimax chooses the best move in a game by assuming that the opponent will also play their best.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Minimax</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | In chess, before you move, what do you ask yourself? | Title. Pause for an answer. |
| 2. Define | "What will my opponent do then?" Minimax does this. I am MAX and want a high score. My opponent is MIN and wants a low one. | MAX ▲, MIN ▼ |
| 3. Left | Look at the left move. MIN can choose 3, 12 or 8. MIN takes 3. | 3 in the left node |
| 4. Others | The middle: 2, 4, 6. MIN takes 2. The right: 14, 5, 2. MIN takes 2. | 2 and 2 |
| 5. Top | Now it is my turn: 3, 2, 2. I take 3. So I play the left move. | 3 at the top |
| 6. Check | The right side has 14. Why don't I go there? | Take answers. Because MIN would never give me 14. I would get 2. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 235" role="img" aria-labelledby="demo-minimax-t"><title id="demo-minimax-t">Minimax tree: MIN values 3, 2, 2 and MAX value 3.</title><defs><marker id="ah-demo-minimax" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-minimax-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-minimax-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="279.8" y1="40.6" x2="125.2" y2="106.4"/><line class="dg-line" x1="92.1" y1="132.8" x2="57.6" y2="180.4"/><line class="dg-line" x1="105" y1="137" x2="105" y2="177"/><line class="dg-line" x1="117.9" y1="132.8" x2="152.4" y2="180.4"/><line class="dg-line" x1="300" y1="54" x2="300" y2="93"/><line class="dg-line" x1="287.1" y1="132.8" x2="252.6" y2="180.4"/><line class="dg-line" x1="300" y1="137" x2="300" y2="177"/><line class="dg-line" x1="312.9" y1="132.8" x2="347.4" y2="180.4"/><line class="dg-line" x1="320.2" y1="40.6" x2="474.8" y2="106.4"/><line class="dg-line" x1="482.1" y1="132.8" x2="447.6" y2="180.4"/><line class="dg-line" x1="495" y1="137" x2="495" y2="177"/><line class="dg-line" x1="507.9" y1="132.8" x2="542.4" y2="180.4"/><rect class="dg-cell" x="27" y="180" width="40" height="34" rx="5"/><text x="47" y="197" text-anchor="middle" style="font-size:14px">3</text><rect class="dg-cell" x="85" y="180" width="40" height="34" rx="5"/><text x="105" y="197" text-anchor="middle" style="font-size:14px">12</text><rect class="dg-cell" x="143" y="180" width="40" height="34" rx="5"/><text x="163" y="197" text-anchor="middle" style="font-size:14px">8</text><circle class="dg-cell-b" cx="105" cy="115" r="22"/><text class="dg-t-b" x="105" y="115" text-anchor="middle" style="font-size:13px">3</text><rect class="dg-cell" x="222" y="180" width="40" height="34" rx="5"/><text x="242" y="197" text-anchor="middle" style="font-size:14px">2</text><rect class="dg-cell" x="280" y="180" width="40" height="34" rx="5"/><text x="300" y="197" text-anchor="middle" style="font-size:14px">4</text><rect class="dg-cell" x="338" y="180" width="40" height="34" rx="5"/><text x="358" y="197" text-anchor="middle" style="font-size:14px">6</text><circle class="dg-cell-b" cx="300" cy="115" r="22"/><text class="dg-t-b" x="300" y="115" text-anchor="middle" style="font-size:13px">2</text><rect class="dg-cell" x="417" y="180" width="40" height="34" rx="5"/><text x="437" y="197" text-anchor="middle" style="font-size:14px">14</text><rect class="dg-cell" x="475" y="180" width="40" height="34" rx="5"/><text x="495" y="197" text-anchor="middle" style="font-size:14px">5</text><rect class="dg-cell" x="533" y="180" width="40" height="34" rx="5"/><text x="553" y="197" text-anchor="middle" style="font-size:14px">2</text><circle class="dg-cell-b" cx="495" cy="115" r="22"/><text class="dg-t-b" x="495" y="115" text-anchor="middle" style="font-size:13px">2</text><circle class="dg-cell-a" cx="300" cy="32" r="22"/><text class="dg-t-a" x="300" y="32" text-anchor="middle">3</text><text class="dg-t-a" x="345" y="32" style="font-size:14px">MAX ▲ (me)</text><text class="dg-t-b" x="36" y="96" text-anchor="middle" style="font-size:14px">MIN ▼</text></svg><figcaption>MIN takes the smallest of each group. MAX then takes the largest of the three.</figcaption></figure>

```text
start from the bottom and go up

left     MIN of 3, 12, 8   =  3
middle   MIN of 2, 4, 6    =  2
right    MIN of 14, 5, 2   =  2

top      MAX of 3, 2, 2    =  3   → play left
```

### Follow-up questions

**The basics**

1. **For which games does minimax work?** Games with two players who take turns, where both see everything, and one's gain is the other's loss. Examples are chess and tic-tac-toe.
2. **What is the time complexity?** O(bᵐ), where b is the number of moves at each turn and m is the depth of the game.
3. **In which order is the tree visited?** Depth-first. It goes down to the end and brings values back up.
4. **What is a utility value?** The score at the end of a game for MAX, such as +1 for a win, 0 for a draw and −1 for a loss.

**Going deeper**

5. **Chess is too large. What do programs do?** They stop at a certain depth and estimate the position with an evaluation function, for example by counting the value of the pieces.
6. **What if the opponent does not play perfectly?** MAX gets at least the minimax value, maybe more. But minimax will not try to use the opponent's weakness.
7. **What about games with dice?** Use expectiminimax, which adds chance nodes and takes the average of their values.

**About teaching**

8. **How would you make it active?** Two students play MAX and MIN on the board and choose in turn. The class predicts the result.

**Common mistake:** taking the largest value at every level. The levels alternate between MAX and MIN.

Full lesson: [Adversarial Search](/artificial-intelligence/adversarial-search/)

</details>

## 6. Alpha–beta pruning

**In one sentence:** Alpha–beta pruning gives the same answer as minimax but skips branches that cannot change it.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Alpha–beta pruning</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | One shop sells a phone for 300. In the next shop, the first thing you see is a damaged phone for the same price. Do you check everything else there? | Title. Pause for an answer. |
| 2. Define | You skip what cannot change your decision. Alpha–beta does this in a game tree. | same answer, less work |
| 3. Left | The left branch gives 3. So MAX already has 3. We call this alpha. | α = 3 |
| 4. Cut | In the middle, the first value is 2. MIN will take 2 or less. But I already have 3. So why look at 4 and 6? | 2 ≤ 3 → cut |
| 5. Right | On the right: 14, then 5, then 2. Here the bad value comes last, so nothing is saved. | No cut |
| 6. Check | What if the 2 came first on the right? | Take answers. Then we could skip 14 and 5 as well. The order of moves matters. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 235" role="img" aria-labelledby="demo-alphabeta-t"><title id="demo-alphabeta-t">The same tree: after seeing 2 in the middle, 4 and 6 are skipped.</title><defs><marker id="ah-demo-alphabeta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-alphabeta-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-alphabeta-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="279.8" y1="40.6" x2="125.2" y2="106.4"/><line class="dg-line" x1="92.1" y1="132.8" x2="57.6" y2="180.4"/><line class="dg-line" x1="105" y1="137" x2="105" y2="177"/><line class="dg-line" x1="117.9" y1="132.8" x2="152.4" y2="180.4"/><line class="dg-line" x1="300" y1="54" x2="300" y2="93"/><line class="dg-line" x1="287.1" y1="132.8" x2="252.6" y2="180.4"/><line class="dg-line" x1="300" y1="137" x2="300" y2="177" stroke-dasharray="5 4"/><line class="dg-line" x1="312.9" y1="132.8" x2="347.4" y2="180.4" stroke-dasharray="5 4"/><line class="dg-line" x1="320.2" y1="40.6" x2="474.8" y2="106.4"/><line class="dg-line" x1="482.1" y1="132.8" x2="447.6" y2="180.4"/><line class="dg-line" x1="495" y1="137" x2="495" y2="177"/><line class="dg-line" x1="507.9" y1="132.8" x2="542.4" y2="180.4"/><rect class="dg-cell" x="27" y="180" width="40" height="34" rx="5"/><text x="47" y="197" text-anchor="middle" style="font-size:14px">3</text><rect class="dg-cell" x="85" y="180" width="40" height="34" rx="5"/><text x="105" y="197" text-anchor="middle" style="font-size:14px">12</text><rect class="dg-cell" x="143" y="180" width="40" height="34" rx="5"/><text x="163" y="197" text-anchor="middle" style="font-size:14px">8</text><circle class="dg-cell-b" cx="105" cy="115" r="22"/><text class="dg-t-b" x="105" y="115" text-anchor="middle" style="font-size:13px">3</text><rect class="dg-cell" x="222" y="180" width="40" height="34" rx="5"/><text x="242" y="197" text-anchor="middle" style="font-size:14px">2</text><rect class="dg-cell-dim" x="280" y="180" width="40" height="34" rx="5"/><text x="300" y="197" text-anchor="middle" style="font-size:14px">4</text><text class="dg-t-b" x="300" y="226" text-anchor="middle" style="font-size:12.5px">skipped</text><rect class="dg-cell-dim" x="338" y="180" width="40" height="34" rx="5"/><text x="358" y="197" text-anchor="middle" style="font-size:14px">6</text><text class="dg-t-b" x="358" y="226" text-anchor="middle" style="font-size:12.5px">skipped</text><circle class="dg-cell-b" cx="300" cy="115" r="22"/><text class="dg-t-b" x="300" y="115" text-anchor="middle" style="font-size:13px">≤ 2</text><rect class="dg-cell" x="417" y="180" width="40" height="34" rx="5"/><text x="437" y="197" text-anchor="middle" style="font-size:14px">14</text><rect class="dg-cell" x="475" y="180" width="40" height="34" rx="5"/><text x="495" y="197" text-anchor="middle" style="font-size:14px">5</text><rect class="dg-cell" x="533" y="180" width="40" height="34" rx="5"/><text x="553" y="197" text-anchor="middle" style="font-size:14px">2</text><circle class="dg-cell-b" cx="495" cy="115" r="22"/><text class="dg-t-b" x="495" y="115" text-anchor="middle" style="font-size:13px">2</text><circle class="dg-cell-a" cx="300" cy="32" r="22"/><text class="dg-t-a" x="300" y="32" text-anchor="middle">3</text><text class="dg-t-a" x="345" y="32" style="font-size:14px">MAX ▲ (me)</text><text class="dg-t-b" x="36" y="96" text-anchor="middle" style="font-size:14px">MIN ▼</text><text class="dg-t-a" x="150" y="50" text-anchor="middle" style="font-size:14px">α = 3</text></svg><figcaption>MAX already has 3. The middle can give 2 at most, so 4 and 6 are never read.</figcaption></figure>

```text
α = the best MAX can already get     (starts at −∞)
β = the best MIN can already get     (starts at +∞)

CUT when α ≥ β

left      3, 12, 8     → 3        α = 3
middle    2            → 2 ≤ 3    CUT: skip 4 and 6
right     14, 5, 2     → 2        nothing skipped

answer: 3, the same as minimax      7 leaves, not 9
```

### Follow-up questions

**The basics**

1. **Does pruning change the answer?** No. The value at the top is always the same as in minimax.
2. **What are alpha and beta?** Alpha is the best value MAX can already be sure of. Beta is the best value MIN can already be sure of.
3. **When do we cut?** When alpha is greater than or equal to beta.
4. **Why is it useful?** It looks at fewer nodes, so in the same time the program can look further ahead.

**Going deeper**

5. **How much does it save?** With the best order of moves, O(b^(m/2)) and not O(b^m). So it can search about twice as deep.
6. **How do programs get a good order?** They try strong moves first, such as captures in chess, or the best moves from a search of smaller depth.
7. **What is the worst case?** If the worst moves come first, nothing is cut, and it does the same work as minimax.

**About teaching**

8. **Where do students get lost?** In the symbols. First explain the cut with the sentence "I already have 3, and here I get 2 or less". Write α and β after that.

**Common mistake:** cutting inside the first branch. You need one finished value to compare with before you can skip anything.

Full lesson: [Adversarial Search](/artificial-intelligence/adversarial-search/)

</details>

## 7. Constraint satisfaction: map colouring

**In one sentence:** A constraint satisfaction problem asks you to give a value to every variable without breaking any rule.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Constraint satisfaction: map colouring</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | Colour this map with three colours, so that neighbours never have the same colour. | A map with four areas. Pause while they try. |
| 2. Define | This is a CSP. It has three parts: what we must fill, what we can use, and what is not allowed. | Variables, Domains, Constraints |
| 3. Map | Variables: the areas A, B, C, D. Values: red, green, blue. Rule: neighbours are different. | Write the three parts |
| 4. Solve | A is red. B touches A, so green. C touches both, so blue. D touches B and C, so red. | Colour one at a time |
| 5. Explain | If at some point no colour is left, go back and change the last choice. This is backtracking. | no value left → go back |
| 6. Check | Sudoku is also a CSP. What are its variables? | Take answers. The empty cells. The values are 1 to 9. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:420px;max-width:min(100%,470px)" class="dg" viewBox="0 0 420 215" role="img" aria-labelledby="demo-csp-t"><title id="demo-csp-t">Areas A, B, C, D as a graph; A red, B green, C blue, D red.</title><defs><marker id="ah-demo-csp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-csp-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-csp-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="80" y1="98.9" x2="190" y2="49.1"/><line class="dg-line" x1="80" y1="117.1" x2="190" y2="166.9"/><line class="dg-line" x1="210" y1="62" x2="210" y2="154"/><line class="dg-line" x1="230" y1="49.1" x2="340" y2="98.9"/><line class="dg-line" x1="230" y1="166.9" x2="340" y2="117.1"/><circle class="dg-cell" cx="60" cy="108" r="22"/><text x="60" y="108" text-anchor="middle">A</text><circle class="dg-cell" cx="210" cy="40" r="22"/><text x="210" y="40" text-anchor="middle">B</text><circle class="dg-cell" cx="210" cy="176" r="22"/><text x="210" y="176" text-anchor="middle">C</text><circle class="dg-cell" cx="360" cy="108" r="22"/><text x="360" y="108" text-anchor="middle">D</text><text class="dg-t-strong" x="60" y="145" text-anchor="middle">red</text><text class="dg-t-strong" x="265" y="32" text-anchor="middle">green</text><text class="dg-t-strong" x="262" y="184" text-anchor="middle">blue</text><text class="dg-t-strong" x="360" y="145" text-anchor="middle">red</text></svg><figcaption>Each circle is an area, and a line means &quot;these two touch&quot;. A and D do not touch, so both can be red.</figcaption></figure>

```text
variables      A, B, C, D
values         red, green, blue
constraints    A≠B  A≠C  B≠C  B≠D  C≠D

A = red
B = green       (not red)
C = blue        (not red, not green)
D = red         (not green, not blue)   ✓ solved
```

### Follow-up questions

**The basics**

1. **What are the three parts of a CSP?** Variables, a domain of possible values for each, and constraints.
2. **What is backtracking?** Give values one at a time. When a variable has no legal value, go back and change an earlier choice.
3. **Give some real examples.** Timetables, exam seating, Sudoku, and assigning radio frequencies.
4. **What is forward checking?** After each choice, remove the values that are no longer possible from the neighbours. If one has no value left, go back immediately.

**Going deeper**

5. **Which variable should you choose first?** The one with the fewest values left (MRV). It is the most likely to fail, so find out early.
6. **Which value should you try first?** The one that leaves the most choices for the neighbours. It is called the least constraining value.
7. **What is arc consistency?** For every value of X there is at least one allowed value of its neighbour Y. The AC-3 algorithm removes all values that break this.
8. **What is the four-colour theorem?** Any flat map can be coloured with at most four colours, so that no neighbours match.

**About teaching**

9. **How would you involve the class?** Let students colour the map, and make a bad choice on purpose so that they see backtracking happen.

**Common mistake:** giving values without checking the earlier ones. Check the constraints at every step, not at the end.

Full lesson: [Constraint Satisfaction](/artificial-intelligence/csp/)

</details>

## 8. Bayes' theorem

**In one sentence:** Bayes' theorem tells you how to change your belief when you get new evidence.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Bayes&#x27; theorem</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | A disease affects 1 person in 100. A test is 90% accurate. Your test is positive. Are you 90% likely to be ill? | Title. Pause for an answer. Most will say yes. |
| 2. People | Let's count people, not percentages. Take 1,000 people. 10 are ill, and 990 are healthy. | 1000 → 10 and 990 |
| 3. Test | The test finds 9 of the 10 ill people. But it is also wrong for 10% of the healthy ones: 99 people. | 9 positive, 99 positive |
| 4. Answer | So 108 people are positive, and only 9 of them are ill. 9 out of 108 is about 8%. | 9 / 108 ≈ 8.3% |
| 5. Formula | This is exactly what Bayes' theorem calculates. | P(ill given +) = P(+ given ill) × P(ill) / P(+) |
| 6. Check | Why is the answer so low? | Take answers. The disease is rare, so the healthy group is much larger and gives more false alarms. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 220" role="img" aria-labelledby="demo-bayes-t"><title id="demo-bayes-t">1000 people split into 10 ill and 990 healthy; 9 and 99 test positive.</title><defs><marker id="ah-demo-bayes" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-bayes-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-bayes-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="270" y1="46" x2="165" y2="84" marker-end="url(#ah-demo-bayes)"/><line class="dg-line" x1="330" y1="46" x2="435" y2="84" marker-end="url(#ah-demo-bayes)"/><line class="dg-line" x1="155" y1="126" x2="82" y2="166" marker-end="url(#ah-demo-bayes)"/><line class="dg-line" x1="155" y1="126" x2="227" y2="166" marker-end="url(#ah-demo-bayes)"/><line class="dg-line" x1="445" y1="126" x2="372" y2="166" marker-end="url(#ah-demo-bayes)"/><line class="dg-line" x1="445" y1="126" x2="517" y2="166" marker-end="url(#ah-demo-bayes)"/><rect class="dg-cell" x="230" y="6" width="140" height="40" rx="5"/><text x="300" y="26" text-anchor="middle">1000 people</text><rect class="dg-cell-b" x="90" y="86" width="130" height="40" rx="5"/><text class="dg-t-b" x="155" y="106" text-anchor="middle">10 ill</text><rect class="dg-cell-c" x="380" y="86" width="130" height="40" rx="5"/><text class="dg-t-c" x="445" y="106" text-anchor="middle">990 healthy</text><rect class="dg-cell-b" x="20" y="168" width="125" height="40" rx="5"/><text class="dg-t-b" x="82.5" y="188" text-anchor="middle" style="font-size:14px">9 positive</text><rect class="dg-cell" x="165" y="168" width="125" height="40" rx="5"/><text x="227.5" y="188" text-anchor="middle" style="font-size:14px">1 negative</text><rect class="dg-cell-b" x="310" y="168" width="125" height="40" rx="5"/><text class="dg-t-b" x="372.5" y="188" text-anchor="middle" style="font-size:14px">99 positive</text><rect class="dg-cell" x="455" y="168" width="125" height="40" rx="5"/><text x="517.5" y="188" text-anchor="middle" style="font-size:14px">891 negative</text></svg><figcaption>Positive tests: 9 + 99 = 108 people. Only 9 of them are ill.</figcaption></figure>

```text
              P(B | A) × P(A)
P(A | B)  =  ─────────────────
                   P(B)

P(ill | +) = 0.9 × 0.01 / (0.9 × 0.01 + 0.1 × 0.99)
           = 0.009 / 0.108
           ≈ 0.083      about 8%
```

### Follow-up questions

**The basics**

1. **What are the prior and the posterior?** The prior is your belief before the evidence: 1%. The posterior is your belief after it: about 8%.
2. **What is conditional probability?** The probability of A when we know that B has happened: P(A | B) = P(A and B) / P(B).
3. **Where is Bayes' theorem used?** Spam filters, medical diagnosis, speech recognition and machine learning.
4. **Is P(A given B) the same as P(B given A)?** No. Most ill people test positive, but most people who test positive here are not ill.

**Going deeper**

5. **What is a naive Bayes classifier?** It uses Bayes' theorem and assumes that the features are independent once the class is known. This is rarely true, but it often works well.
6. **What happens with a second positive test?** The old result becomes the new prior. Starting from 8.3%, a second independent positive test gives about 45%.
7. **What is a Bayesian network?** A directed graph without cycles. Nodes are random variables, arrows show direct influence, and each node has a table of probabilities.

**About teaching**

8. **Why use 1,000 people and not the formula first?** People understand counts more easily than percentages. When they see 9 out of 108, the formula only confirms it.

**Common mistake:** ignoring how rare the disease is. This is called the base rate fallacy.

Full lesson: [Uncertainty](/artificial-intelligence/uncertainty/)

</details>

## 9. Rules and forward chaining

**In one sentence:** A rule-based system stores facts and if–then rules, and uses them to reach new facts.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Rules and forward chaining</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | A doctor sees fever and cough. How does the doctor decide what it may be? | Title. Pause for an answer. |
| 2. Define | The doctor knows rules: if this and this, then that. We can give such rules to a computer. | facts + rules → new facts |
| 3. Rules | Rule 1: fever and cough, then flu. Rule 2: flu, then rest. | R1, R2 |
| 4. Trace | Facts: fever, cough. Rule 1 fits, so we add flu. Now rule 2 fits, so we add rest. | The facts grow |
| 5. Explain | We began with facts and moved forward. So this is forward chaining. | facts → goal |
| 6. Backward | Or begin with the goal. "Is rest needed?" That needs flu. Flu needs fever and cough. Are they true? Yes. | goal → facts |
| 7. Check | A detective has a suspect and looks for proof. Which direction is that? | Take answers. Backward: from the goal to the facts. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 130" role="img" aria-labelledby="demo-chain-t"><title id="demo-chain-t">Fever and cough lead to flu by rule 1, and flu leads to rest by rule 2.</title><defs><marker id="ah-demo-chain" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-chain-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-chain-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="120" y1="32" x2="238" y2="58" marker-end="url(#ah-demo-chain)"/><line class="dg-line" x1="120" y1="96" x2="238" y2="70" marker-end="url(#ah-demo-chain)"/><line class="dg-line" x1="350" y1="64" x2="438" y2="64" marker-end="url(#ah-demo-chain)"/><rect class="dg-cell-a" x="10" y="12" width="110" height="40" rx="5"/><text class="dg-t-a" x="65" y="32" text-anchor="middle">fever</text><rect class="dg-cell-a" x="10" y="76" width="110" height="40" rx="5"/><text class="dg-t-a" x="65" y="96" text-anchor="middle">cough</text><rect class="dg-cell-b" x="240" y="44" width="110" height="40" rx="5"/><text class="dg-t-b" x="295" y="64" text-anchor="middle">flu</text><rect class="dg-cell-c" x="440" y="44" width="110" height="40" rx="5"/><text class="dg-t-c" x="495" y="64" text-anchor="middle">rest</text><text class="dg-t-strong" x="190" y="64" text-anchor="middle">R1</text><text class="dg-t-strong" x="394" y="50" text-anchor="middle">R2</text></svg><figcaption>Forward chaining reads the arrows from left to right. Backward chaining starts at &quot;rest&quot; and goes left.</figcaption></figure>

```text
RULES    R1:  fever AND cough  →  flu
         R2:  flu              →  rest

FORWARD                     BACKWARD
facts: fever, cough         goal: rest?
R1 → add flu                needs flu       (R2)
R2 → add rest               needs fever, cough  (R1)
                            both are facts  ✓
```

### Follow-up questions

**The basics**

1. **What is an expert system?** A program that uses the knowledge of human experts, usually as rules, to give advice in one field. MYCIN, for blood infections, is a famous example.
2. **What are the main parts of an expert system?** The knowledge base with facts and rules, the inference engine that applies them, and a user interface. Many also explain their answers.
3. **What is modus ponens?** If "P implies Q" is true and P is true, then Q is true. Each step of forward chaining uses it.
4. **What is the difference between forward and backward chaining?** Forward goes from facts to conclusions. Backward goes from a goal to the facts it needs.

**Going deeper**

5. **When is each one better?** Forward suits new data arriving all the time, such as monitoring. Backward suits one particular question, such as a diagnosis.
6. **What is the difference between propositional and first-order logic?** Propositional logic has only whole statements. First-order logic can speak about objects, their relations, and "all" or "some".
7. **How are rule-based systems different from machine learning?** In one, people write the rules. In the other, the program finds patterns in data. Rules are easy to explain, but hard to write for tasks such as recognising faces.

**About teaching**

8. **How would you practise this?** Write rules on cards and facts on the board. Students hold up a card when its conditions are met, and add the new fact.

**Common mistake:** using a rule when only one of its conditions is true. With AND, all must be true.

Full lesson: [Logic and Knowledge](/artificial-intelligence/logic-knowledge/)

</details>

## 10. Fuzzy logic

**In one sentence:** Fuzzy logic allows something to be partly true, with any value between 0 and 1.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Fuzzy logic</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | Is 25 degrees hot? Raise your hand. And 30? And 29.9? | Title and a temperature line. Pause for an answer. |
| 2. Problem | If "hot" begins at exactly 30, then 29.9 is not hot at all. That is not how people think. | A sharp step at 30 |
| 3. Define | In fuzzy logic, 25 degrees can be half hot: 0.5. The value shows how much it belongs. | 0 … 0.5 … 1 |
| 4. Show | Below 20 it is 0. Above 30 it is 1. Between them it rises slowly. | The sloping line |
| 5. Use | So a fan does not jump from off to full speed. It turns faster little by little. | rule: if hot then fan is fast |
| 6. Check | How hot is 28 degrees in this picture? | Take answers. 0.8, because it is 8 steps out of 10. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 225" role="img" aria-labelledby="demo-fuzzy-t"><title id="demo-fuzzy-t">Membership of hot: 0 up to 20 degrees, rising to 1 at 30 degrees.</title><defs><marker id="ah-demo-fuzzy" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-fuzzy-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-fuzzy-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="60" y1="180" x2="540" y2="180"/><line class="dg-line" x1="60" y1="180" x2="60" y2="25"/><path class="dg-line-a" d="M60,180 H220 L380,40 H540"/><line class="dg-line-b" x1="60" y1="110" x2="300" y2="110" stroke-dasharray="5 4"/><line class="dg-line-b" x1="300" y1="110" x2="300" y2="180" stroke-dasharray="5 4"/><text class="dg-t-muted" x="38" y="180" text-anchor="middle">0</text><text class="dg-t-muted" x="38" y="110" text-anchor="middle">0.5</text><text class="dg-t-muted" x="38" y="40" text-anchor="middle">1</text><text class="dg-t-muted" x="60" y="197" text-anchor="middle">10</text><text class="dg-t-muted" x="140" y="197" text-anchor="middle">15</text><text class="dg-t-muted" x="220" y="197" text-anchor="middle">20</text><text class="dg-t-muted" x="300" y="197" text-anchor="middle">25</text><text class="dg-t-muted" x="380" y="197" text-anchor="middle">30</text><text class="dg-t-muted" x="460" y="197" text-anchor="middle">35</text><text class="dg-t-muted" x="300" y="216" text-anchor="middle">temperature (°C)</text><circle class="dg-head-b" cx="300" cy="110" r="6"/><text class="dg-t-b" x="314" y="116" style="font-size:14px">25° is 0.5 hot</text></svg><figcaption>There is no sudden jump. Being &quot;hot&quot; grows slowly from 0 to 1.</figcaption></figure>

```text
hot(t) = 0                 below 20
       = (t − 20) / 10     from 20 to 30
       = 1                 above 30

hot(25) = 0.5       hot(28) = 0.8

AND = min       OR = max       NOT = 1 − value

hot = 0.8, humid = 0.6   →   hot AND humid = 0.6
```

### Follow-up questions

**The basics**

1. **What is the difference between fuzzy and ordinary (crisp) logic?** In crisp logic something is true or false. In fuzzy logic it can be true to a degree between 0 and 1.
2. **What is a membership function?** The function that gives each value its degree, such as how hot 25 degrees is.
3. **Where is fuzzy logic used?** Washing machines, air conditioners, rice cookers, camera focus and train control.
4. **How are AND, OR and NOT calculated?** Usually AND is the smaller value, OR is the larger, and NOT is 1 minus the value.

**Going deeper**

5. **Is a fuzzy degree the same as a probability?** No. Probability is about not knowing whether something will happen. A fuzzy degree is about how well a word such as "hot" fits something we do know.
6. **What are the steps of a fuzzy system?** Fuzzification (numbers to degrees), applying the rules, combining the results, and defuzzification (back to one number).
7. **What is defuzzification?** Turning the fuzzy result into one exact output, often by taking the centre of the area, called the centroid.

**About teaching**

8. **How would you begin the class?** With a show of hands for 20, 25, 28 and 32 degrees. The share of raised hands already looks like a membership function.

**Common mistake:** saying "0.8 hot means an 80% chance that it is hot". The temperature is known, and only the word is vague.

Full lesson: [Fuzzy Logic](/artificial-intelligence/fuzzy-logic/)

</details>

## 11. Supervised and unsupervised learning

**In one sentence:** Supervised learning learns from examples that have answers, and unsupervised learning finds groups in data that has no answers.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Supervised and unsupervised learning</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | How does a child learn what a cat is? Do you explain the rules? | Title. Pause for an answer. |
| 2. Define | No. You point and say "cat", many times. Machine learning learns from examples in the same way. | data → learn → predict |
| 3. Supervised | If each picture has a name, we have the answers. This is supervised learning. | picture + "cat" |
| 4. Unsupervised | Now I give you a box of mixed buttons and no names. You sort them by colour or size. This is unsupervised. | groups, no names |
| 5. Examples | Is this email spam? Supervised. Which customers are similar? Unsupervised. | One example under each |
| 6. Check | Predicting the price of a house from old sales: which one? | Take answers. Supervised, because the old prices are the answers. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,650px)" class="dg" viewBox="0 0 580 205" role="img" aria-labelledby="demo-ml-t"><title id="demo-ml-t">Supervised: labelled points split by a line. Unsupervised: unlabelled points in two groups.</title><defs><marker id="ah-demo-ml" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-ml-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-ml-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell" x="10" y="30" width="265" height="165" rx="10"/><rect class="dg-cell" x="305" y="30" width="265" height="165" rx="10"/><line class="dg-line" x1="75" y1="185" x2="205" y2="45" stroke-dasharray="5 4"/><ellipse class="dg-cell-dim" cx="367" cy="84" rx="46" ry="40"/><ellipse class="dg-cell-dim" cx="505" cy="140" rx="46" ry="42"/><text class="dg-t-strong" x="142" y="14" text-anchor="middle">supervised</text><text class="dg-t-strong" x="437" y="14" text-anchor="middle">unsupervised</text><text class="dg-t-a" x="45" y="65" text-anchor="middle" style="font-size:14px">cat</text><text class="dg-t-a" x="85" y="90" text-anchor="middle" style="font-size:14px">cat</text><text class="dg-t-a" x="50" y="120" text-anchor="middle" style="font-size:14px">cat</text><text class="dg-t-a" x="100" y="55" text-anchor="middle" style="font-size:14px">cat</text><text class="dg-t-b" x="180" y="120" text-anchor="middle" style="font-size:14px">dog</text><text class="dg-t-b" x="230" y="105" text-anchor="middle" style="font-size:14px">dog</text><text class="dg-t-b" x="205" y="160" text-anchor="middle" style="font-size:14px">dog</text><text class="dg-t-b" x="240" y="145" text-anchor="middle" style="font-size:14px">dog</text><circle class="dg-head" cx="350" cy="70" r="6"/><circle class="dg-head" cx="375" cy="95" r="6"/><circle class="dg-head" cx="345" cy="105" r="6"/><circle class="dg-head" cx="390" cy="65" r="6"/><circle class="dg-head" cx="490" cy="130" r="6"/><circle class="dg-head" cx="520" cy="150" r="6"/><circle class="dg-head" cx="485" cy="165" r="6"/><circle class="dg-head" cx="525" cy="115" r="6"/></svg><figcaption>Left: the names are given, and the program learns the border. Right: no names, and it finds the groups itself.</figcaption></figure>

```text
                 SUPERVISED             UNSUPERVISED
data             with answers (labels)  without answers
goal             predict the answer     find groups, patterns
examples         spam, house price      customer groups
algorithms       decision tree, k-NN    k-means, PCA
                 linear regression

supervised has two kinds:
    classification → a group      spam or not
    regression     → a number     price
```

### Follow-up questions

**The basics**

1. **What is the difference between classification and regression?** Classification predicts a group, such as spam or not. Regression predicts a number, such as a price.
2. **What is a label?** The correct answer given with a training example.
3. **What is reinforcement learning?** The third main type. An agent tries actions and learns from rewards and penalties, as in playing a game.
4. **What is the difference between AI, machine learning and deep learning?** AI is the whole field. Machine learning is the part that learns from data. Deep learning is machine learning with neural networks of many layers.

**Going deeper**

5. **What is overfitting?** The model memorises the training data, including its noise, and does badly on new data. More data, a simpler model and regularisation help.
6. **Why do we split data into training and test sets?** To check the model on data it has never seen. A test on the training data would look better than it really is.
7. **How does k-means work?** Choose k centres, put each point with the nearest centre, move each centre to the middle of its points, and repeat until nothing changes.
8. **Is accuracy always a good measure?** No. If 99% of emails are normal, a model that always says "normal" has 99% accuracy and finds no spam. Use precision and recall.

**About teaching**

9. **How would you demonstrate it?** Give one group coloured cards with names, and another group cards without names. Ask both to organise new cards and explain how.

**Common mistake:** saying unsupervised learning needs no people. Somebody must still choose the method and give the groups a meaning.

Full lesson: [ML Basics](/machine-learning/ml-basics/)

</details>
