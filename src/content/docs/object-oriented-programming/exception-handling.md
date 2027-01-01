---
title: Exception Handling
description: Errors vs exceptions, try, catch, throw and finally, the exception hierarchy, checked and unchecked exceptions in Java, custom exceptions, stack unwinding, try-with-resources, and RAII in C++.
sidebar:
  label: "7. Exception handling"
  order: 7
lesson:
  module: Language features
  prerequisites:
    - label: Classes and constructors
      link: /object-oriented-programming/classes-objects/
  outcomes:
    - Use try, catch, throw and finally correctly
    - Distinguish checked and unchecked exceptions in Java
    - Write a custom exception class
    - Explain stack unwinding and how resources are released safely
  keyIdea: >-
    Exceptions separate **error handling** from normal code. A problem is signalled with **throw**, travels up the call stack (**unwinding** it) until a matching **catch** handles it, and **finally** or destructors make sure resources are released either way.
---

## 1. Why exceptions?

Returning error codes (like C's `-1`) is easy to ignore and mixes error checks into every line. Exceptions:

- separate normal logic from error handling,
- cannot be silently ignored (an unhandled exception stops the program),
- carry information about what went wrong,
- propagate automatically to a caller that knows how to handle them.

## 2. try, catch, throw, finally

```java
// Java
static int divide(int a, int b) {
    if (b == 0) {
        // Stop here and report the problem to the caller
        throw new ArithmeticException("Division by zero");
    }
    return a / b;
}

try {
    // Code that might fail
    System.out.println(divide(10, 0));
    System.out.println("not reached");    // skipped after the throw

} catch (ArithmeticException e) {
    // Runs only if an ArithmeticException was thrown
    System.out.println("Error: " + e.getMessage());

} finally {
    // Runs in every case
    System.out.println("Always runs");
}

// Output:
// Error: Division by zero
// Always runs
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 260" role="img" aria-labelledby="oop-try-t"><title id="oop-try-t">divide(10, 2) runs the whole try block; divide(10, 0) jumps to catch. finally runs both times.</title><defs><marker id="ah-oop-try" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-try-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-try-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-a" x1="130" y1="68" x2="130" y2="77" marker-end="url(#ah-oop-try-a)"/><line class="dg-line-a" x1="130" y1="113" x2="130" y2="122" marker-end="url(#ah-oop-try-a)"/><line class="dg-line-b" x1="460" y1="203" x2="460" y2="212" marker-end="url(#ah-oop-try-b)"/><path class="dg-line-a" d="M20,141 H6 V231 H18" marker-end="url(#ah-oop-try-a)"/><path class="dg-line-b" d="M570,51 H595 V186 H572" marker-end="url(#ah-oop-try-b)"/><text class="dg-t-strong" x="130" y="14" text-anchor="middle">divide(10, 2)</text><rect class="dg-cell-a" x="20" y="34" width="220" height="34" rx="5"/><text class="dg-t-a" x="130" y="51" text-anchor="middle" style="font-size:14px">call divide</text><rect class="dg-cell-a" x="20" y="79" width="220" height="34" rx="5"/><text class="dg-t-a" x="130" y="96" text-anchor="middle" style="font-size:14px">print 5</text><rect class="dg-cell-a" x="20" y="124" width="220" height="34" rx="5"/><text class="dg-t-a" x="130" y="141" text-anchor="middle" style="font-size:14px">print &quot;not reached&quot;</text><rect class="dg-cell-dim" x="20" y="169" width="220" height="34" rx="5"/><text x="130" y="186" text-anchor="middle" style="font-size:14px">catch: skipped</text><rect class="dg-cell-c" x="20" y="214" width="220" height="34" rx="5"/><text class="dg-t-c" x="130" y="231" text-anchor="middle" style="font-size:14px">finally: &quot;Always runs&quot;</text><text class="dg-t-strong" x="460" y="14" text-anchor="middle">divide(10, 0)</text><rect class="dg-cell-b" x="350" y="34" width="220" height="34" rx="5"/><text class="dg-t-b" x="460" y="51" text-anchor="middle" style="font-size:14px">call divide: throws</text><rect class="dg-cell-dim" x="350" y="79" width="220" height="34" rx="5"/><text x="460" y="96" text-anchor="middle" style="font-size:14px">print: skipped</text><rect class="dg-cell-dim" x="350" y="124" width="220" height="34" rx="5"/><text x="460" y="141" text-anchor="middle" style="font-size:14px">print: skipped</text><rect class="dg-cell-b" x="350" y="169" width="220" height="34" rx="5"/><text class="dg-t-b" x="460" y="186" text-anchor="middle" style="font-size:14px">catch: &quot;Error: ...&quot;</text><rect class="dg-cell-c" x="350" y="214" width="220" height="34" rx="5"/><text class="dg-t-c" x="460" y="231" text-anchor="middle" style="font-size:14px">finally: &quot;Always runs&quot;</text><text class="dg-t-muted" x="295" y="96" text-anchor="middle" style="font-size:13px">try</text><text class="dg-t-muted" x="295" y="186" text-anchor="middle" style="font-size:13px">catch</text><text class="dg-t-muted" x="295" y="231" text-anchor="middle" style="font-size:13px">finally</text></svg><figcaption>The same code run twice. Both paths end in finally, which is why clean-up belongs there.</figcaption></figure>

**Compare two calls.** `divide(10, 2)` prints `5`, then `not reached`, then `Always runs`. `divide(10, 0)` jumps out of the `try` block at once, so both prints in it are skipped.

**Integers only:** in Java `10 / 0` throws, but `10.0 / 0` does not. It gives `Infinity`.

```cpp
// C++
double divide(double a, double b) {
    if (b == 0) throw std::invalid_argument("Division by zero");
    return a / b;
}

try {
    cout << divide(10, 0);
} catch (const std::invalid_argument &e) {
    cout << "Error: " << e.what();
} catch (...) {                      // catches anything
    cout << "Unknown error";
}
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 190" role="img" aria-labelledby="oop-catchorder-t"><title id="oop-catchorder-t">An ArithmeticException stops at the first catch that fits.</title><defs><marker id="ah-oop-catchorder" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-catchorder-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-catchorder-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><text class="dg-t-strong" x="140" y="14" text-anchor="middle" style="font-size:14px">specific first</text><rect class="dg-cell-c" x="10" y="34" width="175" height="34" rx="5"/><text class="dg-t-c" x="97.5" y="51" text-anchor="middle" style="font-size:14px">ArithmeticException</text><text class="dg-t-c" x="195" y="51" style="font-size:13px">fits: runs</text><rect class="dg-cell-dim" x="10" y="76" width="175" height="34" rx="5"/><text x="97.5" y="93" text-anchor="middle" style="font-size:14px">RuntimeException</text><text x="195" y="93" style="font-size:13px"></text><rect class="dg-cell-dim" x="10" y="118" width="175" height="34" rx="5"/><text x="97.5" y="135" text-anchor="middle" style="font-size:14px">Exception</text><text x="195" y="135" style="font-size:13px"></text><text class="dg-t-c" x="140" y="175" text-anchor="middle" style="font-size:14px">each error gets its own treatment</text><text class="dg-t-strong" x="450" y="14" text-anchor="middle" style="font-size:14px">general first</text><rect class="dg-cell-b" x="320" y="34" width="175" height="34" rx="5"/><text class="dg-t-b" x="407.5" y="51" text-anchor="middle" style="font-size:14px">Exception</text><text class="dg-t-b" x="505" y="51" style="font-size:13px">fits: runs</text><rect class="dg-cell-dim" x="320" y="76" width="175" height="34" rx="5"/><text x="407.5" y="93" text-anchor="middle" style="font-size:14px">RuntimeException</text><text x="505" y="93" style="font-size:13px"></text><rect class="dg-cell-dim" x="320" y="118" width="175" height="34" rx="5"/><text x="407.5" y="135" text-anchor="middle" style="font-size:14px">ArithmeticException</text><text x="505" y="135" style="font-size:13px"></text><text class="dg-t-b" x="450" y="175" text-anchor="middle" style="font-size:14px">the others can never run</text></svg><figcaption>An ArithmeticException is also a RuntimeException and an Exception, so all three handlers fit. The first one in the list wins.</figcaption></figure>

- **Order catch blocks from most specific to most general.** A general handler first would catch everything (Java reports it as an error).
- **finally** (Java) runs whether or not an exception happened, even after a `return`. Use it for clean-up. C++ has no `finally`; it uses destructors (RAII) instead.
- An exception that no handler catches terminates the program with a stack trace (Java) or calls `std::terminate` (C++).

**Trap:** never put a `return` inside `finally`. If `try` returns 1 and `finally` returns 2, the method returns 2, and any exception on its way out is silently lost.

## 3. Stack unwinding

When an exception is thrown, the runtime leaves the current function and each calling function in turn until it finds a matching handler. In C++, the **destructors of all local objects** in the abandoned functions run along the way. That is why RAII objects (such as `std::ifstream`, `std::unique_ptr` and lock guards) release their resources automatically even when an error occurs.

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 215" role="img" aria-labelledby="oop-unwind-t"><title id="oop-unwind-t">parse throws, parse and load are abandoned with their locals destroyed, and main catches.</title><defs><marker id="ah-oop-unwind" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-unwind-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-unwind-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><path class="dg-line-b" d="M110,52 H75 V176 H108" marker-end="url(#ah-oop-unwind-b)"/><rect class="dg-cell-b" x="110" y="30" width="150" height="44" rx="5"/><text class="dg-t-b" x="185.0" y="52.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:14px">parse()</text><text class="dg-t-b" x="275" y="52" style="font-size:14px">throws here</text><rect class="dg-cell-a" x="460" y="30" width="150" height="44" rx="5"/><text class="dg-t-a" x="535" y="52" text-anchor="middle" style="font-size:14px">~c() runs</text><rect class="dg-cell-dim" x="110" y="92" width="150" height="44" rx="5"/><text class="dg-t-muted" x="185.0" y="114.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:14px">load()</text><text class="dg-t-muted" x="275" y="114" style="font-size:14px">no catch here</text><rect class="dg-cell-a" x="460" y="92" width="150" height="44" rx="5"/><text class="dg-t-a" x="535" y="114" text-anchor="middle" style="font-size:14px">~b() runs</text><rect class="dg-cell-c" x="110" y="154" width="150" height="44" rx="5"/><text class="dg-t-c" x="185.0" y="176.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:14px">main()</text><text class="dg-t-c" x="275" y="176" style="font-size:14px">try ... catch: handled</text><text class="dg-t-b" x="62" y="104" text-anchor="end" style="font-size:13px">goes</text><text class="dg-t-b" x="62" y="122" text-anchor="end" style="font-size:13px">down</text><text class="dg-t-muted" x="185" y="14" text-anchor="middle" style="font-size:13px">call stack</text><text class="dg-t-muted" x="535" y="14" text-anchor="middle" style="font-size:13px">locals destroyed</text><text class="dg-t-c" x="535" y="176" text-anchor="middle" style="font-size:13px">main carries on</text></svg><figcaption>main called load, load called parse. The exception leaves the two upper functions, and each one destroys its local objects (c, then b) on the way out.</figcaption></figure>

**An everyday picture:** a problem at work. You cannot solve it, so you tidy your desk and pass it to your manager, who does the same, until it reaches somebody who can. Each function on the way tidies up (destructors run) and passes the exception on.

**Don't throw from destructors**: if one is called during unwinding and throws, C++ terminates the program.

## 4. Java's exception hierarchy

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,717px)" class="dg" viewBox="0 0 640 290" role="img" aria-labelledby="oop-extree-t"><title id="oop-extree-t">Throwable splits into Error and Exception; RuntimeException and its children are unchecked.</title><defs><marker id="ah-oop-extree" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-extree-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-extree-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="320" y1="42" x2="110" y2="76"/><line class="dg-line" x1="320" y1="42" x2="410" y2="76"/><line class="dg-line" x1="110" y1="110" x2="110" y2="146"/><line class="dg-line" x1="410" y1="110" x2="305" y2="146"/><line class="dg-line" x1="410" y1="110" x2="520" y2="146"/><line class="dg-line" x1="520" y1="180" x2="520" y2="200"/><rect class="dg-cell" x="260" y="8" width="120" height="34" rx="5"/><text x="320" y="25" text-anchor="middle" style="font-size:13px">Throwable</text><rect class="dg-cell-b" x="50" y="76" width="120" height="34" rx="5"/><text class="dg-t-b" x="110" y="93" text-anchor="middle" style="font-size:13px">Error</text><rect class="dg-cell-a" x="350" y="76" width="120" height="34" rx="5"/><text class="dg-t-a" x="410" y="93" text-anchor="middle" style="font-size:13px">Exception</text><rect class="dg-cell-a" x="210" y="146" width="190" height="34" rx="5"/><text class="dg-t-a" x="305" y="163" text-anchor="middle" style="font-size:13px">IOException, SQLException</text><rect class="dg-cell-b" x="445" y="146" width="150" height="34" rx="5"/><text class="dg-t-b" x="520" y="163" text-anchor="middle" style="font-size:13px">RuntimeException</text><rect class="dg-cell-b" x="35" y="146" width="150" height="52" rx="5"/><text class="dg-t-b" x="110" y="163" text-anchor="middle" style="font-size:13px">OutOfMemoryError</text><text class="dg-t-b" x="110" y="182" text-anchor="middle" style="font-size:13px">StackOverflowError</text><rect class="dg-cell-b" x="390" y="200" width="245" height="84" rx="5"/><text class="dg-t-b" x="512" y="213" text-anchor="middle" style="font-size:12.5px">NullPointerException</text><text class="dg-t-b" x="512" y="232.5" text-anchor="middle" style="font-size:12.5px">ArithmeticException</text><text class="dg-t-b" x="512" y="252" text-anchor="middle" style="font-size:12.5px">ArrayIndexOutOfBoundsException</text><text class="dg-t-b" x="512" y="271.5" text-anchor="middle" style="font-size:12.5px">IllegalArgumentException</text></svg><ul class="dg-legend"><li><span class="dg-swatch a"></span>checked</li><li><span class="dg-swatch b"></span>unchecked</li></ul><figcaption>Everything that can be thrown in Java. To decide whether a class is checked, walk up: if you pass RuntimeException or Error, it is unchecked.</figcaption></figure>

| | Checked exceptions | Unchecked exceptions |
|---|---|---|
| Which | `Exception` and subclasses, except `RuntimeException` | `RuntimeException`, `Error` and their subclasses |
| Compiler rule | **Must** be caught or declared with `throws` | No requirement |
| Typically mean | Recoverable conditions outside the program's control (missing file, network down) | Programming bugs (null reference, bad index) |

**How to tell them apart:** ask "could careful code have prevented this?" A null reference: yes, check first, so it is unchecked. A file that someone deleted a second ago: no, so it is checked, and the compiler makes you plan for it.

```java
// "throws" warns the caller: this method may fail with an IOException.
// The caller must catch it or declare it too.
void readConfig() throws IOException {
    String text = Files.readString(Path.of("config.txt"));
    System.out.println(text);
}
```

`throw` raises an exception; `throws` (in a method signature) declares that a method may raise one.

C++ has no checked exceptions; `noexcept` marks functions that promise not to throw.

## 5. Custom exceptions

```java
// Extends Exception, so it is a checked exception
class InsufficientFundsException extends Exception {

    // Extra information for whoever catches it
    private final double shortfall;

    InsufficientFundsException(double shortfall) {
        super("Short by " + shortfall);    // text for getMessage()
        this.shortfall = shortfall;
    }

    double getShortfall() {
        return shortfall;
    }
}

// Inside the Account class:
void withdraw(double amount) throws InsufficientFundsException {
    if (amount > balance) {
        throw new InsufficientFundsException(amount - balance);
    }
    balance -= amount;
}
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,694px)" class="dg" viewBox="0 0 620 160" role="img" aria-labelledby="oop-custom-t"><title id="oop-custom-t">withdraw(900) with a balance of 500 throws an exception object carrying the shortfall 400.</title><defs><marker id="ah-oop-custom" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-custom-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-custom-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line-b" x1="145" y1="60" x2="218" y2="60" marker-end="url(#ah-oop-custom-b)"/><line class="dg-line-b" x1="420" y1="60" x2="483" y2="60" marker-end="url(#ah-oop-custom-b)"/><rect class="dg-cell-a" x="5" y="40" width="140" height="40" rx="5"/><text class="dg-t-a" x="75.0" y="60.0" text-anchor="middle" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:13px">withdraw(900)</text><text class="dg-t-muted" x="75" y="98" text-anchor="middle" style="font-size:13px">balance is 500</text><rect class="dg-cell" x="220" y="15" width="200" height="82" rx="4"/><rect class="dg-cell-b" x="220" y="15" width="200" height="30" rx="4"/><text class="dg-t-b" x="320" y="30" text-anchor="middle" style="font-size:14px">exception object</text><text class="" x="230" y="60.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">"Short by 400.0"</text><text class="dg-t-b" x="230" y="81.5" text-anchor="start" style="font-family:var(--__sl-font-mono);font-variant-ligatures:none;font-size:12.5px">shortfall = 400.0</text><text class="dg-t-b" x="181" y="46" text-anchor="middle" style="font-size:13px">throw</text><rect class="dg-cell-c" x="485" y="40" width="130" height="40" rx="5"/><text class="dg-t-c" x="550" y="60" text-anchor="middle">catch</text><text class="dg-t-muted" x="320" y="120" text-anchor="middle" style="font-size:13px">built like any other object</text><text class="dg-t-muted" x="550" y="98" text-anchor="middle" style="font-size:13px">reads both values</text><text class="dg-t-c" x="310" y="148" text-anchor="middle" style="font-size:14px">the balance is still 500</text></svg><figcaption>An exception is an ordinary object that travels. Whatever you store in it arrives at the catch block.</figcaption></figure>

**Trace:** with a balance of 500, `withdraw(900)` throws before the balance changes. The catcher can read `e.getMessage()`, which is `Short by 400.0`, or use the number itself from `e.getShortfall()`. Carrying useful data is the main reason to write your own exception class.

In C++, derive from `std::exception` (or `std::runtime_error`) and override `what()`.

## 6. Releasing resources safely

**Java try-with-resources** closes anything implementing `AutoCloseable`, even if an exception occurs:

```java
// The resource is opened inside the round brackets
try (BufferedReader r =
         new BufferedReader(new FileReader("data.txt"))) {

    System.out.println(r.readLine());

}   // r.close() is called here automatically, even after an exception
```

<figure class="diagram"><svg style="--dg-min:460px;max-width:min(100%,672px)" class="dg" viewBox="0 0 600 150" role="img" aria-labelledby="oop-twr-t"><title id="oop-twr-t">The file is closed both when reading works and when it fails.</title><defs><marker id="ah-oop-twr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-twr-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-a" d="M0,0 L10,5 L0,10 z"/></marker><marker id="ah-oop-twr-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="dg-head-b" d="M0,0 L10,5 L0,10 z"/></marker></defs><line class="dg-line" x1="185" y1="30" x2="218" y2="30" marker-end="url(#ah-oop-twr)"/><line class="dg-line" x1="315" y1="30" x2="348" y2="30" marker-end="url(#ah-oop-twr)"/><line class="dg-line" x1="445" y1="30" x2="478" y2="30" marker-end="url(#ah-oop-twr)"/><line class="dg-line" x1="185" y1="100" x2="218" y2="100" marker-end="url(#ah-oop-twr)"/><line class="dg-line-b" x1="315" y1="100" x2="348" y2="100" marker-end="url(#ah-oop-twr-b)"/><line class="dg-line" x1="445" y1="100" x2="478" y2="100" marker-end="url(#ah-oop-twr)"/><text class="dg-t-strong" x="70" y="30" text-anchor="end" style="font-size:14px">all well</text><rect class="dg-cell-a" x="90" y="10" width="95" height="40" rx="5"/><text class="dg-t-a" x="137.5" y="30" text-anchor="middle" style="font-size:14px">open</text><rect class="dg-cell-a" x="220" y="10" width="95" height="40" rx="5"/><text class="dg-t-a" x="267.5" y="30" text-anchor="middle" style="font-size:14px">read</text><rect class="dg-cell-c" x="350" y="10" width="95" height="40" rx="5"/><text class="dg-t-c" x="397.5" y="30" text-anchor="middle" style="font-size:14px">close</text><rect class="dg-cell" x="480" y="10" width="95" height="40" rx="5"/><text x="527.5" y="30" text-anchor="middle" style="font-size:14px">go on</text><text class="dg-t-strong" x="70" y="100" text-anchor="end" style="font-size:14px">error</text><rect class="dg-cell-a" x="90" y="80" width="95" height="40" rx="5"/><text class="dg-t-a" x="137.5" y="100" text-anchor="middle" style="font-size:14px">open</text><rect class="dg-cell-b" x="220" y="80" width="95" height="40" rx="5"/><text class="dg-t-b" x="267.5" y="100" text-anchor="middle" style="font-size:14px">read fails</text><rect class="dg-cell-c" x="350" y="80" width="95" height="40" rx="5"/><text class="dg-t-c" x="397.5" y="100" text-anchor="middle" style="font-size:14px">close</text><rect class="dg-cell-b" x="480" y="80" width="95" height="40" rx="5"/><text class="dg-t-b" x="527.5" y="100" text-anchor="middle" style="font-size:14px">catch</text><text class="dg-t-c" x="397" y="138" text-anchor="middle" style="font-size:13px">closed on both paths</text></svg><figcaption>try-with-resources and RAII give the same guarantee: there is no path that leaves the block without closing the file.</figcaption></figure>

**Order of events:** with two resources `x` and `y`, they open as x, y and close as **y, x**. If the body throws, both are closed **before** the `catch` block runs, and `finally` comes last.

**C++ RAII:** the resource is owned by a local object whose destructor releases it.

```cpp
{
    std::ifstream file("data.txt");        // opened in the constructor
    std::string line;
    std::getline(file, line);
}                                           // closed in the destructor, even if an exception is thrown
```

## 7. Good practice

- Throw exceptions for **exceptional** situations, not for normal control flow.
- Catch an exception only where you can do something useful with it; otherwise let it propagate.
- Never swallow exceptions silently with an empty `catch`.
- In C++, throw by value and catch by (const) reference, which avoids slicing and copies.
- Include useful context in exception messages.

**Why catch by reference?** Throw `std::runtime_error("bad")` and write `catch (std::exception e)`: the copy is sliced, and with GCC `e.what()` prints `std::exception` instead of `bad`. With `const std::exception &e` you get `bad`.

## Summary

- `throw` signals an error; it propagates up the stack until a matching `catch`; uncaught exceptions end the program.
- Order catch blocks from specific to general; `finally` (Java) always runs.
- Stack unwinding runs C++ destructors, which is how RAII guarantees clean-up.
- Java checked exceptions must be caught or declared with `throws`; unchecked ones (`RuntimeException`) need not be.
- Custom exceptions extend `Exception` (Java) or `std::exception` (C++); use try-with-resources or RAII for resources.

## Check yourself

<details>
<summary>Does finally run if the try block executes a return statement?</summary>

Yes. The `finally` block runs before the method actually returns. (Only something like `System.exit()` or the JVM crashing prevents it.)
</details>

<details>
<summary>Is NullPointerException checked or unchecked?</summary>

Unchecked: it extends `RuntimeException`, so the compiler does not require it to be caught or declared.
</details>

<details>
<summary>What is the difference between throw and throws in Java?</summary>

`throw` is a statement that raises an exception object. `throws` appears in a method signature to declare which checked exceptions the method may raise.
</details>
