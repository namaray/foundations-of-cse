---
title: "Operating Systems: demo class prep"
description: "Demo classes and follow-up questions for Operating Systems."
sidebar:
  label: "Operating Systems"
  order: 8
tableOfContents:
  maxHeadingLevel: 2
---

12 topics you could be asked to teach, with the basics first. Open a topic to see a short class, what to put on the whiteboard, and follow-up questions with answers.

To practise, read the steps once, close the page, and teach the topic aloud. [How to run the session](/demo-class/)

## 1. What an operating system does

**In one sentence:** An operating system is the software between your programs and the hardware; it shares the machine and makes it easy to use.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: What an operating system does</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | You play music, chat and download a file, all at once. There is one computer. Who decides who gets what? | Title. Pause for an answer. |
| 2. Define | The operating system. It manages the hardware and gives services to programs. | User → Apps → OS → Hardware |
| 3. Jobs | It manages the CPU, memory, files and devices. | CPU, Memory, Files, Devices |
| 4. Modes | Apps are not allowed to touch the hardware directly. They run in user mode, and the OS runs in kernel mode. | user mode, kernel mode |
| 5. Show | When your program saves a file, it asks the OS. This request is called a system call. | App → system call → OS → disk |
| 6. Check | Why not let every app use the disk directly? | Take answers. One bad app could read or destroy everyone's files. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,515px)" class="dg" viewBox="0 0 460 225" role="img" aria-labelledby="demo-os-t"><title id="demo-os-t">Layers: user, apps, operating system, hardware.</title><defs><marker id="ah-demo-os" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-os-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-os-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="120" y1="48" x2="120" y2="59" marker-end="url(#ah-demo-os)"/><line class="dg-line" x1="120" y1="103" x2="120" y2="114" marker-end="url(#ah-demo-os)"/><line class="dg-line" x1="120" y1="158" x2="120" y2="169" marker-end="url(#ah-demo-os)"/><rect class="dg-cell" x="20" y="6" width="200" height="42" rx="5"/><text x="120" y="27" text-anchor="middle">User</text><text class="dg-t-muted" x="240" y="27" style="font-size:14px">you</text><rect class="dg-cell-a" x="20" y="61" width="200" height="42" rx="5"/><text class="dg-t-a" x="120" y="82" text-anchor="middle">Apps</text><text class="dg-t-muted" x="240" y="82" style="font-size:14px">browser, music, games</text><rect class="dg-cell-b" x="20" y="116" width="200" height="42" rx="5"/><text class="dg-t-b" x="120" y="137" text-anchor="middle">Operating system</text><text class="dg-t-muted" x="240" y="137" style="font-size:14px">kernel mode</text><rect class="dg-cell" x="20" y="171" width="200" height="42" rx="5"/><text x="120" y="192" text-anchor="middle">Hardware</text><text class="dg-t-muted" x="240" y="192" style="font-size:14px">CPU, RAM, disk, devices</text><text class="dg-t-b" x="240" y="109" style="font-size:13px">↓ system call</text></svg><figcaption>Apps never touch the hardware directly. They ask the operating system.</figcaption></figure>

```text
THE OS MANAGES         EXAMPLE
CPU                    which program runs now
Memory                 who gets which part of RAM
Files                  names, folders, permissions
Devices                keyboard, printer, disk

system call = a program asks the OS to do something
   open()   read()   write()   fork()
```

### Follow-up questions

**The basics**

1. **Give some examples of operating systems.** Windows, macOS, Linux, Android and iOS.
2. **What is a kernel?** The central part of the OS, which is always in memory and controls the hardware.
3. **What is the difference between user mode and kernel mode?** In user mode a program has limited rights. In kernel mode the OS can do everything. This protects the system from bad programs.
4. **What is a system call?** The way a program asks the OS for a service, such as opening a file or creating a process.

**Going deeper**

5. **What is the difference between an interrupt and a trap?** An interrupt comes from hardware, such as a key press. A trap is caused by the running program, such as a system call or a division by zero.
6. **What is the difference between a monolithic kernel and a microkernel?** A monolithic kernel keeps all services in the kernel, which is fast. A microkernel keeps only the minimum there, which is safer but needs more messages.
7. **What is the difference between multiprogramming and time sharing?** Multiprogramming keeps the CPU busy by switching when a job waits. Time sharing also switches after a short time, so that every user gets a quick response.

**About teaching**

8. **What comparison would you use?** A traffic police officer at a crossing. The officer does not drive any car, but decides who goes and prevents crashes.

**Common mistake:** thinking that the windows and icons are the OS. They are only the part you see.

Full lesson: [OS Structure](/operating-systems/os-structure/)

</details>

## 2. Process and process states

**In one sentence:** A process is a program that is running, and it moves between states such as ready, running and waiting.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Process and process states</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | A recipe is in a book. When does it become cooking? | Title. Pause for an answer. |
| 2. Define | When somebody starts to do it. A program is the recipe on the disk. A process is the cooking. | program = on disk, process = running |
| 3. States | A new process gets ready. It waits for the CPU. When it gets the CPU, it is running. | New → Ready → Running |
| 4. Leave 1 | Its time is over? It goes back to ready. It finishes? Terminated. | Running → Ready, Running → Terminated |
| 5. Leave 2 | It needs input from the keyboard? It goes to waiting. When the input arrives, it goes to ready. | Running → Waiting → Ready |
| 6. Check | Can a process go directly from waiting to running? | Take answers. No. It must go to ready and wait for its turn. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 235" role="img" aria-labelledby="demo-states-t"><title id="demo-states-t">Process states: new, ready, running, waiting, terminated.</title><defs><marker id="ah-demo-states" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-states-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-states-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="114" y1="62" x2="148" y2="62" marker-end="url(#ah-demo-states)"/><line class="dg-line" x1="256" y1="54" x2="338" y2="54" marker-end="url(#ah-demo-states)"/><line class="dg-line" x1="340" y1="72" x2="258" y2="72" marker-end="url(#ah-demo-states)"/><line class="dg-line" x1="446" y1="62" x2="503" y2="62" marker-end="url(#ah-demo-states)"/><path class="dg-line" d="M393,84 V197 H353" marker-end="url(#ah-demo-states)"/><path class="dg-line" d="M245,197 H203 V86" marker-end="url(#ah-demo-states)"/><rect class="dg-cell" x="8" y="40" width="106" height="44" rx="5"/><text x="61" y="62" text-anchor="middle">New</text><rect class="dg-cell-a" x="150" y="40" width="106" height="44" rx="5"/><text class="dg-t-a" x="203" y="62" text-anchor="middle">Ready</text><rect class="dg-cell-c" x="340" y="40" width="106" height="44" rx="5"/><text class="dg-t-c" x="393" y="62" text-anchor="middle">Running</text><rect class="dg-cell" x="505" y="40" width="106" height="44" rx="5"/><text x="558" y="62" text-anchor="middle">Terminated</text><rect class="dg-cell-b" x="245" y="175" width="106" height="44" rx="5"/><text class="dg-t-b" x="298" y="197" text-anchor="middle">Waiting</text><text class="dg-t-muted" x="297" y="41" text-anchor="middle">chosen</text><text class="dg-t-muted" x="298" y="88" text-anchor="middle">time over</text><text class="dg-t-muted" x="474" y="48" text-anchor="middle">done</text><text class="dg-t-muted" x="402" y="145">needs input</text><text class="dg-t-muted" x="194" y="145" text-anchor="end">input arrived</text></svg><figcaption>There is no arrow from Waiting to Running. A process must pass through Ready.</figcaption></figure>

```text
Ready → Running        the scheduler chooses it
Running → Ready        its time is over
Running → Waiting      it needs input or output
Waiting → Ready        the input has arrived
Running → Terminated   it has finished
```

### Follow-up questions

**The basics**

1. **What is the difference between a program and a process?** A program is a file on the disk and does nothing by itself. A process is a program in execution, with its own memory and state. One program can have many processes.
2. **What is a PCB?** The process control block: the record that the OS keeps for each process, with its ID, state, program counter, registers and memory information.
3. **What is a context switch?** The OS saves the state of one process in its PCB and loads the state of another, so that the CPU can change between them.
4. **What is the difference between ready and waiting?** A ready process needs only the CPU. A waiting process needs something else first, such as input.

**Going deeper**

5. **Why is a context switch a cost?** During the switch no useful work is done, and the new process begins with its data not yet in the cache.
6. **What does `fork()` do?** It creates a child process that is almost a copy of the parent. It returns 0 in the child and the child's ID in the parent.
7. **What are zombie and orphan processes?** A zombie has finished, but its parent has not read its result yet. An orphan is still running after its parent has ended.

**About teaching**

8. **How would you act this out?** One chair is the CPU. Students are processes: they sit, stand in the ready line, or go to the "waiting for input" corner.

**Common mistake:** drawing an arrow from waiting to running.

Full lesson: [Processes](/operating-systems/processes/)

</details>

## 3. Processes and threads

**In one sentence:** A process is a running program with its own memory, and threads are separate lines of work inside it that share that memory.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Processes and threads</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | In a word processor you type, and at the same time it checks spelling and saves. Is that three programs? | Title. Pause for an answer. |
| 2. Define | No, one program with three threads. A thread is one line of work inside a process. | process ⊃ threads |
| 3. Picture | Think of a house. The process is the house, and the threads are the people in it. They share the kitchen. | The house drawing |
| 4. Share | They share the code, the data and the open files. Each one has its own stack and registers. | shared, own |
| 5. Compare | Another process is another house. To share something between houses, you need to send it. | Two boxes |
| 6. Check | One thread writes to a bad address and crashes. What happens to the others? | Take answers. Usually the whole process ends, because they share one memory. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 215" role="img" aria-labelledby="demo-threads-t"><title id="demo-threads-t">One process with shared code, data and files, and three threads, each with its own stack.</title><defs><marker id="ah-demo-threads" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-threads-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-threads-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell" x="10" y="10" width="540" height="195" rx="10"/><text class="dg-t-strong" x="280" y="30" text-anchor="middle">one process</text><rect class="dg-cell-a" x="40" y="48" width="480" height="42" rx="5"/><text class="dg-t-a" x="280" y="69" text-anchor="middle">shared:  code,  data,  open files</text><rect class="dg-cell-c" x="40" y="110" width="150" height="76" rx="5"/><text class="dg-t-c" x="115" y="130" text-anchor="middle" style="font-size:14px">thread: typing</text><text class="dg-t-muted" x="115" y="160" text-anchor="middle">own stack, registers</text><rect class="dg-cell-c" x="205" y="110" width="150" height="76" rx="5"/><text class="dg-t-c" x="280" y="130" text-anchor="middle" style="font-size:14px">thread: spelling</text><text class="dg-t-muted" x="280" y="160" text-anchor="middle">own stack, registers</text><rect class="dg-cell-c" x="370" y="110" width="150" height="76" rx="5"/><text class="dg-t-c" x="445" y="130" text-anchor="middle" style="font-size:14px">thread: saving</text><text class="dg-t-muted" x="445" y="160" text-anchor="middle">own stack, registers</text></svg><figcaption>Blue is shared by all threads. Teal belongs to one thread only.</figcaption></figure>

```text
                     PROCESS             THREAD
memory               its own             shared with others
creating             slower              faster
switching            slower              faster
talking              needs the OS        reads shared data
one crashes          others are safe     all may stop
```

### Follow-up questions

**The basics**

1. **What do threads share, and what is private?** They share code, global data, the heap and open files. Each has its own stack, registers and program counter.
2. **Why use threads?** To keep a program responsive, to use several CPU cores, and to share data easily at a low cost.
3. **Why is a thread called lightweight?** Creating it and switching to it costs less, because it doesn't need its own memory space.
4. **Give an example of a multithreaded program.** A web browser, a game, or a web server that handles each request in its own thread.

**Going deeper**

5. **What is the danger of sharing memory?** Race conditions: two threads change the same data at the same time, and the result is wrong. Locks prevent this.
6. **What is the difference between concurrency and parallelism?** Concurrency: several tasks make progress by taking turns. Parallelism: several tasks run at the same moment, which needs several cores.
7. **What is the difference between user-level and kernel-level threads?** A library manages user-level threads, so they are fast, but one blocking call can stop them all. The OS manages kernel-level threads, so they can run on several cores.

**About teaching**

8. **How would you explain it in one line?** Processes are different houses, and threads are people who live in one house.

**Common mistake:** saying each thread has its own copy of the global variables. They share one copy.

Full lesson: [Threads](/operating-systems/threads/)

</details>

## 4. CPU scheduling: FCFS and SJF

**In one sentence:** CPU scheduling decides which ready process runs next, and the order can change the average waiting time a lot.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: CPU scheduling: FCFS and SJF</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | At a photocopy shop, the first person has 300 pages and you have one. Do you wait? | Title. Pause for an answer. |
| 2. Define | The OS has the same question: who gets the CPU next? | ready queue → CPU |
| 3. FCFS | First come, first served. P1 needs 24, P2 needs 3, P3 needs 3. They wait 0, 24 and 27. | The first chart, average 17 |
| 4. SJF | Now the shortest first: P2, P3, P1. They wait 0, 3 and 6. | The second chart, average 3 |
| 5. Explain | The same work, but the average falls from 17 to 3. A long job in front makes everyone wait. | convoy effect |
| 6. Check | What is unfair about shortest first? | Take answers. A long job may wait for ever if short ones keep coming. This is starvation. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 190" role="img" aria-labelledby="demo-gantt-t"><title id="demo-gantt-t">FCFS runs P1 then P2 then P3, average wait 17; SJF runs P2, P3, P1, average wait 3.</title><defs><marker id="ah-demo-gantt" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-gantt-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-gantt-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><text class="dg-t-strong" x="8" y="47">FCFS</text><text class="dg-t-muted" x="75" y="81" text-anchor="middle">0</text><rect class="dg-cell-b" x="75" y="28" width="420" height="38" rx="2"/><text class="dg-t-b" x="285" y="47" text-anchor="middle">P1</text><text class="dg-t-muted" x="495" y="81" text-anchor="middle">24</text><rect class="dg-cell-a" x="495" y="28" width="52.5" height="38" rx="2"/><text class="dg-t-a" x="521.2" y="47" text-anchor="middle">P2</text><text class="dg-t-muted" x="547.5" y="81" text-anchor="middle">27</text><rect class="dg-cell-c" x="547.5" y="28" width="52.5" height="38" rx="2"/><text class="dg-t-c" x="573.8" y="47" text-anchor="middle">P3</text><text class="dg-t-muted" x="600" y="81" text-anchor="middle">30</text><text class="dg-t-strong" x="337.5" y="15" text-anchor="middle" style="font-size:14px">average waiting time = 17</text><text class="dg-t-strong" x="8" y="137">SJF</text><text class="dg-t-muted" x="75" y="171" text-anchor="middle">0</text><rect class="dg-cell-a" x="75" y="118" width="52.5" height="38" rx="2"/><text class="dg-t-a" x="101.2" y="137" text-anchor="middle">P2</text><text class="dg-t-muted" x="127.5" y="171" text-anchor="middle">3</text><rect class="dg-cell-c" x="127.5" y="118" width="52.5" height="38" rx="2"/><text class="dg-t-c" x="153.8" y="137" text-anchor="middle">P3</text><text class="dg-t-muted" x="180" y="171" text-anchor="middle">6</text><rect class="dg-cell-b" x="180" y="118" width="420" height="38" rx="2"/><text class="dg-t-b" x="390" y="137" text-anchor="middle">P1</text><text class="dg-t-muted" x="600" y="171" text-anchor="middle">30</text><text class="dg-t-strong" x="337.5" y="105" text-anchor="middle" style="font-size:14px">average waiting time = 3</text></svg><figcaption>The same three jobs in two orders. Putting the long job last cuts the waiting.</figcaption></figure>

```text
All arrive at time 0:   P1 = 24   P2 = 3   P3 = 3

FCFS     waiting: P1 0    P2 24   P3 27     average = 17
SJF      waiting: P2 0    P3 3    P1 6      average = 3

turnaround = finish − arrival
waiting    = turnaround − burst
```

### Follow-up questions

**The basics**

1. **What are waiting time and turnaround time?** Turnaround is the time from arrival to finish. Waiting is turnaround minus the burst time, so it is the time spent in the ready queue.
2. **What is the difference between preemptive and non-preemptive scheduling?** Preemptive can take the CPU away from a running process. Non-preemptive waits until it finishes or stops to wait for something.
3. **What is the convoy effect?** Many short processes wait behind one long process. It happens in FCFS.
4. **Why is SJF called optimal?** When all jobs arrive together, it gives the smallest possible average waiting time.

**Going deeper**

5. **What is the practical problem with SJF?** The OS does not know how long the next burst will be. It can only estimate it from earlier bursts.
6. **What is SRTF?** The preemptive form of SJF. If a new process needs less time than what remains of the current one, it takes the CPU.
7. **How do you prevent starvation?** With ageing: the longer a process waits, the higher its priority becomes.

**About teaching**

8. **How would you make it real?** Three students queue at the board with tasks of 24, 3 and 3 seconds. Change the order and compare how long they wait.

**Common mistake:** forgetting to subtract the arrival time when processes do not all arrive at 0.

Full lesson: [CPU Scheduling](/operating-systems/cpu-scheduling/)

</details>

## 5. Round robin scheduling

**In one sentence:** In round robin, each process gets the CPU for a short fixed time, then goes to the back of the line.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Round robin scheduling</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | One swing, three children. What is the fair way? | Title. Pause for an answer. |
| 2. Define | Everybody gets a short turn, and then goes to the back of the line. That is round robin. | turn = time quantum |
| 3. Show | P1 needs 5, P2 needs 3, P3 needs 1. The quantum is 2. | The three processes |
| 4. Trace | P1 runs 2, and 3 remain. P2 runs 2, and 1 remains. P3 runs 1 and finishes. Then P1, P2, and P1 again. | The chart, piece by piece |
| 5. Explain | Nobody waits long for the first turn. So it is good for systems where people are typing and clicking. | good response time |
| 6. Check | What if the quantum is very large? | Take answers. Everyone finishes in one turn, so it becomes FCFS. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 92" role="img" aria-labelledby="demo-rr-t"><title id="demo-rr-t">Round robin with quantum 2: P1, P2, P3, P1, P2, P1, ending at time 9.</title><defs><marker id="ah-demo-rr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-rr-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-rr-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><text class="dg-t-muted" x="20" y="72" text-anchor="middle">0</text><rect class="dg-cell-b" x="20" y="12" width="114" height="42" rx="2"/><text class="dg-t-b" x="77" y="33" text-anchor="middle">P1</text><text class="dg-t-muted" x="134" y="72" text-anchor="middle">2</text><rect class="dg-cell-a" x="134" y="12" width="114" height="42" rx="2"/><text class="dg-t-a" x="191" y="33" text-anchor="middle">P2</text><text class="dg-t-muted" x="248" y="72" text-anchor="middle">4</text><rect class="dg-cell-c" x="248" y="12" width="57" height="42" rx="2"/><text class="dg-t-c" x="276.5" y="33" text-anchor="middle">P3</text><text class="dg-t-muted" x="305" y="72" text-anchor="middle">5</text><rect class="dg-cell-b" x="305" y="12" width="114" height="42" rx="2"/><text class="dg-t-b" x="362" y="33" text-anchor="middle">P1</text><text class="dg-t-muted" x="419" y="72" text-anchor="middle">7</text><rect class="dg-cell-a" x="419" y="12" width="57" height="42" rx="2"/><text class="dg-t-a" x="447.5" y="33" text-anchor="middle">P2</text><text class="dg-t-muted" x="476" y="72" text-anchor="middle">8</text><rect class="dg-cell-b" x="476" y="12" width="57" height="42" rx="2"/><text class="dg-t-b" x="504.5" y="33" text-anchor="middle">P1</text><text class="dg-t-muted" x="533" y="72" text-anchor="middle">9</text></svg><figcaption>Quantum = 2. P3 needs only 1, so it leaves early and P1 starts at once.</figcaption></figure>

```text
quantum = 2        P1 = 5   P2 = 3   P3 = 1     arrive at 0

time    runs    left after     line behind it
0–2     P1      3              P2 P3 P1
2–4     P2      1              P3 P1 P2
4–5     P3      0  done        P1 P2
5–7     P1      1              P2 P1
7–8     P2      0  done        P1
8–9     P1      0  done

waiting:  P1 = 9 − 5 = 4    P2 = 8 − 3 = 5    P3 = 5 − 1 = 4
average = 13 / 3 = 4.33
```

### Follow-up questions

**The basics**

1. **What is a time quantum?** The longest time a process can run in one turn.
2. **Is round robin preemptive?** Yes. When the quantum ends, the OS takes the CPU away.
3. **What if the quantum is too small?** There are too many context switches, and the CPU spends its time on switching and not on work.
4. **Can starvation happen in round robin?** No. Every process gets a turn. With n processes and quantum q, nobody waits more than (n − 1) × q for the next one.

**Going deeper**

5. **How do you choose a good quantum?** It should be much longer than a context switch, and long enough that most short bursts finish in one turn. Values of 10 to 100 ms are typical.
6. **Is its average waiting time better than SJF?** Usually not. It gives up some waiting time to get a better response time and fairness.
7. **What is a multilevel feedback queue?** Several queues with different priorities. A process that uses its full quantum moves down, so short, interactive jobs stay at the top.

**About teaching**

8. **How do you prevent mistakes in the chart?** Write the line of waiting processes beside every step. Most errors come from forgetting who is next.

**Common mistake:** giving a process its full quantum when it needs less. P3 needs 1, so it uses 1, and the next process starts immediately.

Full lesson: [CPU Scheduling](/operating-systems/cpu-scheduling/)

</details>

## 6. Race condition and critical section

**In one sentence:** A race condition happens when two threads change the same data at the same time, and the result depends on who is faster.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Race condition and critical section</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | You and your brother share a bank account with 1000 taka. You both withdraw 500 at the same second. What should remain? | 1000. Pause for an answer. |
| 2. Problem | Zero. But look: both read 1000, both calculate 500, both write 500. The bank loses 500. | The steps, side by side |
| 3. Define | This is a race condition. The result depends on the timing. | result depends on timing |
| 4. Name | The part of the code that touches the shared data is the critical section. | Box around: read, change, write |
| 5. Fix | Only one may enter at a time. We lock the door, work, and unlock. This is mutual exclusion. | lock → work → unlock |
| 6. Check | Why does such a bug often not appear in testing? | Take answers. It needs exact timing, so it happens only sometimes. |

### Your whiteboard

```text
balance = 1000

time   You                     Brother
1      read 1000
2                              read 1000
3      1000 − 500 = 500
4                              1000 − 500 = 500
5      write 500
6                              write 500

result: 500        correct result: 0
```

```c
pthread_mutex_lock(&m);          // wait here if it is locked

balance = balance - 500;         // critical section

pthread_mutex_unlock(&m);        // let the next one in
```

### Follow-up questions

**The basics**

1. **What is a critical section?** The part of a program that uses shared data, and that only one thread should run at a time.
2. **What is mutual exclusion?** If one thread is in its critical section, no other may be in theirs.
3. **What three conditions must a good solution meet?** Mutual exclusion, progress (someone who wants to enter can, if it is free), and bounded waiting (nobody waits for ever).
4. **What is a mutex?** A lock that one thread takes and the same thread releases.

**Going deeper**

5. **Is `balance = balance − 500` one step?** No. The machine reads, subtracts and writes. Another thread can come in between.
6. **What is a spinlock, and when is it good?** A lock where the waiting thread keeps checking in a loop. It is good for very short waits on several cores, and otherwise it wastes CPU time.
7. **What is an atomic operation?** One that cannot be interrupted halfway. The hardware offers such instructions, for example compare-and-swap, and locks are built with them.

**About teaching**

8. **How would you show it live?** Two students read a number from the board, add 1 in their heads, and write the answer together. The board shows one increase, not two.

**Common mistake:** locking only the write and not the read. The whole read–change–write must be protected.

Full lesson: [Synchronization](/operating-systems/synchronization/)

</details>

## 7. Semaphores: producer and consumer

**In one sentence:** A semaphore is a counter that makes threads wait when nothing is available.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Semaphores: producer and consumer</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | A car park has 3 places. A display shows how many are free. What happens when it shows 0? | 3. Pause for an answer. |
| 2. Define | You wait. When a car leaves, the number goes up and you enter. A semaphore is this display. | wait: −1, signal: +1 |
| 3. Problem | A baker puts bread on a shelf with 3 places. A customer takes it. What can go wrong? | shelf full, shelf empty |
| 4. Solve | empty counts the free places, and full counts the breads. The baker waits for an empty place, the customer waits for bread. | empty = 3, full = 0 |
| 5. Lock | And only one may touch the shelf at a time, so we add a mutex. | mutex = 1 |
| 6. Check | At the start, full is 0. What happens if the customer comes first? | Take answers. They wait until the baker puts one bread. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 120" role="img" aria-labelledby="demo-pc-t"><title id="demo-pc-t">The baker puts bread on a shelf with three places and the customer takes it.</title><defs><marker id="ah-demo-pc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-pc-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-pc-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="130" y1="55" x2="197" y2="55" marker-end="url(#ah-demo-pc)"/><line class="dg-line" x1="362" y1="55" x2="428" y2="55" marker-end="url(#ah-demo-pc)"/><rect class="dg-cell-a" x="10" y="30" width="120" height="50" rx="5"/><text class="dg-t-a" x="70" y="55" text-anchor="middle">Baker</text><rect class="dg-cell-c" x="430" y="30" width="120" height="50" rx="5"/><text class="dg-t-c" x="490" y="55" text-anchor="middle">Customer</text><rect class="dg-cell-b" x="200" y="32" width="54" height="46" rx="4"/><text class="dg-t-b" x="227" y="55" text-anchor="middle" style="font-size:13px">bread</text><rect class="dg-cell-b" x="254" y="32" width="54" height="46" rx="4"/><text class="dg-t-b" x="281" y="55" text-anchor="middle" style="font-size:13px">bread</text><rect class="dg-cell-dim" x="308" y="32" width="54" height="46" rx="4"/><text class="dg-t-muted" x="164" y="42" text-anchor="middle">put</text><text class="dg-t-muted" x="395" y="42" text-anchor="middle">take</text><text class="dg-t-strong" x="281" y="100" text-anchor="middle" style="font-size:14px">full = 2, empty = 1</text></svg><figcaption>The baker sleeps when empty is 0. The customer sleeps when full is 0.</figcaption></figure>

```text
empty = 3     free places
full  = 0     breads on the shelf
mutex = 1     only one at the shelf

PRODUCER (baker)             CONSUMER (customer)
wait(empty)                  wait(full)
wait(mutex)                  wait(mutex)
   put one bread                take one bread
signal(mutex)                signal(mutex)
signal(full)                 signal(empty)

wait(S):    if S is 0, sleep;  otherwise S = S − 1
signal(S):  wake a sleeper, or S = S + 1
```

### Follow-up questions

**The basics**

1. **What are the two operations of a semaphore?** `wait`, also called P, and `signal`, also called V. Both must be atomic.
2. **What is the difference between a binary and a counting semaphore?** A binary one is only 0 or 1, and works like a lock. A counting one can be any number, for several identical resources.
3. **What is the difference between a mutex and a semaphore?** A mutex has an owner: the thread that locks it must unlock it. A semaphore has no owner, so one thread can wait and another can signal.
4. **What does the full semaphore do in this problem?** It counts the items, so the consumer sleeps when there is nothing to take.

**Going deeper**

5. **What if the producer calls `wait(mutex)` before `wait(empty)`?** Deadlock, when the shelf is full. The producer holds the mutex and sleeps, and the consumer needs the mutex to take something.
6. **Where does this problem appear in real systems?** Print queues, keyboard buffers, video streaming, and pipes between programs.
7. **What is a monitor?** A higher-level tool, where the language does the locking. `synchronized` in Java works in this way.

**About teaching**

8. **How would you act it out?** Three chairs are the shelf and books are the bread. One student brings, one takes, and both must stop when the counter says so.

**Common mistake:** swapping the order of the two waits. Always wait for the place or the item first, then for the mutex.

Full lesson: [Synchronization](/operating-systems/synchronization/)

</details>

## 8. Deadlock

**In one sentence:** A deadlock is when processes wait for each other in a circle, so none of them can ever continue.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Deadlock</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | I have the marker and need the duster. You have the duster and need the marker. Neither of us lets go. What happens? | Title. Pause for an answer. |
| 2. Define | We both wait forever. When processes do this, it is called a deadlock. | The one-sentence definition |
| 3. Draw | P1 holds R1 and wants R2. P2 holds R2 and wants R1. Follow the arrows: they form a circle. | The diagram, one arrow at a time |
| 4. Explain | Four conditions must all be true at the same time. | The four conditions |
| 5. Solve | Break any one and deadlock cannot happen. For example, if everyone must take R1 before R2, no circle can form. | Cross out "Circular wait" |
| 6. Check | If I put the marker down while I wait for the duster, which condition did I break? | Take answers. Hold and wait. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,515px)" class="dg" viewBox="0 0 460 230" role="img" aria-labelledby="demo-deadlock-t"><title id="demo-deadlock-t">R1 is held by P1, P1 wants R2, R2 is held by P2, and P2 wants R1: a circle.</title><defs><marker id="ah-demo-deadlock" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-deadlock-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-deadlock-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="116" y1="45" x2="349" y2="45" marker-end="url(#ah-demo-deadlock)"/><line class="dg-line-b" x1="382" y1="75" x2="382" y2="157" marker-end="url(#ah-demo-deadlock-b)"/><line class="dg-line" x1="344" y1="185" x2="111" y2="185" marker-end="url(#ah-demo-deadlock)"/><line class="dg-line-b" x1="78" y1="155" x2="78" y2="73" marker-end="url(#ah-demo-deadlock-b)"/><rect class="dg-cell-b" x="40" y="20" width="76" height="50" rx="5"/><text class="dg-t-b" x="78" y="45" text-anchor="middle">R1</text><rect class="dg-cell-b" x="344" y="160" width="76" height="50" rx="5"/><text class="dg-t-b" x="382" y="185" text-anchor="middle">R2</text><circle class="dg-cell-a" cx="382" cy="45" r="30"/><text class="dg-t-a" x="382" y="45" text-anchor="middle">P1</text><circle class="dg-cell-a" cx="78" cy="185" r="30"/><text class="dg-t-a" x="78" y="185" text-anchor="middle">P2</text><text class="dg-t-muted" x="232" y="30" text-anchor="middle">held by</text><text class="dg-t-muted" x="228" y="200" text-anchor="middle">held by</text><text class="dg-t-b" x="372" y="116" text-anchor="end">wants</text><text class="dg-t-b" x="90" y="114">wants</text></svg><figcaption>Follow the arrows: they form a circle. Nobody can move.</figcaption></figure>

```text
ALL FOUR are needed:

1. Mutual exclusion    only one process can use it at a time
2. Hold and wait       keeps one, waits for another
3. No preemption       cannot be taken away by force
4. Circular wait       P1 waits for P2, P2 waits for P1

FIX: break any one     e.g. always take R1 before R2
```

### Follow-up questions

**The basics**

1. **Does a circle in the diagram always mean deadlock?** Yes, if each resource has only one copy. With several copies, deadlock is possible but not certain.
2. **How is deadlock different from starvation?** In deadlock, the whole group is stuck forever. In starvation, one process keeps waiting while others continue.
3. **What are the ways to handle it?** Prevent it, avoid it, detect it and recover, or ignore it.
4. **Which condition is most practical to break?** Usually circular wait, by making everyone take resources in the same fixed order.

**Going deeper**

5. **How is prevention different from avoidance?** Prevention makes one of the four conditions impossible. Avoidance checks each request and grants it only if the system stays safe.
6. **What does the Banker's algorithm do?** It is an avoidance method. It grants a request only if some order still exists in which every process can finish.
7. **How does a system recover?** It ends one of the processes, or takes a resource back and restarts that process from an earlier point.
8. **Why do many operating systems mostly ignore it?** Deadlocks between ordinary programs are rare, and checking every request would be slow.

**About teaching**

9. **How would you make this stick?** Have two students act out the marker and duster, then ask the class how to free them. Each answer usually matches one of the four conditions.

**Common mistake:** saying an unsafe state **is** a deadlock. Unsafe only means a deadlock could happen.

Full lesson: [Deadlocks](/operating-systems/deadlocks/)

</details>

## 9. Paging

**In one sentence:** Paging cuts a program into equal pages and memory into equal frames, so the pages can be placed anywhere that is free.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Paging</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | Ten friends go to the cinema. There are ten free seats, but not together. Can they still watch the film? | Title. Pause for an answer. |
| 2. Define | Yes, if they agree to sit apart. Paging does this with a program: cut it into pieces and put them wherever there is space. | page = piece of program, frame = place in memory |
| 3. Show | Page 0 is in frame 5, and page 1 is in frame 2. How do we find them again? We keep a list: the page table. | The page table |
| 4. Translate | Pages have 100 bytes here. Address 130 is page 1, position 30. Page 1 is in frame 2. So the real address is 230. | 130 → page 1, offset 30 → 230 |
| 5. Explain | So memory has no useless gaps between programs. | no external fragmentation |
| 6. Check | Where is address 45? | Take answers. Page 0, offset 45, frame 5: 545. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 235" role="img" aria-labelledby="demo-paging-t"><title id="demo-paging-t">Pages 0, 1, 2 are mapped by the page table to frames 5, 2, 7.</title><defs><marker id="ah-demo-paging" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-paging-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-paging-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="115" y1="80" x2="208" y2="80" marker-end="url(#ah-demo-paging)"/><line class="dg-line-b" x1="115" y1="126" x2="208" y2="126" marker-end="url(#ah-demo-paging-b)"/><line class="dg-line" x1="115" y1="172" x2="208" y2="172" marker-end="url(#ah-demo-paging)"/><line class="dg-line" x1="310" y1="80" x2="428" y2="158" marker-end="url(#ah-demo-paging)"/><line class="dg-line-b" x1="310" y1="126" x2="428" y2="71" marker-end="url(#ah-demo-paging-b)"/><line class="dg-line" x1="310" y1="172" x2="428" y2="216" marker-end="url(#ah-demo-paging)"/><text class="dg-t-strong" x="65" y="14" text-anchor="middle">program</text><text class="dg-t-strong" x="260" y="14" text-anchor="middle">page table</text><text class="dg-t-strong" x="480" y="14" text-anchor="middle">memory</text><rect class="dg-cell-a" x="15" y="60" width="100" height="40" rx="5"/><text class="dg-t-a" x="65" y="80" text-anchor="middle">page 0</text><rect class="dg-cell" x="210" y="60" width="100" height="40" rx="5"/><text x="260" y="80" text-anchor="middle">0  →  5</text><rect class="dg-cell-b" x="15" y="106" width="100" height="40" rx="5"/><text class="dg-t-b" x="65" y="126" text-anchor="middle">page 1</text><rect class="dg-cell-b" x="210" y="106" width="100" height="40" rx="5"/><text class="dg-t-b" x="260" y="126" text-anchor="middle">1  →  2</text><rect class="dg-cell-a" x="15" y="152" width="100" height="40" rx="5"/><text class="dg-t-a" x="65" y="172" text-anchor="middle">page 2</text><rect class="dg-cell" x="210" y="152" width="100" height="40" rx="5"/><text x="260" y="172" text-anchor="middle">2  →  7</text><rect class="dg-cell-dim" x="430" y="28" width="100" height="27" rx="2"/><text class="dg-t-muted" x="545" y="42" text-anchor="middle">1</text><rect class="dg-cell-b" x="430" y="57" width="100" height="27" rx="2"/><text class="dg-t-b" x="480" y="70.5" text-anchor="middle" style="font-size:13px">page 1</text><text class="dg-t-muted" x="545" y="71" text-anchor="middle">2</text><rect class="dg-cell-dim" x="430" y="86" width="100" height="27" rx="2"/><text class="dg-t-muted" x="545" y="100" text-anchor="middle">3</text><rect class="dg-cell-dim" x="430" y="115" width="100" height="27" rx="2"/><text class="dg-t-muted" x="545" y="129" text-anchor="middle">4</text><rect class="dg-cell-a" x="430" y="144" width="100" height="27" rx="2"/><text class="dg-t-a" x="480" y="157.5" text-anchor="middle" style="font-size:13px">page 0</text><text class="dg-t-muted" x="545" y="158" text-anchor="middle">5</text><rect class="dg-cell-dim" x="430" y="173" width="100" height="27" rx="2"/><text class="dg-t-muted" x="545" y="187" text-anchor="middle">6</text><rect class="dg-cell-a" x="430" y="202" width="100" height="27" rx="2"/><text class="dg-t-a" x="480" y="215.5" text-anchor="middle" style="font-size:13px">page 2</text><text class="dg-t-muted" x="545" y="216" text-anchor="middle">7</text></svg><figcaption>The pages sit in any free frame. The page table remembers where. Amber is page 1, used in the example.</figcaption></figure>

```text
page size = 100 bytes (simple numbers for the example)

logical address 130
    page   = 130 / 100 = 1        which piece
    offset = 130 % 100 = 30       how far inside

page table:   0 → 5     1 → 2     2 → 7

physical = frame × size + offset
         = 2 × 100 + 30 = 230
```

### Follow-up questions

**The basics**

1. **What is the difference between a page and a frame?** A page is a piece of the program. A frame is a place of the same size in physical memory.
2. **What is a page table?** The list that says in which frame each page is. Every process has its own.
3. **What is the difference between internal and external fragmentation?** Internal: wasted space inside a given block. External: free space in many small pieces between blocks. Paging has only internal, in the last page.
4. **Why are page sizes powers of 2?** Then the address splits into page number and offset just by taking groups of bits, with no division.

**Going deeper**

5. **What is a TLB?** A small, fast cache of recent page table entries. Without it, every memory access would need an extra access to the page table.
6. **A 32-bit address and 4 KB pages: how many pages are there?** The offset needs 12 bits, because 4 KB = 2¹². So 20 bits remain: 2²⁰ pages, about a million.
7. **What is the difference between paging and segmentation?** Pages have a fixed size and no meaning for the programmer. Segments have different sizes and a meaning, such as code, stack or data.

**About teaching**

8. **How would you start gently?** With page size 100, as here. Students can do it in their heads, and then you move to powers of 2.

**Common mistake:** changing the offset in the translation. Only the page number is replaced, and the offset stays the same.

Full lesson: [Memory Management](/operating-systems/memory-management/)

</details>

## 10. Virtual memory and page faults

**In one sentence:** Virtual memory keeps only the needed pages in RAM and the rest on disk, so programs can be larger than the RAM.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Virtual memory and page faults</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | Your desk is small, but you have 50 books. How do you study? | Title. Pause for an answer. |
| 2. Define | You keep two books on the desk and the rest on the shelf. The desk is RAM, and the shelf is the disk. | desk = RAM, shelf = disk |
| 3. Fault | You need a book that is not on the desk. You stop, get it, and continue. This is a page fault. | page fault = page is not in RAM |
| 4. Steps | The program stops, the OS finds the page on the disk, puts it in a free frame, updates the table, and the instruction starts again. | The five steps |
| 5. Cost | It is slow. RAM takes around 100 nanoseconds. A disk may take milliseconds. | RAM ~100 ns, hard disk ~ms |
| 6. Check | The desk is full. What do you do? | Take answers. Put one book back. Choosing which one is called page replacement. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,650px)" class="dg" viewBox="0 0 580 190" role="img" aria-labelledby="demo-fault-t"><title id="demo-fault-t">Program, operating system, disk, RAM: the steps of a page fault.</title><defs><marker id="ah-demo-fault" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-fault-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-fault-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="130" y1="43" x2="228" y2="43" marker-end="url(#ah-demo-fault)"/><line class="dg-line" x1="350" y1="43" x2="448" y2="43" marker-end="url(#ah-demo-fault)"/><path class="dg-line" d="M510,66 V153 H352" marker-end="url(#ah-demo-fault)"/><path class="dg-line" d="M230,153 H70 V68" marker-end="url(#ah-demo-fault)"/><rect class="dg-cell-a" x="10" y="20" width="120" height="46" rx="5"/><text class="dg-t-a" x="70" y="43" text-anchor="middle">Program</text><rect class="dg-cell-b" x="230" y="20" width="120" height="46" rx="5"/><text class="dg-t-b" x="290" y="43" text-anchor="middle">OS</text><rect class="dg-cell" x="450" y="20" width="120" height="46" rx="5"/><text x="510" y="43" text-anchor="middle">Disk</text><rect class="dg-cell-c" x="230" y="130" width="120" height="46" rx="5"/><text class="dg-t-c" x="290" y="153" text-anchor="middle">RAM</text><text class="dg-t-muted" x="179" y="29" text-anchor="middle">① ② fault</text><text class="dg-t-muted" x="399" y="29" text-anchor="middle">③ find</text><text class="dg-t-muted" x="430" y="140" text-anchor="middle">④ load the page</text><text class="dg-t-muted" x="150" y="140" text-anchor="middle">⑤ continue</text></svg><figcaption>The numbers match the five steps below.</figcaption></figure>

```text
PAGE FAULT, step by step

1. the program uses a page that is not in RAM
2. the hardware stops it and calls the OS
3. the OS finds the page on the disk
4. it loads the page into a free frame
5. it updates the page table, and the program continues
```

### Follow-up questions

**The basics**

1. **What are the advantages of virtual memory?** Programs can be larger than RAM, more programs can run together, and starting is faster because not everything is loaded.
2. **Is a page fault an error?** Normally no. The OS handles it and the program continues. It is an error only if the address is not valid.
3. **What is demand paging?** A page is loaded only when it is used for the first time.
4. **What is swap space?** The area on the disk where pages are kept when they are not in RAM.

**Going deeper**

5. **What is thrashing?** The system spends more time moving pages than doing work, because processes have too few frames.
6. **How do you stop thrashing?** Give processes enough frames for the pages they are using, called the working set, or run fewer processes. Adding RAM also helps.
7. **What is a dirty bit?** A mark that says a page has been changed. If it is set, the page must be written to disk before it is removed.
8. **Why does virtual memory work well in practice?** Because of locality: programs use the same few pages again and again for a while.

**About teaching**

9. **How would you demonstrate it?** Put two books on the table and five on a shelf. Ask for books by name, and the class counts the "faults".

**Common mistake:** confusing virtual memory with cache. Cache makes RAM access faster, and virtual memory makes memory appear larger.

Full lesson: [Virtual Memory](/operating-systems/virtual-memory/)

</details>

## 11. Page replacement: FIFO and LRU

**In one sentence:** When memory is full, a page replacement algorithm chooses which page to remove.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Page replacement: FIFO and LRU</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | Your bag holds three books, and you need a fourth. Which one do you take out? | Title. Pause for an answer. |
| 2. Define | The oldest one? That is FIFO. The one you have not used for the longest time? That is LRU. | FIFO: oldest in, LRU: longest unused |
| 3. Start | Three frames. Pages come as 1, 2, 3, 1, 4, 1. The first three are faults, because memory is empty. | The first three columns |
| 4. Hit | Now 1 again. It is there, so it is a hit. | Hit ✓ |
| 5. Decide | Now 4. FIFO removes 1, because it came first. LRU removes 2, because 1 was used just now. | Show both tables |
| 6. Check | Next comes 1 again. Who was right? | Take answers. LRU has it. FIFO has just removed it, so it is a fault. |

### Your whiteboard

```text
pages           1    2    3    1    4    1

FIFO            1    1    1    1    4    4
                     2    2    2    2    1
                          3    3    3    3
                F    F    F    hit  F    F       5 faults

LRU             1    1    1    1    1    1
                     2    2    2    4    4
                          3    3    3    3
                F    F    F    hit  F    hit     4 faults
```

### Follow-up questions

**The basics**

1. **What is the difference between FIFO and LRU?** FIFO removes the page that came in first. LRU removes the one that has not been used for the longest time.
2. **What is the optimal algorithm?** Remove the page that will not be needed for the longest time in the future. It gives the fewest faults.
3. **Why can't we use the optimal one in practice?** We do not know the future. It is used only to compare other algorithms.
4. **Why is LRU usually better than FIFO?** Pages used recently are likely to be used again soon. FIFO ignores how a page is used.

**Going deeper**

5. **What is Belady's anomaly?** In FIFO, more frames can sometimes cause more faults. LRU and optimal never have this problem.
6. **How is LRU made in practice?** Exact LRU is too costly, so systems approximate it. The clock algorithm gives each page a reference bit and a second chance.
7. **Does a changed page cost more to remove?** Yes. It must first be written to the disk. So systems prefer to remove a page that has not been changed.

**About teaching**

8. **How would you prevent mistakes?** Draw one column for each page request, and write F or hit below it. Count the F's at the end.

**Common mistake:** in FIFO, moving a page to the back when it is used again. A hit changes nothing in FIFO.

Full lesson: [Virtual Memory](/operating-systems/virtual-memory/)

</details>

## 12. Disk scheduling

**In one sentence:** Disk scheduling chooses the order of requests so that the head of a hard disk moves as little as possible.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Disk scheduling</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | A lift is on floor 5. People press 9, 1, 8 and 2. Does it go in that order? | 5: 9, 1, 8, 2. Pause for an answer. |
| 2. Define | No, that would waste time. A hard disk has a head that moves over tracks, and it has the same problem. | head at 50, requests 90, 10, 80, 20 |
| 3. FCFS | In order of arrival: 40, then 80, 70 and 60. Total 250. | The zigzag |
| 4. SSTF | Always the nearest: from 50 to 20, 10, 80, 90. That is 30, 10, 70, 10. Total 120. | The second path |
| 5. SCAN | Or move like a lift: go one way and serve everybody, then turn back. | SCAN = elevator |
| 6. Check | What is the risk of always taking the nearest? | Take answers. A far request may wait for ever: starvation. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 250" role="img" aria-labelledby="demo-disk-t"><title id="demo-disk-t">Head paths from 50: FCFS zigzags for 250 tracks, SSTF moves 120.</title><defs><marker id="ah-demo-disk" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-disk-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-disk-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="30" y1="24" x2="30" y2="222" stroke-dasharray="5 4"/><line class="dg-line" x1="80" y1="24" x2="80" y2="222" stroke-dasharray="5 4"/><line class="dg-line" x1="130" y1="24" x2="130" y2="222" stroke-dasharray="5 4"/><line class="dg-line" x1="180" y1="24" x2="180" y2="222" stroke-dasharray="5 4"/><line class="dg-line" x1="230" y1="24" x2="230" y2="222" stroke-dasharray="5 4"/><line class="dg-line" x1="280" y1="24" x2="280" y2="222" stroke-dasharray="5 4"/><line class="dg-line" x1="330" y1="24" x2="330" y2="222" stroke-dasharray="5 4"/><line class="dg-line" x1="380" y1="24" x2="380" y2="222" stroke-dasharray="5 4"/><line class="dg-line" x1="430" y1="24" x2="430" y2="222" stroke-dasharray="5 4"/><line class="dg-line" x1="480" y1="24" x2="480" y2="222" stroke-dasharray="5 4"/><line class="dg-line" x1="530" y1="24" x2="530" y2="222" stroke-dasharray="5 4"/><line class="dg-line-b" x1="280" y1="34" x2="480" y2="79"/><line class="dg-line-b" x1="480" y1="79" x2="80" y2="124"/><line class="dg-line-b" x1="80" y1="124" x2="430" y2="169"/><line class="dg-line-b" x1="430" y1="169" x2="130" y2="214"/><line class="dg-line-a" x1="280" y1="34" x2="130" y2="79"/><line class="dg-line-a" x1="130" y1="79" x2="80" y2="124"/><line class="dg-line-a" x1="80" y1="124" x2="430" y2="169"/><line class="dg-line-a" x1="430" y1="169" x2="480" y2="214"/><text class="dg-t-muted" x="30" y="14" text-anchor="middle">0</text><text class="dg-t-muted" x="80" y="14" text-anchor="middle">10</text><text class="dg-t-muted" x="130" y="14" text-anchor="middle">20</text><text class="dg-t-muted" x="180" y="14" text-anchor="middle">30</text><text class="dg-t-muted" x="230" y="14" text-anchor="middle">40</text><text class="dg-t-muted" x="280" y="14" text-anchor="middle">50</text><text class="dg-t-muted" x="330" y="14" text-anchor="middle">60</text><text class="dg-t-muted" x="380" y="14" text-anchor="middle">70</text><text class="dg-t-muted" x="430" y="14" text-anchor="middle">80</text><text class="dg-t-muted" x="480" y="14" text-anchor="middle">90</text><text class="dg-t-muted" x="530" y="14" text-anchor="middle">100</text><circle class="dg-head-b" cx="280" cy="34" r="4.5"/><circle class="dg-head-b" cx="480" cy="79" r="4.5"/><circle class="dg-head-b" cx="80" cy="124" r="4.5"/><circle class="dg-head-b" cx="430" cy="169" r="4.5"/><circle class="dg-head-b" cx="130" cy="214" r="4.5"/><circle class="dg-head-a" cx="280" cy="34" r="4.5"/><circle class="dg-head-a" cx="130" cy="79" r="4.5"/><circle class="dg-head-a" cx="80" cy="124" r="4.5"/><circle class="dg-head-a" cx="430" cy="169" r="4.5"/><circle class="dg-head-a" cx="480" cy="214" r="4.5"/></svg><ul class="dg-legend"><li><span class="dg-swatch b"></span>FCFS: 250</li><li><span class="dg-swatch a"></span>SSTF: 120</li></ul><figcaption>Time runs downwards. A shorter line means less movement.</figcaption></figure>

```text
head at 50      requests: 90, 10, 80, 20

FCFS   50 → 90 → 10 → 80 → 20
       40 + 80 + 70 + 60 = 250

SSTF   50 → 20 → 10 → 80 → 90
       30 + 10 + 70 + 10 = 120

LOOK   50 → 80 → 90 → 20 → 10        (up first)
       30 + 10 + 70 + 10 = 120
```

### Follow-up questions

**The basics**

1. **What is seek time?** The time the head needs to move to the right track. It is often the largest part of a hard disk access.
2. **What is the difference between SCAN and LOOK?** SCAN goes to the end of the disk before turning. LOOK turns at the last request.
3. **What is C-SCAN?** It serves requests in one direction only, then jumps back to the start. The waiting time is more equal.
4. **What three parts make up the access time?** Seek time, rotational delay and transfer time.

**Going deeper**

5. **At 50, the distance to 20 and to 80 is the same. What does SSTF do?** It may choose either. You must state your rule. Here I took the lower one.
6. **Do SSDs need disk scheduling?** Not for head movement, because there is no moving head. The system may still merge and order requests for other reasons.
7. **Which one suits a busy disk?** SCAN or C-SCAN, because they move efficiently and nobody starves.

**About teaching**

8. **How would you draw it?** A number line at the top, with the path of the head going down like a zigzag. The longer the line, the worse the method.

**Common mistake:** adding the track numbers. Add the **distances** between them.

Full lesson: [Disk Scheduling](/operating-systems/disk-scheduling/)

</details>
