---
title: "Object-Oriented Programming: demo class prep"
description: "Demo classes and follow-up questions for Object-Oriented Programming, with examples in Java."
sidebar:
  label: "Object-Oriented Programming"
  order: 2
tableOfContents:
  maxHeadingLevel: 2
---

11 topics you could be asked to teach, with the basics first. Open a topic to see a short class, what to put on the whiteboard, and follow-up questions with answers.

To practise, read the steps once, close the page, and teach the topic aloud. [How to run the session](/demo-class/)

## 1. Classes and objects

**In one sentence:** A class is a plan that describes data and actions, and an object is a real thing made from that plan.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Classes and objects</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | One house plan can be used to build ten houses. Is the plan a house? Can you live in it? | Title. Pause for an answer. |
| 2. Define | The plan is the class. Each house is an object. The class describes, and the object exists. | class = plan, object = real thing |
| 3. Show | A bank account has data, such as owner and balance, and actions, such as deposit. | The class box |
| 4. Create | new builds an object. Rina's account and Tanvir's account come from the same class but hold different values. | Two object boxes with arrows from the class |
| 5. Explain | When I deposit into Rina's account, Tanvir's balance does not change. Each object has its own data. | Change only Rina's balance |
| 6. Check | If I create 100 accounts, how many classes do I have? | Take answers. One class, 100 objects. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 200" role="img" aria-labelledby="oop-class-t"><title id="oop-class-t">One class BankAccount and two objects made from it with different values.</title><defs><marker id="ah-oop-class" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-class-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-class-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="210" y1="80" x2="378" y2="53" marker-end="url(#ah-oop-class)" stroke-dasharray="5 4"/><line class="dg-line" x1="210" y1="115" x2="378" y2="153" marker-end="url(#ah-oop-class)" stroke-dasharray="5 4"/><rect class="dg-cell" x="10" y="30" width="200" height="134" rx="4"/><rect class="dg-cell-a" x="10" y="30" width="200" height="30" rx="4"/><text class="dg-t-a" x="110" y="45" text-anchor="middle" style="font-size:14px">BankAccount</text><text class="" x="20" y="75.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">owner</text><text class="" x="20" y="96.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">balance</text><line class="dg-line" x1="10" y1="112" x2="210" y2="112"/><text class="" x="20" y="127.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">deposit()</text><text class="" x="20" y="148.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">getBalance()</text><rect class="dg-cell" x="380" y="12" width="210" height="82" rx="4"/><rect class="dg-cell-c" x="380" y="12" width="210" height="30" rx="4"/><text class="dg-t-c" x="485" y="27" text-anchor="middle" style="font-size:14px">a : BankAccount</text><text class="" x="390" y="57.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">owner = "Rina"</text><text class="" x="390" y="78.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">balance = 500</text><rect class="dg-cell" x="380" y="112" width="210" height="82" rx="4"/><rect class="dg-cell-c" x="380" y="112" width="210" height="30" rx="4"/><text class="dg-t-c" x="485" y="127" text-anchor="middle" style="font-size:14px">b : BankAccount</text><text class="" x="390" y="157.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">owner = "Tanvir"</text><text class="" x="390" y="178.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">balance = 0</text><text class="dg-t-muted" x="295" y="46" text-anchor="middle" style="font-size:13px">new</text><text class="dg-t-muted" x="295" y="152" text-anchor="middle" style="font-size:13px">new</text><text class="dg-t-muted" x="110" y="184" text-anchor="middle" style="font-size:13px">the class: no values</text></svg><figcaption>One class and two objects. Draw the class first, then an arrow to each object.</figcaption></figure>

```java
class BankAccount {

    // Data: every object has its own copy
    String owner;
    double balance;

    // Action: what an account can do
    void deposit(double amount) {
        balance = balance + amount;
    }
}
```

```java
BankAccount a = new BankAccount();   // build one object
a.owner = "Rina";
a.deposit(500);                      // only a's balance changes
```

### Follow-up questions

**The basics**

1. **What is the difference between a class and an object?** A class is the description. An object is one instance of it, with its own values in memory.
2. **What is OOP, and how is it different from procedural programming?** Procedural programs are built from functions that work on data. OOP keeps the data and the methods that use it together in objects.
3. **What are the four pillars of OOP?** Encapsulation, abstraction, inheritance and polymorphism.
4. **What does `new` do in Java?** It makes space for the object on the heap, runs the constructor, and gives back a reference to the object.

**Going deeper**

5. **What happens if you write `BankAccount b = a;`?** No new object is made. Both variables refer to the same object, so a change through `b` is seen through `a`.
6. **What does the keyword `this` mean?** It refers to the current object. It is useful when a parameter has the same name as a field: `this.owner = owner;`.
7. **Where are objects stored in Java?** Objects are on the heap, and local reference variables are on the stack. The garbage collector removes objects that nothing can reach.

**About teaching**

8. **What example would you use in class?** The students themselves. "Student" is the class, and each person in the room is an object with their own name and ID.

**Common mistake:** saying that a class "contains" its objects. It only describes them.

Full lesson: [Classes and Objects](/object-oriented-programming/classes-objects/)

</details>

## 2. Constructors

**In one sentence:** A constructor is a special method that runs automatically when an object is created, to give it correct starting values.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Constructors</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | You open a bank account. Should it ever exist without an owner's name? | Title. Pause for an answer. |
| 2. Define | A constructor sets up the object at the moment it is born, so it is never half ready. | runs automatically with new |
| 3. Rules | Two rules. It has the same name as the class. It has no return type, not even void. | Same name, No return type |
| 4. Show | When I write new BankAccount with Rina and 500, those values go straight to the constructor. | The code, with an arrow from new to the constructor |
| 5. Extend | A class can have several constructors with different parameters. That is constructor overloading. | The second constructor |
| 6. Check | If I write no constructor at all, can I still create an object? | Take answers. Yes, Java gives a default one with no parameters. |

### Your whiteboard

```java
class BankAccount {
    String owner;
    double balance;

    // Full constructor
    BankAccount(String owner, double balance) {
        this.owner = owner;          // this.owner is the field
        this.balance = balance;
    }

    // Shorter one: starts with a balance of 0
    BankAccount(String owner) {
        this(owner, 0);              // calls the one above
    }
}
```

```java
BankAccount a = new BankAccount("Rina", 500);
BankAccount b = new BankAccount("Tanvir");     // balance is 0
```

### Follow-up questions

**The basics**

1. **How is a constructor different from a method?** It has the class name and no return type, and it runs automatically, once, when the object is created.
2. **What is a default constructor?** The one Java adds when you write none. It takes no parameters. If you write any constructor, Java no longer adds it.
3. **Can constructors be overloaded? Can they be overridden?** Overloaded, yes, with different parameters. Overridden, no, because they are not inherited.
4. **What is a parameterised constructor?** One that takes values, so each object can start with its own data.

**Going deeper**

5. **What is the order of constructors in inheritance?** The parent's constructor finishes first, then the child's. The parent part must be ready before the child uses it.
6. **Can a constructor be private?** Yes. Then only the class itself can create objects. The Singleton pattern uses this.
7. **What is a destructor?** In C++, a method that runs when an object is destroyed, to free resources. Java has none: it uses garbage collection, and try-with-resources for files.

**About teaching**

8. **How would you explain why we need constructors?** Create an object without one and print the owner. It prints null. Students then see the problem that a constructor solves.

**Common mistake:** writing `void BankAccount(...)`. With a return type, it becomes an ordinary method and does not run with `new`.

Full lesson: [Classes and Objects](/object-oriented-programming/classes-objects/)

</details>

## 3. Encapsulation

**In one sentence:** Encapsulation keeps data and its methods together in a class, and lets outside code reach the data only through those methods.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Encapsulation</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | Can you walk into a bank and change the number in your account yourself? Why not? | Title. Pause for an answer. |
| 2. Define | You must go through the counter, and the counter checks. Encapsulation is that counter. | private data + public methods |
| 3. Problem | If balance is public, any code can write balance = −1000. Nobody checks. | `a.balance = -1000;` then cross it out |
| 4. Fix | Make balance private. Now the only way in is deposit, and deposit checks the amount first. | The class with private |
| 5. Explain | So a wrong value cannot get in, and I can change the inside later without breaking other code. | Safe, and easy to change |
| 6. Check | If balance is private, how can another class read it? | Take answers. Through a getter such as `getBalance()`. |

### Your whiteboard

```java
class BankAccount {

    private double balance;            // hidden from outside

    // The only way to add money
    public void deposit(double amount) {
        if (amount <= 0) {
            throw new IllegalArgumentException("Amount must be positive");
        }
        balance = balance + amount;
    }

    // Reading is allowed
    public double getBalance() {
        return balance;
    }
}
```

```text
outside code                     BankAccount
                              ┌─────────────────┐
deposit(200)   → check, ok  → │                 │
deposit(-50)   → check, NO    │ private balance │
balance = -999 → not allowed  │                 │
                              └─────────────────┘
```

### Follow-up questions

**The basics**

1. **How do you achieve encapsulation in Java?** Make the fields `private` and provide public methods that check values before changing them.
2. **What are the access modifiers in Java?** `private`: same class. No modifier: same package. `protected`: same package and subclasses. `public`: everywhere.
3. **What are getters and setters?** Methods that read and change a private field. A setter is the right place to check the new value.
4. **What is the difference between encapsulation and abstraction?** Encapsulation protects the data inside. Abstraction shows only what the user needs and hides how it works.

**Going deeper**

5. **If every field has a getter and a setter, is it still encapsulated?** Only weakly. If a setter accepts anything, the data is almost public. Offer meaningful actions such as `deposit`.
6. **Does private protect data from hackers?** No. It prevents mistakes in code. It is not a security feature like a password or encryption.
7. **How do you make a class immutable?** Make the fields `private` and `final`, give no setters, set the values in the constructor, and do not hand out changeable internal objects.

**About teaching**

8. **What is a good everyday example?** A medicine capsule or an ATM. You use the buttons, and you cannot touch the cash directly.

**Common mistake:** saying encapsulation only means "making variables private". The public methods that control access are the other half.

Full lesson: [Encapsulation](/object-oriented-programming/encapsulation/)

</details>

## 4. Inheritance

**In one sentence:** Inheritance lets a new class reuse and extend the data and methods of an existing class.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Inheritance</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | Dogs, cats and birds all have a name and all eat. Will you write eat() three times? | Dog, Cat, Bird. Pause for an answer. |
| 2. Define | Put the common part in one parent class. Each child gets it automatically and adds its own. | parent → child, "is a" |
| 3. Show | Dog extends Animal. So Dog has name and eat() without writing them, and adds bark(). | The class diagram |
| 4. Use | Look: d.eat() works, even though eat() is not written inside Dog. | The code |
| 5. Explain | Use it only when "is a" is true. A dog is an animal, so yes. A car is an engine? No. | Dog is an Animal ✓, Car is an Engine ✗ |
| 6. Check | Can an Animal object call bark()? | Take answers. No. The child gets from the parent, never the other way round. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 212" role="img" aria-labelledby="oop-dog-t"><title id="oop-dog-t">Dog inherits from Animal, so a Dog object contains an Animal part and a Dog part.</title><defs><marker id="ah-oop-dog" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-dog-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-dog-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><path class="dg-line" d="M105,145 V130.0 H105"/><path class="dg-line" d="M105,115 V130.0"/><rect class="dg-cell-c" x="320" y="32" width="240" height="155" rx="10"/><rect class="dg-cell" x="20" y="10" width="170" height="92" rx="4"/><rect class="dg-cell-a" x="20" y="10" width="170" height="30" rx="4"/><text class="dg-t-a" x="105" y="25" text-anchor="middle" style="font-size:14px">Animal</text><text class="" x="30" y="55.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">name</text><line class="dg-line" x1="20" y1="71" x2="190" y2="71"/><text class="" x="30" y="86.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">eat()</text><rect class="dg-cell" x="20" y="145" width="170" height="61" rx="4"/><rect class="dg-cell-c" x="20" y="145" width="170" height="30" rx="4"/><text class="dg-t-c" x="105" y="160" text-anchor="middle" style="font-size:14px">Dog</text><text class="" x="30" y="190.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">bark()</text><path class="dg-cell" d="M105,102 l-8,13 h16 Z"/><text class="dg-t-strong" x="440" y="14" text-anchor="middle" style="font-size:14px">the object d in memory</text><rect class="dg-cell-a" x="340" y="50" width="200" height="66" rx="5"/><text class="dg-t-a" x="440" y="68" text-anchor="middle" style="font-size:14px">Animal part</text><text class="" x="440" y="94" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">name = "Rex"</text><text class="dg-t-c" x="440" y="140" text-anchor="middle" style="font-size:14px">Dog part</text><text class="dg-t-muted" x="440" y="163" text-anchor="middle" style="font-size:13px">no new fields here</text></svg><figcaption>The arrow points from the child to the parent. A Dog object contains an Animal part.</figcaption></figure>

```java
class Animal {
    String name;

    void eat() {
        System.out.println(name + " is eating");
    }
}

// Dog gets name and eat() from Animal
class Dog extends Animal {
    void bark() {
        System.out.println("Woof");
    }
}
```

```java
Dog d = new Dog();
d.name = "Rex";
d.eat();       // Rex is eating   (from Animal)
d.bark();      // Woof            (from Dog)
```

### Follow-up questions

**The basics**

1. **What are the types of inheritance?** Single, multilevel, hierarchical, multiple and hybrid.
2. **Does Java support multiple inheritance?** Not with classes: a class can extend only one class. It can implement many interfaces.
3. **What does `super` do?** It refers to the parent part. `super(...)` calls the parent's constructor, and `super.eat()` calls the parent's method.
4. **What are the advantages of inheritance?** Less repeated code, one place to fix a mistake, and the ability to treat different children as the same parent type.

**Going deeper**

5. **Are private members inherited?** They exist inside the child object, but the child cannot use them directly. It must use the parent's public or protected methods.
6. **When should you avoid inheritance?** When the relation is "has a" and not "is a". A car has an engine, so give Car an Engine field. This is composition.
7. **What does `final` do here?** A `final` class cannot be extended, and a `final` method cannot be overridden.

**About teaching**

8. **How would you help students choose the right parent?** Make them say the sentence "a ___ is a ___". If it sounds wrong, inheritance is wrong.

**Common mistake:** using inheritance only to reuse some code, when "is a" is not true.

Full lesson: [Inheritance](/object-oriented-programming/inheritance/)

</details>

## 5. The diamond problem

**In one sentence:** The diamond problem happens when a class gets two versions of the same thing from two parents, and it is not clear which one to use.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: The diamond problem</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | Your mother says be home at 8. Your father says be home at 10. Which one do you follow? | Title. Pause for an answer. |
| 2. Define | The same confusion happens in code when one class has two parents. | Two parents, one question |
| 3. Show | A has a method show(). B and C both inherit from A and change it. D inherits from both. | The diamond shape: A, then B and C, then D |
| 4. Ask | Now D calls show(). Should it be B's version or C's? | A question mark beside D |
| 5. Solve | Java avoids it: a class can extend only one class. C++ allows it, and you must say which one you mean. | Java: one parent class. C++: `B::show()` or `virtual` |
| 6. Check | Java allows many interfaces. Why is that usually safe? | Take answers. Most interface methods have no body, so there is nothing to conflict. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:440px;max-width:min(100%,493px)" class="dg" viewBox="0 0 440 220" role="img" aria-labelledby="demo-diamond-t"><title id="demo-diamond-t">The diamond: B and C inherit from A, and D inherits from both B and C.</title><defs><marker id="ah-demo-diamond" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-diamond-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-diamond-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="100" y1="90" x2="185" y2="52" marker-end="url(#ah-demo-diamond)"/><line class="dg-line" x1="340" y1="90" x2="255" y2="52" marker-end="url(#ah-demo-diamond)"/><line class="dg-line" x1="185" y1="168" x2="110" y2="132" marker-end="url(#ah-demo-diamond)"/><line class="dg-line" x1="255" y1="168" x2="330" y2="132" marker-end="url(#ah-demo-diamond)"/><rect class="dg-cell" x="175" y="10" width="90" height="40" rx="5"/><text x="220" y="30" text-anchor="middle" style="font-size:14px">A</text><rect class="dg-cell-a" x="15" y="90" width="160" height="40" rx="5"/><text class="dg-t-a" x="95" y="110" text-anchor="middle" style="font-size:14px">B: show() prints B</text><rect class="dg-cell-b" x="265" y="90" width="160" height="40" rx="5"/><text class="dg-t-b" x="345" y="110" text-anchor="middle" style="font-size:14px">C: show() prints C</text><rect class="dg-cell-c" x="175" y="170" width="90" height="40" rx="5"/><text class="dg-t-c" x="220" y="190" text-anchor="middle" style="font-size:14px">D</text><text class="dg-t-strong" x="275" y="191" style="font-size:14px">show() = ?</text></svg><figcaption>D gets show() from two parents. Which one should it use?</figcaption></figure>

```java
interface B {
    default void show() { System.out.println("B"); }
}

interface C {
    default void show() { System.out.println("C"); }
}

// Both have a body, so Java makes D decide.
class D implements B, C {
    public void show() {
        B.super.show();          // I choose B's version
    }
}
```

### Follow-up questions

**The basics**

1. **Why does Java not allow a class to extend two classes?** To avoid this ambiguity and keep the language simple.
2. **How does C++ solve the diamond problem?** With virtual inheritance: `class B : virtual public A`. Then D contains only one shared copy of A.
3. **How does Java get the benefits of multiple inheritance?** Through interfaces. A class can implement as many as it needs.

**Going deeper**

4. **In C++, what goes wrong without virtual inheritance?** D contains two copies of A. Using a member of A directly is ambiguous, so the compiler gives an error.
5. **Can the problem appear in Java 8 and later?** Yes, if two interfaces give default methods with the same signature. The class must override the method, or it does not compile.
6. **In C++ with virtual inheritance, who calls A's constructor?** The most derived class, D. So A is built only once.

**About teaching**

7. **Why not start the lesson with the C++ syntax?** Students need to feel the confusion first. The two-parents question makes the problem clear, and then the syntax has a purpose.

**Common mistake:** saying "Java has no multiple inheritance" and stopping there. It has none for classes, but it does for interfaces.

Full lesson: [Inheritance](/object-oriented-programming/inheritance/)

</details>

## 6. Overloading and overriding

**In one sentence:** Overloading is one name with different parameters in a class; overriding is a child class replacing its parent's method.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Overloading and overriding</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | Two words sound almost the same and are in every exam: overloading and overriding. Who can tell me the difference? | Both words. Pause for an answer. |
| 2. Define | Overloading: same name, different parameters. Overriding: same name, same parameters, but in the child class. | Two columns |
| 3. Show 1 | add with two ints and add with three ints. The number of values tells the compiler which one to use. | The overloading code on the left |
| 4. Show 2 | Animal makes some sound. Cat replaces it with Meow. Same method, new body. | The overriding code on the right |
| 5. Explain | Overloading is decided when we compile. Overriding is decided when the program runs, by looking at the real object. | compile time, run time |
| 6. Check | Can I overload by changing only the return type? | Take answers. No, the call looks the same, so the compiler cannot choose. |

### Your whiteboard

```java
// OVERLOADING: same class, different parameters
class Calculator {

    int add(int a, int b) {
        return a + b;
    }

    int add(int a, int b, int c) {
        return a + b + c;
    }
}
```

```java
// OVERRIDING: child replaces the parent's method
class Animal {
    void sound() { System.out.println("Some sound"); }
}

class Cat extends Animal {
    @Override
    void sound() { System.out.println("Meow"); }
}
```

```text
                 OVERLOADING          OVERRIDING
where            usually same class   parent and child
parameters       must differ          must be the same
decided at       compile time         run time
```

### Follow-up questions

**The basics**

1. **Why is overloading called compile-time polymorphism?** The compiler picks the method by looking at the arguments, before the program runs.
2. **Why is overriding called run-time polymorphism?** The method depends on the real object, and that is known only when the program runs.
3. **What does `@Override` do?** It asks the compiler to check that you really override something. If you misspell the name, you get an error.
4. **Can you overload a constructor?** Yes, and it is very common.

**Going deeper**

5. **Can static methods be overridden?** No. A static method belongs to the class. The same method in a child only hides the parent's version.
6. **Can private or final methods be overridden?** No. A private method is not visible to the child, and a final one is locked.
7. **Can the overriding method have weaker access?** No. It can keep the access or make it wider, such as `protected` to `public`, but never narrower.

**About teaching**

8. **How do you help students remember which is which?** Over-**load**: load more versions with the same name. Over-**ride**: the child rides over the parent's version.

**Common mistake:** changing a parameter type in the child and thinking it is overriding. That creates an overload. `@Override` catches this.

Full lesson: [Polymorphism](/object-oriented-programming/polymorphism/)

</details>

## 7. Run-time polymorphism

**In one sentence:** Run-time polymorphism means the same method call does different things, depending on the real object it is called on.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Run-time polymorphism</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | I say "draw" to a circle and to a square. Same word. Do they do the same thing? | Title. Pause for an answer. |
| 2. Define | Polymorphism means many forms. One call, many behaviours. | one call → many behaviours |
| 3. Show | Shape has area(). Circle and Square each write their own version. | The class diagram |
| 4. Use | Now I keep them all in one array of Shape and call area() in a loop. | The loop |
| 5. Explain | The variable says Shape, but Java looks at the real object. The circle uses its formula, and the square uses its own. | variable type ≠ object type |
| 6. Check | If I add a Triangle class tomorrow, does this loop change? | Take answers. No. That is the real benefit. |

### Your whiteboard

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,627px)" class="dg" viewBox="0 0 560 215" role="img" aria-labelledby="demo-poly-t"><title id="demo-poly-t">One call s.area() reaches Circle or Square, which each run their own version.</title><defs><marker id="ah-demo-poly" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-poly-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-demo-poly-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><path class="dg-line" d="M130,95 V79.0 H280"/><path class="dg-line" d="M280,63 V79.0"/><path class="dg-line" d="M430,95 V79.0 H280"/><path class="dg-line" d="M280,63 V79.0"/><line class="dg-line-a" x1="130" y1="176" x2="130" y2="140" marker-end="url(#ah-demo-poly-a)"/><line class="dg-line-b" x1="430" y1="176" x2="430" y2="140" marker-end="url(#ah-demo-poly-b)"/><rect class="dg-cell" x="200" y="8" width="160" height="42" rx="5"/><text x="280" y="29" text-anchor="middle">Shape: area()</text><path class="dg-cell" d="M280,50 l-8,13 h16 Z"/><path class="dg-cell" d="M280,50 l-8,13 h16 Z"/><rect class="dg-cell-a" x="40" y="95" width="180" height="42" rx="5"/><text class="dg-t-a" x="130" y="116" text-anchor="middle" style="font-size:14px">Circle: 3.14 × r × r</text><rect class="dg-cell-b" x="340" y="95" width="180" height="42" rx="5"/><text class="dg-t-b" x="430" y="116" text-anchor="middle" style="font-size:14px">Square: side × side</text><text class="dg-t-a" x="130" y="190" text-anchor="middle">s.area()  →  3.14</text><text class="dg-t-b" x="430" y="190" text-anchor="middle">s.area()  →  4.0</text></svg><figcaption>The same call, s.area(), runs different code. The real object decides which.</figcaption></figure>

```java
abstract class Shape {
    abstract double area();
}

class Circle extends Shape {
    double r = 1;
    double area() { return 3.14 * r * r; }
}

class Square extends Shape {
    double side = 2;
    double area() { return side * side; }
}
```

```java
Shape[] shapes = { new Circle(), new Square() };

for (Shape s : shapes) {
    System.out.println(s.area());     // 3.14, then 4.0
}
```

### Follow-up questions

**The basics**

1. **What is polymorphism?** The ability of one name or call to take many forms. The two kinds are compile-time (overloading) and run-time (overriding).
2. **What is needed for run-time polymorphism?** Inheritance or an interface, an overridden method, and a parent-type variable that refers to a child object.
3. **What is upcasting?** Storing a child object in a parent variable: `Shape s = new Circle();`. It is automatic and always safe.
4. **Why is it useful?** Code that uses `Shape` works with every new shape, so you can add classes without changing old code.

**Going deeper**

5. **How does the program find the right method?** Usually each class has a table of its methods, called a vtable. The object leads to its class's table, and the call uses the entry found there.
6. **How is C++ different here?** In C++ you must mark the method `virtual`. Without it, the type of the pointer decides. In Java, ordinary instance methods already behave this way.
7. **Are fields polymorphic in Java?** No. Only methods are. A field is chosen by the type of the variable.

**About teaching**

8. **What would you draw first?** The array with different shapes inside, then one arrow "area()" going to each. The picture shows one call with many results.

**Common mistake:** thinking a `Shape` variable can call a method that only `Circle` has. The variable's type decides what you may call, and the object decides which version runs.

Full lesson: [Polymorphism](/object-oriented-programming/polymorphism/)

</details>

## 8. Abstraction

**In one sentence:** Abstraction shows what something does and hides how it does it.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Abstraction</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | You drive a car with a steering wheel and pedals. Do you need to know how the engine burns fuel? | Title. Pause for an answer. |
| 2. Define | No. You see the pedals, and the engine is hidden. Abstraction means showing only what is needed. | what ✓ shown, how ✗ hidden |
| 3. Show | Every employee has a salary, but each kind calculates it differently. So the parent only says: there is a salary. | abstract class Employee |
| 4. Code | abstract double salary(). No body. It is a promise that every child must keep. | The code |
| 5. Explain | Because one part is missing, Java does not let me create a plain Employee. I create a Manager or an Engineer. | `new Employee()` ✗, `new Manager()` ✓ |
| 6. Check | What if Manager forgets to write salary()? | Take answers. It does not compile, unless Manager is abstract too. |

### Your whiteboard

```java
abstract class Employee {

    // A promise: no body here
    abstract double salary();

    // A normal method, shared by all children
    void printPayslip() {
        System.out.println("Salary: " + salary());
    }
}

class Manager extends Employee {
    double salary() { return 80000; }      // keeps the promise
}

class Engineer extends Employee {
    double salary() { return 60000; }
}
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 225" role="img" aria-labelledby="oop-abstract-t"><title id="oop-abstract-t">Employee writes printPayslip and leaves salary blank; Manager and Engineer fill it in.</title><defs><marker id="ah-oop-abstract" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-abstract-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-abstract-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><path class="dg-line" d="M160,158 V153 H320"/><path class="dg-line" d="M320,148 V153"/><path class="dg-line" d="M480,158 V153 H320"/><path class="dg-line" d="M320,148 V153"/><rect class="dg-cell" x="205" y="8" width="230" height="127" rx="4"/><rect class="dg-cell-a" x="205" y="8" width="230" height="44" rx="4"/><text class="dg-t-a" x="320" y="21" text-anchor="middle" style="font-size:11.5px">«abstract»</text><text class="dg-t-a" x="320" y="37" text-anchor="middle" style="font-size:14px">Employee</text><text class="" x="215" y="67.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">name</text><line class="dg-line" x1="205" y1="83" x2="435" y2="83"/><text class="" x="215" y="98.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">printPayslip()  written</text><text class="dg-t-b" x="215" y="119.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">salary()        blank</text><rect class="dg-cell" x="60" y="158" width="200" height="61" rx="4"/><rect class="dg-cell-c" x="60" y="158" width="200" height="30" rx="4"/><text class="dg-t-c" x="160" y="173" text-anchor="middle" style="font-size:14px">Manager</text><text class="dg-t-c" x="70" y="203.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">salary()  80000</text><path class="dg-cell" d="M320,135 l-8,13 h16 Z"/><rect class="dg-cell" x="380" y="158" width="200" height="61" rx="4"/><rect class="dg-cell-c" x="380" y="158" width="200" height="30" rx="4"/><text class="dg-t-c" x="480" y="173" text-anchor="middle" style="font-size:14px">Engineer</text><text class="dg-t-c" x="390" y="203.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">salary()  60000</text><path class="dg-cell" d="M320,135 l-8,13 h16 Z"/><text class="dg-t-muted" x="15" y="60" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">new Employee()</text><text class="dg-t-b" x="15" y="82" style="font-size:12.5px">not allowed: a blank is left</text><text class="dg-t-muted" x="455" y="60" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">new Manager(...)</text><text class="dg-t-c" x="455" y="82" style="font-size:12.5px">allowed: no blanks</text></svg><figcaption>Employee leaves one method blank. Each child fills in the blank, and only then can objects be created.</figcaption></figure>

### Follow-up questions

**The basics**

1. **How do you achieve abstraction in Java?** With abstract classes and interfaces.
2. **What is an abstract class?** A class marked `abstract`, which cannot be created with `new`. It may have both abstract methods and normal methods.
3. **How is abstraction different from encapsulation?** Abstraction hides complexity: you see what it does. Encapsulation hides data: you cannot change it directly.
4. **Can an abstract class have a constructor?** Yes. It runs when a child object is created, and sets up the parent part.

**Going deeper**

5. **Can an abstract class have no abstract methods?** Yes. It is then used only to stop people from creating it directly.
6. **Can an abstract method be private or final?** No. The child must override it, and private or final would prevent that.
7. **How does C++ write an abstract method?** As a pure virtual function: `virtual double salary() = 0;`.

**About teaching**

8. **Give another everyday example.** A TV remote. The button says "volume up". You know what it does and never think about the signal inside.

**Common mistake:** saying an abstract class has only abstract methods. It can have normal methods and fields as well.

Full lesson: [Abstraction](/object-oriented-programming/abstraction/)

</details>

## 9. Abstract class and interface

**In one sentence:** An abstract class is a partly finished parent for related classes; an interface is a list of abilities that any class can promise.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Abstract class and interface</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | A bird can fly. A plane can fly. Are they the same family? | Bird, Plane. Pause for an answer. |
| 2. Define | They are not the same family, but they share an ability. An interface describes an ability. An abstract class describes a family. | abstract class = is a, interface = can do |
| 3. Show | Bird is an Animal, so it extends Animal. It can fly, so it implements Flyable. | `class Bird extends Animal implements Flyable` |
| 4. Extend | Plane is not an Animal, but it can also implement Flyable. | `class Plane implements Flyable` |
| 5. Compare | A class can have only one parent class, but as many interfaces as it wants. | The comparison table |
| 6. Check | Two classes share fields and common code. Which one do you choose? | Take answers. An abstract class. |

### Your whiteboard

```java
abstract class Animal {
    String name;                         // shared data
    void eat() { System.out.println("Eating"); }
}

interface Flyable {
    void fly();                          // an ability, no body
}

class Bird extends Animal implements Flyable {
    public void fly() { System.out.println("Flaps its wings"); }
}

class Plane implements Flyable {
    public void fly() { System.out.println("Uses its engines"); }
}
```

```text
                  ABSTRACT CLASS        INTERFACE
meaning           is a                  can do
how many          only one              many
fields            any kind              constants only
constructor       yes                   no
```

### Follow-up questions

**The basics**

1. **Can you create an object of an interface?** No. You create an object of a class that implements it, and you may store it in a variable of the interface type.
2. **How many interfaces can a class implement?** As many as it needs. It can extend only one class.
3. **What kind of fields can an interface have?** Only constants. They are automatically `public`, `static` and `final`.
4. **Can an interface extend another interface?** Yes, and it can extend more than one.

**Going deeper**

5. **Can an interface have methods with a body?** Yes, since Java 8: `default` and `static` methods. Since Java 9 they can also be private.
6. **Why were default methods added?** To add new methods to old interfaces without breaking the classes that already implement them.
7. **What does "program to an interface" mean?** Use the general type in your code, such as `List`, and not `ArrayList`. You can then change the class without changing the rest.

**About teaching**

8. **How would you help students choose?** Two questions. Is it the same family with shared code? Use an abstract class. Is it only a shared ability? Use an interface.

**Common mistake:** forgetting `public` when implementing an interface method. Interface methods are public, and a class cannot make them less visible.

Full lesson: [Abstraction](/object-oriented-programming/abstraction/)

</details>

## 10. Static members

**In one sentence:** A static member belongs to the class itself, so all objects share one copy.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Static members</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | Every student has their own name. But the total number of students: does each student keep their own total? | name, count. Pause for an answer. |
| 2. Define | The total belongs to the whole class. In Java we mark it static: one copy, shared by all. | static = one copy for the class |
| 3. Show | name is an ordinary field. count is static, and the constructor adds 1 each time. | The code |
| 4. Trace | Create Rina: count is 1. Create Tanvir: count is 2. There is only one count box. | One shared box, two name boxes |
| 5. Use | Because it belongs to the class, I read it with the class name. | `Student.count` |
| 6. Check | Can I use Student.count before creating any student? | Take answers. Yes, it is 0. |

### Your whiteboard

```java
class Student {
    String name;                 // one for each object
    static int count = 0;        // one for the whole class

    Student(String name) {
        this.name = name;
        count = count + 1;       // the shared box changes
    }
}
```

```java
Student a = new Student("Rina");
Student b = new Student("Tanvir");

System.out.println(Student.count);    // 2
```

```text
          Student.count = 2        one shared box
            /            \
   name = "Rina"     name = "Tanvir"
     object a            object b
```

### Follow-up questions

**The basics**

1. **What is the difference between a static and an instance variable?** A static variable has one copy for the class. An instance variable has one copy in each object.
2. **Why is `main` static in Java?** So that the JVM can call it without first creating an object of the class.
3. **Can a static method use instance variables directly?** No. It does not belong to any object, so it does not know whose variable you mean. It needs an object.
4. **Can you use `this` in a static method?** No, because there is no current object.

**Going deeper**

5. **When should a method be static?** When the result depends only on its parameters, such as `Math.max(a, b)`.
6. **When are static variables created?** When the class is loaded and initialised, which is before any object of it is used.
7. **Why are too many static variables a problem?** They act like global variables. Any code may change them, which makes errors hard to find and testing difficult.

**About teaching**

8. **How would you show this physically?** Each student writes their name on their own paper, and one number on the board counts everyone. The board is static.

**Common mistake:** calling a static member through an object, as in `a.count`. It compiles, but it hides the fact that the value is shared.

Full lesson: [Classes and Objects](/object-oriented-programming/classes-objects/)

</details>

## 11. Exception handling

**In one sentence:** Exception handling lets a program deal with an error while it is running, instead of stopping suddenly.

<details class="demo-topic">
<summary>Class, whiteboard and questions<span class="sr-only">: Exception handling</span></summary>

### Your class

| Step | Say | Write or draw |
|---|---|---|
| 1. Hook | A calculator app divides 10 by 0. Should the whole app close? | 10 / 0. Pause for an answer. |
| 2. Define | An exception is a problem that appears while the program runs. We handle it so that the program can continue. | exception = problem at run time |
| 3. Show | Put the risky code in try. Put the plan B in catch. Put the clean-up in finally. | try, catch, finally |
| 4. Trace | The division fails. Java jumps straight to catch, and the next line in try is skipped. | An arrow from the division to catch |
| 5. Explain | finally runs in both cases, with or without an error. So we close files there. | Underline finally |
| 6. Check | If I divide 10 by 2, which blocks run? | Take answers. try and finally, but not catch. |

### Your whiteboard

```java
try {
    int answer = 10 / 0;                  // problem here
    System.out.println(answer);           // skipped

} catch (ArithmeticException e) {
    System.out.println("Cannot divide by zero");

} finally {
    System.out.println("Always runs");    // clean up here
}
```

```text
              no error        error
try           all of it       stops at the problem
catch         skipped         runs, if the type fits
finally       runs            runs
```

### Follow-up questions

**The basics**

1. **What is the difference between `throw` and `throws`?** `throw` actually sends an exception. `throws` in the method header warns that the method may send one.
2. **What is the difference between checked and unchecked exceptions?** The compiler forces you to handle or declare checked ones, such as `IOException`. Unchecked ones, such as `NullPointerException`, it does not.
3. **Can a try block have several catch blocks?** Yes. Java uses the first one that fits, so put the more specific types first.
4. **Can you have `try` without `catch`?** Yes, with `finally`, or with try-with-resources.

**Going deeper**

5. **What is the difference between an Error and an Exception?** An `Error`, such as `OutOfMemoryError`, is a serious problem that programs normally do not handle. An `Exception` is one they can often recover from.
6. **Does `finally` always run?** Almost always, even after a `return`. It does not run if the JVM stops, for example with `System.exit()`.
7. **How do you create your own exception?** Write a class that extends `Exception` (checked) or `RuntimeException` (unchecked), then `throw` it.

**About teaching**

8. **What everyday example would you use?** A cricket match in the rain. The plan is to play, the backup plan is to wait, and the ground is cleaned either way.

**Common mistake:** an empty `catch` block. The error disappears silently, and nobody knows why the program gives wrong results.

Full lesson: [Exception Handling](/object-oriented-programming/exception-handling/)

</details>
