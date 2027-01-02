---
title: "Software Engineering: demo class prep"
description: "Demo classes and follow-up questions for Software Engineering."
sidebar:
  label: "Software Engineering"
  order: 7
tableOfContents:
  maxHeadingLevel: 2
---

11 topics you could be asked to teach, with the basics first. Open a topic to see a short class, what to put on the whiteboard, and follow-up questions with answers.

To practise, read the steps once, close the page, and teach the topic aloud. [How to run the session](/demo-class/)

## 1. Software development life cycle (SDLC)

**In one sentence:** The SDLC is the set of stages a software project goes through, from the first idea until it is no longer used.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Software development life cycle (SDLC)</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | You want to build a house. Do you start by buying bricks? | Title. Pause for an answer. |
| 2. Define | No. First you ask what is needed, then draw a plan, then build, then check. Software has the same stages. | The stages in a circle |
| 3. Example | Take a library app. Requirements: what should it do? Borrow, return, search. | 1. Requirements |
| 4. Continue | Design: the screens and the tables. Coding: write it. Testing: does return work if the book is late? | 2. Design, 3. Code, 4. Test |
| 5. Finish | Then we give it to the users, and keep fixing and improving it. That last stage is usually the longest. | 5. Deploy, 6. Maintain |
| 6. Check | In which stage is a mistake cheapest to fix? | Take answers. Requirements. Later, more work has to be redone. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 190" role="img" aria-labelledby="demo-sdlc-t"><title id="demo-sdlc-t">Six stages in a loop: requirements, design, coding, testing, deployment, maintenance.</title><defs><marker id="ah-demo-sdlc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-sdlc-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-sdlc-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="160" y1="38" x2="203" y2="38" marker-end="url(#ah-demo-sdlc)"/><line class="dg-line" x1="205" y1="148" x2="162" y2="148" marker-end="url(#ah-demo-sdlc)"/><line class="dg-line" x1="355" y1="38" x2="398" y2="38" marker-end="url(#ah-demo-sdlc)"/><line class="dg-line" x1="400" y1="148" x2="357" y2="148" marker-end="url(#ah-demo-sdlc)"/><line class="dg-line" x1="475" y1="61" x2="475" y2="123" marker-end="url(#ah-demo-sdlc)"/><line class="dg-line" x1="85" y1="125" x2="85" y2="63" marker-end="url(#ah-demo-sdlc)"/><rect class="dg-cell-a" x="10" y="15" width="150" height="46" rx="5"/><text class="dg-t-a" x="85" y="38" text-anchor="middle" style="font-size:14px">1 Requirements</text><rect class="dg-cell-a" x="205" y="15" width="150" height="46" rx="5"/><text class="dg-t-a" x="280" y="38" text-anchor="middle" style="font-size:14px">2 Design</text><rect class="dg-cell-a" x="400" y="15" width="150" height="46" rx="5"/><text class="dg-t-a" x="475" y="38" text-anchor="middle" style="font-size:14px">3 Coding</text><rect class="dg-cell-a" x="400" y="125" width="150" height="46" rx="5"/><text class="dg-t-a" x="475" y="148" text-anchor="middle" style="font-size:14px">4 Testing</text><rect class="dg-cell-a" x="205" y="125" width="150" height="46" rx="5"/><text class="dg-t-a" x="280" y="148" text-anchor="middle" style="font-size:14px">5 Deployment</text><rect class="dg-cell-c" x="10" y="125" width="150" height="46" rx="5"/><text class="dg-t-c" x="85" y="148" text-anchor="middle" style="font-size:14px">6 Maintenance</text><text class="dg-t-muted" x="97" y="94">new needs</text></svg><figcaption>The stages form a cycle, because using the software always brings new needs.</figcaption></figure>

```text
stage            question              library app
1 Requirements   What is needed?       borrow, return, search
2 Design         How will it work?     screens, tables
3 Coding         Build it              write the program
4 Testing        Does it work?         late return, lost book
5 Deployment     Give it to users      install in the library
6 Maintenance    Keep it useful        fix, improve
```

### Follow-up questions

**The basics**

1. **What is software engineering?** Building software in an organised way, so that it is correct, on time, within budget and easy to change.
2. **Why do we need an SDLC?** Without one, projects often finish late, cost too much, or solve the wrong problem. Stages make the work visible and easier to control.
3. **Which stage takes the most effort?** Usually maintenance, because software is used and changed for many years.
4. **What is the difference between a program and software?** A program is the code. Software also includes the documents, settings and data needed to use and maintain it.

**Going deeper**

5. **What is the difference between SDLC and a process model?** The SDLC lists the stages. A process model, such as waterfall or spiral, says in what order and how often you do them.
6. **What is a feasibility study?** A check before starting: can we build it, can we afford it, will people use it, and is it legal?
7. **What is the difference between verification and validation?** Verification: are we building the product right? Validation: are we building the right product?

**About teaching**

8. **How would you make this practical?** Let groups plan a small app for the campus. Each group presents one stage.

**Common mistake:** thinking the work ends at deployment. Maintenance is part of the life cycle.

Full lesson: [Process Models](/software-engineering/process-models/)

</details>

## 2. Waterfall model

**In one sentence:** In the waterfall model, each stage is finished before the next one begins, and you do not normally go back.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Waterfall model</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | Water falls down a waterfall. Can it climb back up? | Title. Pause for an answer. |
| 2. Define | No, and this model works the same way. Finish one stage, then go to the next. | Steps going down |
| 3. Show | Requirements, design, coding, testing, maintenance. Each stage ends with a document. | The five steps |
| 4. Good | It is simple and easy to manage. It suits work where the requirements are clear and will not change. | ✓ simple, clear, documented |
| 5. Problem | But the customer sees the product only at the end. If we misunderstood, we learn it very late. | ✗ late feedback, hard to change |
| 6. Check | A start-up is testing a new idea. Is waterfall a good choice? | Take answers. No, because the requirements will change. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 260" role="img" aria-labelledby="demo-waterfall-t"><title id="demo-waterfall-t">Five steps going down: requirements, design, coding, testing, maintenance.</title><defs><marker id="ah-demo-waterfall" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-waterfall-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-waterfall-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><path class="dg-line" d="M144,27 H178 V56" marker-end="url(#ah-demo-waterfall)"/><path class="dg-line" d="M246,77 H280 V106" marker-end="url(#ah-demo-waterfall)"/><path class="dg-line" d="M348,127 H382 V156" marker-end="url(#ah-demo-waterfall)"/><path class="dg-line" d="M450,177 H484 V206" marker-end="url(#ah-demo-waterfall)"/><rect class="dg-cell-a" x="8" y="8" width="136" height="38" rx="5"/><text class="dg-t-a" x="76" y="27" text-anchor="middle" style="font-size:14px">Requirements</text><rect class="dg-cell-a" x="110" y="58" width="136" height="38" rx="5"/><text class="dg-t-a" x="178" y="77" text-anchor="middle" style="font-size:14px">Design</text><rect class="dg-cell-a" x="212" y="108" width="136" height="38" rx="5"/><text class="dg-t-a" x="280" y="127" text-anchor="middle" style="font-size:14px">Coding</text><rect class="dg-cell-a" x="314" y="158" width="136" height="38" rx="5"/><text class="dg-t-a" x="382" y="177" text-anchor="middle" style="font-size:14px">Testing</text><rect class="dg-cell-a" x="416" y="208" width="136" height="38" rx="5"/><text class="dg-t-a" x="484" y="227" text-anchor="middle" style="font-size:14px">Maintenance</text></svg><figcaption>Each step begins only after the one above it is finished.</figcaption></figure>

```text
USE IT WHEN                     AVOID IT WHEN
requirements are clear          requirements may change
technology is well known        the idea is new
rules demand documents          the customer wants to
                                see it early
```

### Follow-up questions

**The basics**

1. **What are the advantages of waterfall?** It is easy to understand, has clear stages and good documents, and progress is easy to measure.
2. **What are its disadvantages?** Changes are hard and costly, working software comes late, and mistakes in requirements are found at the end.
3. **When would you use it?** For small projects or ones with fixed, well-understood requirements.
4. **How is it different from agile?** Waterfall delivers once at the end. Agile delivers small working parts often and welcomes change.

**Going deeper**

5. **What is the V-model?** A waterfall where every stage has a matching test. For example, requirements are matched with acceptance testing.
6. **What is the spiral model?** A model that repeats in rounds, and each round begins by studying risks. It suits large and risky projects.
7. **What is a prototype?** A quick, rough version shown to users early, to find out what they really want.

**About teaching**

8. **How would you start a discussion?** Ask who has ever had a teacher change an assignment halfway. That is a changing requirement.

**Common mistake:** saying waterfall is useless. It is still a reasonable choice when requirements are stable.

Full lesson: [Process Models](/software-engineering/process-models/)

</details>

## 3. Agile and Scrum

**In one sentence:** Agile builds software in short cycles and gets feedback after each one; Scrum is a popular way to organise this.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Agile and Scrum</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | You cook for a friend. Do you taste the food only at the end, or while cooking? | Title. Pause for an answer. |
| 2. Define | While cooking, so that you can correct it. Agile means: build a little, show it, improve it. | Build → Show → Learn → repeat |
| 3. Scrum | Scrum puts this in fixed periods called sprints, of one month or less. Two weeks is common. | Sprint = 1 to 4 weeks |
| 4. Flow | The product backlog is the list of everything we want. We choose some for the sprint, build them, and show the result. | The flow |
| 5. Daily | Every day the team meets for 15 minutes to check progress and plan the day. | Daily Scrum: 15 minutes |
| 6. Check | The customer wants a change in the middle of the project. Is that a problem? | Take answers. No. It goes into the backlog, and may be chosen for a later sprint. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 130" role="img" aria-labelledby="demo-scrum-t"><title id="demo-scrum-t">Product backlog to sprint backlog to sprint to working product, then feedback.</title><defs><marker id="ah-demo-scrum" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-scrum-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-scrum-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="138" y1="34" x2="164" y2="34" marker-end="url(#ah-demo-scrum)"/><line class="dg-line" x1="296" y1="34" x2="322" y2="34" marker-end="url(#ah-demo-scrum)"/><line class="dg-line" x1="454" y1="34" x2="480" y2="34" marker-end="url(#ah-demo-scrum)"/><path class="dg-line" d="M547,56 V100 H73 V60" marker-end="url(#ah-demo-scrum)"/><rect class="dg-cell-a" x="8" y="12" width="130" height="44" rx="5"/><text class="dg-t-a" x="73" y="34" text-anchor="middle" style="font-size:13.5px">Product backlog</text><rect class="dg-cell-a" x="166" y="12" width="130" height="44" rx="5"/><text class="dg-t-a" x="231" y="34" text-anchor="middle" style="font-size:13.5px">Sprint backlog</text><rect class="dg-cell-b" x="324" y="12" width="130" height="44" rx="5"/><text class="dg-t-b" x="389" y="34" text-anchor="middle" style="font-size:13.5px">Sprint: 1–4 weeks</text><rect class="dg-cell-c" x="482" y="12" width="130" height="44" rx="5"/><text class="dg-t-c" x="547" y="34" text-anchor="middle" style="font-size:13.5px">Working product</text><text class="dg-t-muted" x="310" y="115" text-anchor="middle">feedback goes back into the backlog</text></svg><figcaption>One sprint. Then the cycle starts again with what the team has learned.</figcaption></figure>

```text
WHO     Product Owner    decides what is most important
        Scrum Master     helps the team work well
        Developers       build the product

WHEN    Sprint planning  choose the work
        Daily Scrum      15 minutes every day
        Sprint review    show it to the customer
        Retrospective    how can we work better?
```

### Follow-up questions

**The basics**

1. **What are the four values of agile?** People over processes, working software over heavy documents, working with the customer over contract negotiation, and responding to change over following a plan.
2. **What is a sprint?** A fixed period of one month or less, in which the team builds a finished, usable part of the product.
3. **What is the difference between agile and Scrum?** Agile is a set of values. Scrum is one framework that follows them. Kanban and XP are others.
4. **What does the Product Owner do?** Keeps the product backlog in order, so that the most valuable work is done first.

**Going deeper**

5. **What is a user story?** A short need written from the user's side: "As a student, I want to search for books, so that I can find them quickly."
6. **What is velocity?** The amount of work a team finishes in a sprint, often in story points. It helps to plan the next sprint.
7. **When is agile a poor fit?** When requirements are fixed by contract or law, when the customer is not available, or when safety needs full documents first.

**About teaching**

8. **How would you let students experience it?** Run a 10-minute sprint. Groups draw a poster, show it, get feedback, and improve it in a second sprint.

**Common mistake:** saying agile means no planning and no documents. It plans all the time, in smaller steps.

Full lesson: [Agile](/software-engineering/agile/)

</details>

## 4. Functional and non-functional requirements

**In one sentence:** A functional requirement says what the system must do; a non-functional requirement says how well it must do it.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Functional and non-functional requirements</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | An ATM gives you money, but it takes ten minutes. Does it work? | Title. Pause for an answer. |
| 2. Define | It does its job, but not well enough. So we need two kinds of requirements: what it does, and how well. | WHAT, HOW WELL |
| 3. Functional | The system lets the user withdraw money. The system prints a receipt. These are actions. | Under WHAT |
| 4. Non-functional | It answers within 3 seconds. It is available 24 hours a day. The PIN is encrypted. | Under HOW WELL |
| 5. Improve | "The system should be fast" is a bad requirement. Nobody can test it. Give a number. | fast ✗, under 3 seconds ✓ |
| 6. Check | "Only the account owner can see the balance." Which kind is it? | Take answers. Discuss it: the security goal is non-functional, and the login that supports it is functional. |

### Your whiteboard

```text
ATM
FUNCTIONAL (what it does)     NON-FUNCTIONAL (how well)
withdraw cash                 answers within 3 seconds
show the balance              available 99.9% of the time
print a receipt               PIN is always encrypted
change the PIN                usable by a first-time user

✗ "The system should be fast."
✓ "95% of withdrawals finish within 30 seconds."
```

### Follow-up questions

**The basics**

1. **Give two examples of each for a university website.** Functional: register for courses, view results. Non-functional: load within 2 seconds, and support 5,000 users at the same time.
2. **What is an SRS?** The Software Requirements Specification: the document that lists what the system must do. The customer and the developers agree on it.
3. **How do you collect requirements?** Interviews, questionnaires, watching users at work, workshops, and prototypes.
4. **What makes a good requirement?** It is clear, complete, consistent, possible and testable.

**Going deeper**

5. **Why are non-functional requirements so important?** A system that does everything but is slow or unsafe will not be used. They also shape the whole design, so adding them later is hard.
6. **What is scope creep?** New requirements keep arriving without control, so time and cost grow. A change process prevents this.
7. **What if two users want opposite things?** Find out why each one needs it, set priorities with the person responsible, and record the decision.

**About teaching**

8. **How would you practise this?** Give ten sentences about a familiar app. Students sort them into two columns and rewrite the vague ones with numbers.

**Common mistake:** writing words that cannot be tested, such as "user-friendly", "fast" or "secure".

Full lesson: [Requirements Engineering](/software-engineering/requirements/)

</details>

## 5. Use case diagram

**In one sentence:** A use case diagram shows who uses a system and what they can do with it.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Use case diagram</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | I want to explain an ATM to someone who knows no programming. What should I draw? | Title. Pause for an answer. |
| 2. Define | Not code. Draw who uses it, and what they want to do. | who + what |
| 3. Actors | The customer uses it. That is an actor, drawn as a stick figure. An actor is a role, and it can also be another system. | The actor, outside the box |
| 4. Use cases | Withdraw cash, check balance. Each goal goes in an oval, and the box is the system. | Ovals inside the box |
| 5. Include | Both need a login. We write it once and connect it with «include». | Dashed arrows to Log in |
| 6. Check | Is the bank's server an actor? | Take answers. Yes, if it is outside our system and communicates with it. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 260" role="img" aria-labelledby="demo-usecase-t"><title id="demo-usecase-t">Customer connects to Withdraw cash and Check balance, which both include Log in. Print receipt extends Withdraw cash.</title><defs><marker id="ah-demo-usecase" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-usecase-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-usecase-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell" x="130" y="10" width="460" height="240" rx="10"/><line class="dg-line" x1="74" y1="118" x2="156" y2="93"/><line class="dg-line" x1="74" y1="130" x2="158" y2="183"/><line class="dg-line" x1="312" y1="96" x2="420" y2="133" marker-end="url(#ah-demo-usecase)" stroke-dasharray="5 4"/><line class="dg-line" x1="312" y1="184" x2="420" y2="157" marker-end="url(#ah-demo-usecase)" stroke-dasharray="5 4"/><line class="dg-line" x1="418" y1="60" x2="308" y2="80" marker-end="url(#ah-demo-usecase)" stroke-dasharray="5 4"/><text class="dg-t-strong" x="360" y="28" text-anchor="middle">ATM</text><circle class="dg-outline" cx="50" cy="95" r="13"/><path class="dg-outline" d="M50,108 V145 M28,122 H72 M50,145 L32,172 M50,145 L68,172"/><text class="dg-t-strong" x="50" y="192" text-anchor="middle" style="font-size:14px">Customer</text><ellipse class="dg-cell-a" cx="235" cy="90" rx="78" ry="25"/><text class="dg-t-a" x="235" y="90" text-anchor="middle" style="font-size:14px">Withdraw cash</text><ellipse class="dg-cell-a" cx="235" cy="190" rx="78" ry="25"/><text class="dg-t-a" x="235" y="190" text-anchor="middle" style="font-size:14px">Check balance</text><ellipse class="dg-cell-c" cx="495" cy="145" rx="78" ry="25"/><text class="dg-t-c" x="495" y="145" text-anchor="middle" style="font-size:14px">Log in</text><ellipse class="dg-cell-b" cx="495" cy="55" rx="78" ry="25"/><text class="dg-t-b" x="495" y="55" text-anchor="middle" style="font-size:14px">Print receipt</text><text class="dg-t-muted" x="372" y="128" text-anchor="end" style="font-size:12.5px">«include»</text><text class="dg-t-muted" x="385" y="190" text-anchor="middle" style="font-size:12.5px">«include»</text><text class="dg-t-muted" x="362" y="54" text-anchor="middle" style="font-size:12.5px">«extend»</text></svg><figcaption>Both goals always need a login. A receipt is printed only sometimes.</figcaption></figure>

```text
stick figure     actor: a role outside the system
oval             use case: a goal of the actor
box              the border of the system
«include»        always needed    (withdraw → log in)
«extend»         only sometimes   (print receipt → withdraw)
```

### Follow-up questions

**The basics**

1. **What is an actor?** A person, or another system, that is outside our system and uses it. It is a role, not one particular person.
2. **What is the difference between include and extend?** `«include»` always happens, such as login. `«extend»` happens only sometimes, such as printing a receipt.
3. **Does a use case diagram show the order of steps?** No. It shows only the goals. Use an activity or a sequence diagram for the order.
4. **What is UML?** The Unified Modeling Language: a standard set of diagrams for describing software.

**Going deeper**

5. **In which direction do the arrows go?** For include, from the main use case to the one it needs. For extend, from the optional one to the main one.
6. **Which UML diagrams show structure, and which show behaviour?** Structure: class, component and deployment diagrams. Behaviour: use case, sequence, activity and state diagrams.
7. **What is a use case description?** A text with the steps of one use case: the actor, what must be true first, the main steps, and what happens when something goes wrong.

**About teaching**

8. **How would you teach this?** Choose an app that everybody uses, such as bKash. Ask only two questions: who uses it, and what do they want?

**Common mistake:** drawing buttons or internal steps as use cases. "Click OK" is not a goal, but "Withdraw cash" is.

Full lesson: [UML](/software-engineering/uml/)

</details>

## 6. Class diagram

**In one sentence:** A class diagram shows the classes of a system, what each one contains, and how they are connected.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Class diagram</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | A new programmer joins your team. There are 50 classes. How do you explain them quickly? | Title. Pause for an answer. |
| 2. Define | Draw a map. Each class is a box with three parts: name, data and actions. | A box with three parts |
| 3. Signs | Minus means private, and plus means public. | − private, + public |
| 4. Inheritance | Student is a Person. Draw a line with a hollow triangle towards the parent. | Student ▷ Person |
| 5. Connections | A department has teachers, and they still exist without it: hollow diamond. A house has rooms that do not exist without it: filled diamond. | ◇ aggregation, ◆ composition |
| 6. Check | An order has order lines. If I delete the order, the lines are useless. Which diamond? | Take answers. The filled one: composition. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 250" role="img" aria-labelledby="demo-class-t"><title id="demo-class-t">Student inherits from Person; Department has Teachers; House owns Rooms.</title><defs><marker id="ah-demo-class" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-class-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-class-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><path class="dg-line" d="M105,150 V131.5 H105"/><path class="dg-line" d="M105,113 V131.5"/><line class="dg-line" x1="394" y1="59" x2="490" y2="59"/><line class="dg-line" x1="394" y1="181" x2="490" y2="181"/><rect class="dg-cell" x="10" y="8" width="190" height="92" rx="4"/><rect class="dg-cell-a" x="10" y="8" width="190" height="30" rx="4"/><text class="dg-t-a" x="105" y="23" text-anchor="middle" style="font-size:14px">Person</text><text class="" x="20" y="53.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">− name</text><line class="dg-line" x1="10" y1="69" x2="200" y2="69"/><text class="" x="20" y="84.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">+ getName()</text><rect class="dg-cell" x="10" y="150" width="190" height="92" rx="4"/><rect class="dg-cell-c" x="10" y="150" width="190" height="30" rx="4"/><text class="dg-t-c" x="105" y="165" text-anchor="middle" style="font-size:14px">Student</text><text class="" x="20" y="195.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">− id</text><line class="dg-line" x1="10" y1="211" x2="200" y2="211"/><text class="" x="20" y="226.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">+ enrol()</text><path class="dg-cell" d="M105,100 l-8,13 h16 Z"/><rect class="dg-cell-a" x="250" y="38" width="120" height="42" rx="5"/><text class="dg-t-a" x="310" y="59" text-anchor="middle">Department</text><rect class="dg-cell-c" x="490" y="38" width="120" height="42" rx="5"/><text class="dg-t-c" x="550" y="59" text-anchor="middle">Teacher</text><path class="dg-cell" d="M370,59 l12,-7 l12,7 l-12,7 Z"/><text class="dg-t-strong" x="476" y="47" text-anchor="middle">*</text><text class="dg-t-muted" x="430" y="100" text-anchor="middle">aggregation: can live alone</text><rect class="dg-cell-a" x="250" y="160" width="120" height="42" rx="5"/><text class="dg-t-a" x="310" y="181" text-anchor="middle">House</text><rect class="dg-cell-c" x="490" y="160" width="120" height="42" rx="5"/><text class="dg-t-c" x="550" y="181" text-anchor="middle">Room</text><path class="dg-head" d="M370,181 l12,-7 l12,7 l-12,7 Z"/><text class="dg-t-strong" x="476" y="169" text-anchor="middle">*</text><text class="dg-t-muted" x="430" y="222" text-anchor="middle">composition: dies together</text></svg><figcaption>The hollow triangle touches the parent. The diamond touches the whole, not the part.</figcaption></figure>

```text
association    ─────    knows or uses        Teacher, Course
inheritance    ────▷    is a                 Student, Person
aggregation    ◇────    has, can live alone  Department, Teacher
composition    ◆────    owns, dies together  House, Room

numbers at the ends:   1    0..1    *    1..*
```

### Follow-up questions

**The basics**

1. **What are the three parts of a class box?** The name, the attributes, and the operations (methods).
2. **What is the difference between aggregation and composition?** In aggregation the part can exist without the whole. In composition the part is destroyed with the whole.
3. **What does `1..*` mean?** One or more. `*` means zero or more, and `0..1` means zero or one.
4. **What do `+`, `−` and `#` mean?** Public, private and protected.

**Going deeper**

5. **What is the difference between a class diagram and an ER diagram?** An ER diagram shows only data for a database. A class diagram also shows behaviour, which means methods and inheritance.
6. **What is a dependency?** A weak link, drawn as a dashed arrow, where one class uses another for a short time, for example as a parameter.
7. **How do you show an interface?** A box marked `«interface»`, with a dashed line and a hollow triangle from the class that implements it.

**About teaching**

8. **How would students practise?** Give a short text about a library. Nouns become classes or attributes, and verbs become methods.

**Common mistake:** drawing the inheritance arrow from parent to child. The triangle touches the parent.

Full lesson: [UML](/software-engineering/uml/)

</details>

## 7. Coupling and cohesion

**In one sentence:** Coupling is how much modules depend on each other, and cohesion is how well the parts inside one module belong together.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Coupling and cohesion</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | You change the kitchen light, and the bathroom tap stops working. What is wrong with this house? | Title. Pause for an answer. |
| 2. Define | Two things that should be separate are connected. In software, this is high coupling. | coupling = links BETWEEN modules |
| 3. Second | Now a drawer with socks, a hammer and bread. Nothing in it belongs together. That is low cohesion. | cohesion = links INSIDE a module |
| 4. Goal | So we want the opposite: few links between modules, and one clear job inside each. | LOW coupling, HIGH cohesion |
| 5. Explain | Then a change stays in one place, and each part can be tested and reused alone. | easy to change, test and reuse |
| 6. Check | A class called Utils does printing, email and tax. What is the problem? | Take answers. Low cohesion. Split it into three. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,650px)" class="dg" viewBox="0 0 580 205" role="img" aria-labelledby="demo-coupling-t"><title id="demo-coupling-t">High coupling with many links against low coupling with few links.</title><defs><marker id="ah-demo-coupling" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-coupling-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-coupling-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-b" x1="70" y1="40" x2="210" y2="40"/><line class="dg-line-b" x1="70" y1="40" x2="70" y2="140"/><line class="dg-line-b" x1="70" y1="40" x2="210" y2="140"/><line class="dg-line-b" x1="210" y1="40" x2="70" y2="140"/><line class="dg-line-b" x1="210" y1="40" x2="210" y2="140"/><line class="dg-line-b" x1="70" y1="140" x2="210" y2="140"/><line class="dg-line" x1="370" y1="40" x2="510" y2="40"/><line class="dg-line" x1="510" y1="40" x2="510" y2="140"/><line class="dg-line" x1="510" y1="140" x2="370" y2="140"/><rect class="dg-cell-b" x="36" y="20" width="68" height="40" rx="5"/><text class="dg-t-b" x="70" y="40" text-anchor="middle">A</text><rect class="dg-cell-b" x="176" y="20" width="68" height="40" rx="5"/><text class="dg-t-b" x="210" y="40" text-anchor="middle">B</text><rect class="dg-cell-b" x="36" y="120" width="68" height="40" rx="5"/><text class="dg-t-b" x="70" y="140" text-anchor="middle">C</text><rect class="dg-cell-b" x="176" y="120" width="68" height="40" rx="5"/><text class="dg-t-b" x="210" y="140" text-anchor="middle">D</text><text class="dg-t-b" x="140" y="188" text-anchor="middle">high coupling ✗</text><rect class="dg-cell-c" x="336" y="20" width="68" height="40" rx="5"/><text class="dg-t-c" x="370" y="40" text-anchor="middle">A</text><rect class="dg-cell-c" x="476" y="20" width="68" height="40" rx="5"/><text class="dg-t-c" x="510" y="40" text-anchor="middle">B</text><rect class="dg-cell-c" x="336" y="120" width="68" height="40" rx="5"/><text class="dg-t-c" x="370" y="140" text-anchor="middle">C</text><rect class="dg-cell-c" x="476" y="120" width="68" height="40" rx="5"/><text class="dg-t-c" x="510" y="140" text-anchor="middle">D</text><text class="dg-t-c" x="440" y="188" text-anchor="middle">low coupling ✓</text></svg><figcaption>On the left, a change in A can reach every module directly. On the right, it touches only B.</figcaption></figure>

```text
              GOAL     WHY
coupling      LOW      a change stays in one place
cohesion      HIGH     one module, one clear job

✗ Utils:  print(), sendEmail(), calculateTax()
✓ Printer, EmailSender, TaxCalculator
```

### Follow-up questions

**The basics**

1. **What is a module?** A separate part of a program with a clear job, such as a function, a class or a package.
2. **Why is low coupling good?** You can change, test or replace one module without breaking the others.
3. **Why is high cohesion good?** The module is easy to understand, to name and to reuse, because everything in it serves one purpose.
4. **Can coupling be zero?** Not in a useful system, because modules must work together. We aim for few and simple links.

**Going deeper**

5. **What is the worst type of coupling?** Content coupling, where one module changes the inside of another. The best common type is data coupling, where only the needed values are passed.
6. **What is the best type of cohesion?** Functional cohesion: everything in the module works together for one task. The weakest is coincidental, where things are together by chance.
7. **How do interfaces reduce coupling?** Code depends on the promise and not on one particular class, so the class behind it can be replaced.

**About teaching**

8. **How do you help students not to mix up the two?** **Co**upling is between a **couple** of modules. Cohesion is what makes one module stick together.

**Common mistake:** saying we want both to be low or both to be high. Remember: low coupling, high cohesion.

Full lesson: [Design and Architecture](/software-engineering/design-architecture/)

</details>

## 8. Levels of testing

**In one sentence:** Software is tested in four levels: small parts first, then parts together, then the whole system, and then with the customer.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Levels of testing</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | You build a bicycle. Do you first test it by riding down a hill? | Title. Pause for an answer. |
| 2. Unit | No. First check each part alone: the brake, the wheel. This is unit testing. | 1. Unit: one part |
| 3. Integration | Then check the parts together. Does the brake stop the wheel? This is integration testing. | 2. Integration: parts together |
| 4. System | Then ride the whole bicycle. This is system testing. | 3. System: the whole product |
| 5. Acceptance | Finally the customer rides it and decides. This is acceptance testing. | 4. Acceptance: the customer |
| 6. Check | The login works and the database works, but the login cannot read the database. Which level finds this? | Take answers. Integration testing. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 225" role="img" aria-labelledby="demo-levels-t"><title id="demo-levels-t">Four levels from unit at the bottom to acceptance at the top.</title><defs><marker id="ah-demo-levels" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-levels-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-levels-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><rect class="dg-cell-c" x="100" y="8" width="130" height="44" rx="5"/><text class="dg-t-c" x="165" y="30" text-anchor="middle">Acceptance</text><text x="345" y="30" style="font-size:14px">the customer rides it</text><rect class="dg-cell-a" x="70" y="61" width="190" height="44" rx="5"/><text class="dg-t-a" x="165" y="83" text-anchor="middle">System</text><text x="345" y="83" style="font-size:14px">the whole bicycle</text><rect class="dg-cell-a" x="40" y="114" width="250" height="44" rx="5"/><text class="dg-t-a" x="165" y="136" text-anchor="middle">Integration</text><text x="345" y="136" style="font-size:14px">brake + wheel</text><rect class="dg-cell-a" x="10" y="167" width="310" height="44" rx="5"/><text class="dg-t-a" x="165" y="189" text-anchor="middle">Unit</text><text x="345" y="189" style="font-size:14px">brake alone, wheel alone</text><text class="dg-t-muted" x="345" y="218" style="font-size:12.5px">start at the bottom</text></svg><figcaption>Begin with small parts at the bottom and move up.</figcaption></figure>

```text
level          what is tested       who usually does it
Unit           one function         developer
Integration    parts together       developers, testers
System         the whole product    testers
Acceptance     is it what I need?   customer
```

### Follow-up questions

**The basics**

1. **Why do we test in levels?** A mistake in one small part is easy to find early. In the whole system, it could come from anywhere.
2. **What is regression testing?** Running old tests again after a change, to be sure that nothing else is broken.
3. **What is the difference between an error, a fault and a failure?** A person makes an error. It leaves a fault, also called a bug, in the code. When the code runs, the fault may cause a failure that the user sees.
4. **What are alpha and beta testing?** Alpha is done at the developer's place. Beta is done by real users in their own environment.

**Going deeper**

5. **What are stubs and drivers?** Temporary code used when a part is not ready. A stub replaces a part that is called. A driver replaces the part that calls.
6. **Can testing prove that there are no bugs?** No. It can show that bugs exist, but not that none are left. It is impossible to try every input.
7. **What is test-driven development?** You write a failing test first, then the code to pass it, and then clean the code. Red, green, refactor.

**About teaching**

8. **How would you make it active?** Use a pen. What is a unit test of a pen? The spring, the cap. And the system test? Writing a page.

**Common mistake:** mixing up system testing and acceptance testing. System testing checks against the specification, and acceptance testing checks the customer's real need.

Full lesson: [Testing](/software-engineering/testing/)

</details>

## 9. Black-box and white-box testing

**In one sentence:** Black-box testing checks inputs and outputs without seeing the code; white-box testing uses the code to choose the tests.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Black-box and white-box testing</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | How do you test a TV remote? Do you open it? | Title. Pause for an answer. |
| 2. Black | You press a button and look at the TV. You don't see the inside. That is black-box. | input → ■ → output |
| 3. White | An engineer opens it and checks every wire. That is white-box. | input → □ (code visible) → output |
| 4. Example | A program accepts ages from 18 to 60. Which values should I try? | 18 …… 60 |
| 5. Boundary | Mistakes hide at the edges. So try 17, 18, 60 and 61. This is boundary value analysis. | 17 ✗, 18 ✓, 60 ✓, 61 ✗ |
| 6. Check | The code has an if with two branches. How many tests at least, to run both? | Take answers. Two. That is white-box thinking. |

### Your whiteboard

```text
Rule: age must be 18 to 60

  invalid   |      valid       |   invalid
  ... 17    | 18  ...  60      |   61 ...
       ↑      ↑         ↑          ↑
       test these four edges

BLACK BOX                    WHITE BOX
looks at   requirements      looks at   the code
done by    testers           done by    developers
finds      missing features  finds      untested paths
methods    boundary values   methods    statement and
           partitions                   branch coverage
```

```c
int allowed(int age) {
    if (age >= 18 && age <= 60)
        return 1;              // test with 18 and 60
    return 0;                  // test with 17 and 61
}
```

### Follow-up questions

**The basics**

1. **What is equivalence partitioning?** Divide the inputs into groups that should behave the same, and test one value from each. For ages: below 18, 18 to 60, and above 60.
2. **What is boundary value analysis?** Testing at the edges of each group, because mistakes such as `>` in place of `>=` appear there.
3. **What is statement coverage?** The share of the code's statements that the tests run.
4. **Which is better, black-box or white-box?** Neither. Black-box can find missing features, and white-box can find paths that nobody tested. Use both.

**Going deeper**

5. **What is the difference between statement and branch coverage?** Statement coverage needs every line to run. Branch coverage also needs every decision to be both true and false, so it is stronger.
6. **What is cyclomatic complexity?** The number of independent paths through the code. For one function it is the number of decisions plus 1, or E − N + 2 from its flow graph.
7. **What is grey-box testing?** Testing with some knowledge of the inside, such as the database design, but not the full code.

**About teaching**

8. **How would you practise boundaries?** Ask for the test values of a mark between 0 and 100. Good answers are −1, 0, 100 and 101.

**Common mistake:** testing only the values that should work. Wrong input needs testing too.

Full lesson: [Testing](/software-engineering/testing/)

</details>

## 10. MVC architecture

**In one sentence:** MVC divides an application into three parts: the Model keeps the data, the View shows it, and the Controller handles what the user does.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: MVC architecture</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | In a restaurant, does the cook take your order and also serve the table? | Title. Pause for an answer. |
| 2. Define | No. The waiter takes the order, the kitchen prepares the food, and the plate is what you see. Each has one job. | Waiter, Kitchen, Plate |
| 3. Map | The waiter is the Controller. The kitchen is the Model. The plate is the View. | Controller, Model, View |
| 4. Trace | I click "Show my result". The controller receives it, asks the model for the marks, and gives them to the view to show. | The arrows, numbered |
| 5. Explain | Now the designer can change the page without touching the calculation. | change one, keep the others |
| 6. Check | Where do I write the rule that the pass mark is 40? | Take answers. In the Model, because it is a rule about the data. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 225" role="img" aria-labelledby="demo-mvc-t"><title id="demo-mvc-t">User request goes to the Controller, which asks the Model and passes data to the View, which the user sees.</title><defs><marker id="ah-demo-mvc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-mvc-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-mvc-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="100" y1="112" x2="188" y2="112" marker-end="url(#ah-demo-mvc)"/><line class="dg-line" x1="320" y1="98" x2="418" y2="42" marker-end="url(#ah-demo-mvc)"/><line class="dg-line" x1="426" y1="59" x2="328" y2="114" marker-end="url(#ah-demo-mvc)"/><line class="dg-line" x1="320" y1="128" x2="418" y2="180" marker-end="url(#ah-demo-mvc)"/><path class="dg-line" d="M420,196 H55 V136" marker-end="url(#ah-demo-mvc)"/><rect class="dg-cell" x="10" y="90" width="90" height="44" rx="5"/><text x="55" y="112" text-anchor="middle">User</text><rect class="dg-cell-a" x="190" y="90" width="130" height="44" rx="5"/><text class="dg-t-a" x="255" y="112" text-anchor="middle">Controller</text><rect class="dg-cell-b" x="420" y="15" width="130" height="44" rx="5"/><text class="dg-t-b" x="485" y="37" text-anchor="middle">Model</text><rect class="dg-cell-c" x="420" y="165" width="130" height="44" rx="5"/><text class="dg-t-c" x="485" y="187" text-anchor="middle">View</text><text class="dg-t-muted" x="144" y="99" text-anchor="middle">① click</text><text class="dg-t-muted" x="352" y="58" text-anchor="middle">② ask</text><text class="dg-t-muted" x="398" y="98">③ marks</text><text class="dg-t-muted" x="350" y="168" text-anchor="middle">④ show</text><text class="dg-t-muted" x="215" y="212" text-anchor="middle">⑤ the result page</text></svg><figcaption>Follow the numbers for one click on &quot;Show my result&quot;.</figcaption></figure>

```text
MODEL          data and rules       marks, pass mark = 40
VIEW           what you see         the result page
CONTROLLER     handles requests     "show result for 101"
```

### Follow-up questions

**The basics**

1. **Why do we separate the three parts?** Each can be changed, tested and understood alone, and different people can work on them at the same time.
2. **Can one model have several views?** Yes. The same marks can be shown as a web page, a chart or a PDF.
3. **Name some frameworks that use this idea.** Laravel, Ruby on Rails, Spring MVC and ASP.NET MVC. Django uses a close variation, called model–template–view.
4. **What is software architecture?** The main parts of a system and how they work together. It includes the decisions that are hard to change later.

**Going deeper**

5. **What is the difference between MVC and three-tier architecture?** MVC organises the code of an application. Three-tier divides the system into presentation, logic and data, which may run on different machines.
6. **What is a "fat controller"?** A controller that also contains the business rules. It becomes hard to test. The rules should be in the model.
7. **When is MVC too much?** For a very small script or a single page, where three parts only add extra files.

**About teaching**

8. **How would you act this out?** Three students play the waiter, the kitchen and the plate. One more student orders a "result", and the class follows the path.

**Common mistake:** letting the View read the database directly. Then the design and the data are mixed again.

Full lesson: [Design and Architecture](/software-engineering/design-architecture/)

</details>

## 11. Critical path method

**In one sentence:** The critical path is the longest chain of dependent tasks, and it decides the shortest time in which a project can finish.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Critical path method</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | Cooking rice takes 30 minutes and making salad takes 10. Two people work together. When is dinner ready? | 30 and 10. Pause for an answer. |
| 2. Define | After 30 minutes, not 40. The longest chain decides the time. We call it the critical path. | longest path = project time |
| 3. Show | Here are five tasks. B and C can start only after A. D needs B. E needs both C and D. | The network |
| 4. Trace | Path one: A, B, D, E is 2 + 4 + 3 + 1 = 10 days. Path two: A, C, E is 2 + 3 + 1 = 6 days. | The two sums |
| 5. Explain | So the project needs 10 days. C can be 4 days late and nothing changes. That free time is called slack. | slack of C = 4 |
| 6. Check | To finish earlier, should I speed up C? | Take answers. No. Only the critical path matters: A, B, D or E. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 190" role="img" aria-labelledby="demo-cpm-t"><title id="demo-cpm-t">Network A to B to D to E and A to C to E, with the longer path highlighted.</title><defs><marker id="ah-demo-cpm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-cpm-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-cpm-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-b" x1="81.6" y1="82.6" x2="156.5" y2="53.2" marker-end="url(#ah-demo-cpm-b)"/><line class="dg-line-b" x1="224" y1="40" x2="314" y2="40" marker-end="url(#ah-demo-cpm-b)"/><line class="dg-line-b" x1="381.9" y1="51.7" x2="466.2" y2="82.6" marker-end="url(#ah-demo-cpm-b)"/><line class="dg-line" x1="83" y1="103.2" x2="235.1" y2="141.3" marker-end="url(#ah-demo-cpm)"/><line class="dg-line" x1="303.1" y1="142.1" x2="465" y2="103.4" marker-end="url(#ah-demo-cpm)"/><rect class="dg-cell-b" x="16" y="75" width="68" height="40" rx="5"/><text class="dg-t-b" x="50" y="95" text-anchor="middle">A: 2</text><rect class="dg-cell-b" x="156" y="20" width="68" height="40" rx="5"/><text class="dg-t-b" x="190" y="40" text-anchor="middle">B: 4</text><rect class="dg-cell-b" x="316" y="20" width="68" height="40" rx="5"/><text class="dg-t-b" x="350" y="40" text-anchor="middle">D: 3</text><rect class="dg-cell" x="236" y="130" width="68" height="40" rx="5"/><text x="270" y="150" text-anchor="middle">C: 3</text><rect class="dg-cell-b" x="466" y="75" width="68" height="40" rx="5"/><text class="dg-t-b" x="500" y="95" text-anchor="middle">E: 1</text></svg><figcaption>Each box shows a task and its days. The amber path is the longest, so it decides the finish: 10 days.</figcaption></figure>

```text
task   days   after         path 1   A → B → D → E
A       2     –                      2 + 4 + 3 + 1 = 10
B       4     A             path 2   A → C → E
C       3     A                      2 + 3 + 1     =  6
D       3     B
E       1     C, D          critical path = 10 days

task   earliest start   latest start   slack
A            0                0           0
B            2                2           0
C            2                6           4
D            6                6           0
E            9                9           0
```

### Follow-up questions

**The basics**

1. **What is slack?** How long a task can be late without delaying the whole project. Tasks on the critical path have zero slack.
2. **What happens if a critical task is one day late?** The whole project is one day late, unless the time is recovered in another critical task.
3. **What is a Gantt chart?** A bar chart of the tasks over time. It shows when each one starts and ends.
4. **Can there be two critical paths?** Yes, if two paths have the same longest length. Then both must be shortened to finish earlier.

**Going deeper**

5. **What is the difference between CPM and PERT?** CPM uses one fixed time for each task. PERT uses three estimates and calculates (optimistic + 4 × likely + pessimistic) / 6.
6. **How do you calculate slack?** Latest start minus earliest start. Go forward through the network for the earliest times and backward for the latest.
7. **Does adding more people always make a project faster?** No. Brooks's law: adding people to a late software project makes it later, because they need training and more communication.

**About teaching**

8. **What example would you use?** Planning a cultural programme: book the hall, practise, print posters. Students find which tasks can be done together.

**Common mistake:** adding up the time of all tasks. Tasks that run at the same time do not add up.

Full lesson: [Project Management](/software-engineering/project-management/)

</details>
