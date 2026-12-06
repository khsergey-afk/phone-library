---
тип: полный текст
область: Паттерны
конспект: "[[Паттерны/конспекты/Gamma и др. — Design Patterns]]"
оригинал: "[[Академическая литература/Паттерны/оригиналы/gof_design_patterns_1994.pdf]]"
извлечение: текстовый слой PDF
язык: en
лицензия: "платная книга или статья; личный экземпляр владельца"
статус_лицензии: "текст для личного пользования; за пределы библиотеки не выносить"
версия: "машинное извлечение 21.11.2026; не вычитка"
---

# Gamma и др. — Design Patterns — полный текст, часть 2 из 2

> [!warning] Это машинное извлечение, а не вычитка
> Текст получен автоматически. В сканах возможны ошибки распознавания, в старых изданиях — склейки строк.
> Цитировать следует по PDF [[Академическая литература/Паттерны/оригиналы/gof_design_patterns_1994.pdf]]; сжатый разбор — [[Паттерны/конспекты/Gamma и др. — Design Patterns]].
> Книга разбита на части из-за размера; нумерация страниц сквозная.



## стр. 286

In each of these examples, notice how the Command pattern decouples
the object that invokes the operation from the one having the knowledge
to perform it. This gives us a lot of flexibility in designing our user
interface. An application can provide both a menu and a push button
interface to a feature just by making the menu and the push button share
an instance of the same concrete Command subclass. We can replace
commands dynamically, which would be useful for implementing
context-sensitive menus. We can also support command scripting by
composing commands into larger ones. All of this is possible because the
object that issues a request only needs to know how to issue it; it doesn’t
need to know how the request will be carried out.
Applicability
Use the Command pattern when you want to
• parameterize objects by an action to perform, as Menultem objects
did above. You can express such parameterization in a procedural
language with a callback function, that is, a function that’s
registered somewhere to be called at a later point. Commands are an
object-oriented replacement for callbacks.
• specify, queue, and execute requests at different times. A Command
object can have a lifetime independent of the original request. If the
receiver of a request can be represented in an address space-


## стр. 287

independent way, then you can transfer a command object for the
request to a different process and fulfill the request there.
• support undo. The Command’s Execute operation can store state for
reversing its effects in the command itself. The Command interface
must have an added Unexecute operation that reverses the effects of
a previous call to Execute. Executed commands are stored in a
history list. Unlimited-level undo and redo is achieved by traversing
this list backwards and forwards calling Unexecute and Execute,
respectively.
• support logging changes so that they can be reapplied in case of a
system crash. By augmenting the Command interface with load and
store operations, you can keep a persistent log of changes.
Recovering from a crash involves reloading logged commands from
disk and reexecuting them with the Execute operation.
• structure a system around high-level operations built on primitives
operations. Such a structure is common in information systems that
support transactions. A transaction encapsulates a set of changes to
data. The Command pattern offers a way to model transactions.
Commands have a common interface, letting you invoke all
transactions the same way. The pattern also makes it easy to extend
the system with new transactions.
Structure
Participants
• Command
– declares an interface for executing an operation.
• ConcreteCommand (PasteCommand, OpenCommand)
– defines a binding between a Receiver object and an action.


## стр. 288

– implements Execute by invoking the corresponding operation(s)
on Receiver.
• Client (Application)
– creates a ConcreteCommand object and sets its receiver.
• Invoker (Menultem)
– asks the command to carry out the request.
• Receiver (Document, Application)
– knows how to perform the operations associated with carrying
out a request. Any class may serve as a Receiver.
Collaborations
• The client creates a ConcreteCommand object and specifies its
receiver.
• An Invoker object stores the ConcreteCommand object.
• The invoker issues a request by calling Execute on the command.
When commands are undoable, ConcreteCommand stores state for
undoing the command prior to invoking Execute.
• The ConcreteCommand object invokes operations on its receiver to
carry out the request.
The following diagram shows the interactions between these objects. It
illustrates how Command decouples the invoker from the receiver (and
the request it carries out).


## стр. 289

Consequences
The Command pattern has the following consequences:
1. Command decouples the object that invokes the operation from the
one that knows how to perform it.
2. Commands are first-class objects. They can be manipulated and
extended like any other object.
3. You can assemble commands into a composite command. An
example is the MacroCommand class described earlier. In general,
composite commands are an instance of the Composite (163)
pattern.
4. It’s easy to add new Commands, because you don’t have to change
existing classes.
Implementation
Consider the following issues when implementing the Command pattern:
1. How intelligent should a command be? A command can have a wide
range of abilities. At one extreme it merely defines a binding
between a receiver and the actions that carry out the request. At the
other extreme it implements everything itself without delegating to a
receiver at all. The latter extreme is useful when you want to define
commands that are independent of existing classes, when no suitable
receiver exists, or when a command knows its receiver implicitly.
For example, a command that creates another application window
may be just as capable of creating the window as any other object.
Somewhere in between these extremes are commands that have
enough knowledge to find their receiver dynamically.
2. Supporting undo and redo. Commands can support undo and redo
capabilities if they provide a way to reverse their execution (e.g., an
Unexecute or Undo operation). A ConcreteCommand class might
need to store additional state to do so. This state can include
• the Receiver object, which actually carries out operations in
response to the request,
• the arguments to the operation performed on the receiver, and
• any original values in the receiver that can change as a result of
handling the request. The receiver must provide operations that
let the command return the receiver to its prior state.


## стр. 290

To support one level of undo, an application needs to store only the
command that was executed last. For multiple-level undo and redo,
the application needs a history list of commands that have been
executed, where the maximum length of the list determines the
number of undo/redo levels. The history list stores sequences of
commands that have been executed. Traversing backward through
the list and reverse-executing commands cancels their effect;
traversing forward and executing commands reexecutes them.
An undoable command might have to be copied before it can be
placed on the history list. That’s because the command object that
carried out the original request, say, from a Menultem, will perform
other requests at later times. Copying is required to distinguish
different invocations of the same command if its state can vary
across invocations.
For example, a DeleteCommand that deletes selected objects must
store different sets of objects each time it’s executed. Therefore the
DeleteCommand object must be copied following execution, and the
copy is placed on the history list. If the command’s state never
changes on execution, then copying is not required—only a
reference to the command need be placed on the history list.
Commands that must be copied before being placed on the history
list act as prototypes (see Prototype (117)).
3. Avoiding error accumulation in the undo process. Hysteresis can be
a problem in ensuring a reliable, semantics-preserving undo/redo
mechanism. Errors can accumulate as commands are executed,
unexecuted, and reexecuted repeatedly so that an application’s state
eventually diverges from original values. It may be necessary
therefore to store more information in the command to ensure that
objects are restored to their original state. The Memento (283)
pattern can be applied to give the command access to this
information without exposing the internals of other objects.
4. Using C++ templates. For commands that (1) aren’t undoable and
(2) don’t require arguments, we can use C++ templates to avoid
creating a Command subclass for every kind of action and receiver.
We show how to do this in the Sample Code section.
Sample Code


## стр. 291

The C++ code shown here sketches the implementation of the Command
classes in the Motivation section. We’ll define OpenCommand, PasteCommand, and
MacroCommand. First the abstract Command class:
OpenCommand opens a document whose name is supplied by the user. An
OpenCommand must be passed an Application object in its constructor. AskUser is an
implementation routine that prompts the user for the name of the
document to open.


## стр. 292

A PasteCommand must be passed a Document object as its receiver. The receiver is
given as a parameter to PasteCommand’s constructor.
For simple commands that aren’t undoable and don’t require arguments,
we can use a class template to parameterize the command’s receiver.
We’ll define a template subclass SimpleCommand for such commands. SimpleCommand
is parameterized by the Receiver type and maintains a binding between a
receiver object and an action stored as a pointer to a member function.


## стр. 293

The constructor stores the receiver and the action in the corresponding
instance variables. Execute simply applies the action to the receiver.
To create a command that calls Action on an instance of class MyClass, a client
simply writes
Keep in mind that this solution only works for simple commands. More
complex commands that keep track of not only their receivers but also
arguments and/or undo state require a Command subclass.
A MacroCommand manages a sequence of subcommands and provides
operations for adding and removing subcommands. No explicit receiver
is required, because the subcommands already define their receiver.
The key to the MacroCommand is its Execute member function. This traverses all
the subcommands and performs Execute on each of them.


## стр. 294

Note that should the MacroCommand implement an Unexecute operation, then its
subcommands must be unexecuted in reverse order relative to Execute’s
implementation.
Finally, MacroCommand must provide operations to manage its subcommands.
The MacroCommand is also responsible for deleting its subcommands.
Known Uses
Perhaps the first example of the Command pattern appears in a paper by
Lieberman [Lie85]. MacApp [App89] popularized the notion of
commands for implementing undoable operations. ET++ [WGM88],
Interviews [LCI+92], and Unidraw [VL90] also define classes that follow
the Command pattern. Interviews defines an Action abstract class that
provides command functionality. It also defines an ActionCallback
template, parameterized by action method, that can instantiate command
subclasses automatically.
The THINK class library [Sym93b] also uses commands to support
undoable actions. Commands in THINK are called “Tasks.” Task objects
are passed along a Chain of Responsibility (223) for consumption.
Unidraw’s command objects are unique in that they can behave like
messages. A Unidraw command may be sent to another object for
interpretation, and the result of the interpration varies with the receiving


## стр. 295

object. Moreover, the receiver may delegate the interpretation to another
object, typically the receiver’s parent in a larger structure as in a Chain
of Responsibility. The receiver of a Unidraw command is thus computed
rather than stored. Unidraw’s interpretation mechanism depends on run-
time type information.
Coplien describes how to implement functors, objects that are functions,
in C++ [Cop92]. He achieves a degree of transparency in their use by
overloading the function call operator (operator()). The Command pattern is
different; its focus is on maintaining a binding between a receiver and a
function (i.e., action), not just maintaining a function.
Related Patterns
A Composite (163) can be used to implement MacroCommands.
A Memento (283) can keep state the command requires to undo its
effect.
A command that must be copied before being placed on the history list
acts as a Prototype (117).
Ciass Behavioral: Interpreter
Intent
Given a language, define a represention for its grammar along with an
interpreter that uses the representation to interpret sentences in the
language.
Motivation
If a particular kind of problem occurs often enough, then it might be
worthwhile to express instances of the problem as sentences in a simple
language. Then you can build an interpreter that solves the problem by
interpreting these sentences.
For example, searching for strings that match a pattern is a common
problem. Regular expressions are a standard language for specifying
patterns of strings. Rather than building custom algorithms to match each
pattern against strings, search algorithms could interpret a regular
expression that specifies a set of strings to match.


## стр. 296

The Interpreter pattern describes how to define a grammar for simple
languages, represent sentences in the language, and interpret these
sentences. In this example, the pattern describes how to define a
grammar for regular expressions, represent a particular regular
expression, and how to interpret that regular expression.
Suppose the following grammar defines the regular expressions:
The symbol expression is the start symbol, and literal is a terminal symbol
defining simple words
The Interpreter pattern uses a class to represent each grammar rule.
Symbols on the right-hand side of the rule are instance variables of these
classes. The grammar above is represented by five classes: an abstract
class RegularExpression and its four subclasses LiteralExpression,
AlternationExpression, SequenceExpression, and RepetitionExpression.
The last three classes define variables that hold subexpressions.
Every regular expression defined by this grammar is represented by an
abstract syntax tree made up of instances of these classes. For example,
the abstract syntax tree


## стр. 297

represents the regular expression
raining & (dogs | cats) *
We can create an interpreter for these regular expressions by defining the
Interpret operation on each subclass of RegularExpression. Interpret
takes as an argument the context in which to interpret the expression.
The context contains the input string and information on how much of it
has been matched so far. Each subclass of RegularExpression
implements Interpret to match the next part of the input string based on
the current context. For example,
• LiteralExpression will check if the input matches the literal it
defines,
• AlternationExpression will check if the input matches any of its
alternatives,
• RepetitionExpression will check if the input has multiple copies of
expression it repeats,
and so on.


## стр. 298

Applicability
Use the Interpreter pattern when there is a language to interpret, and you
can represent statements in the language as abstract syntax trees. The
Interpreter pattern works best when
• the grammar is simple. For complex grammars, the class hierarchy
for the grammar becomes large and unmanageable. Tools such as
parser generators are a better alternative in such cases. They can
interpret expressions without building abstract syntax trees, which
can save space and possibly time.
• efficiency is not a critical concern. The most efficient interpreters are
usually not implemented by interpreting parse trees directly but by
first translating them into another form. For example, regular
expressions are often transformed into state machines. But even
then, the translator can be implemented by the Interpreter pattern,
so the pattern is still applicable.
Structure
Participants
• AbstractExpression (RegularExpression)
– declares an abstract Interpret operation that is common to all
nodes in the abstract syntax tree.
• TerminalExpression (LiteralExpression)


## стр. 299

– implements an Interpret operation associated with terminal
symbols in the grammar.
– an instance is required for every terminal symbol in a sentence.
• NonterminalExpression (AlternationExpression,
RepetitionExpression, SequenceExpressions)
– one such class is required for every rule R ::= R1R2...Rn in the
grammar.
– maintains instance variables of type AbstractExpression for each
of the symbols R1 through Rn.
– implements an Interpret operation for nonterminal symbols in the
grammar. Interpret typically calls itself recursively on the
variables representing R1 through Rn.
• Context
– contains information that’s global to the interpreter.
• Client
– builds (or is given) an abstract syntax tree representing a
particular sentence in the language that the grammar defines. The
abstract syntax tree is assembled from instances of the
NonterminalExpression and TerminalExpression classes.
– invokes the Interpret operation.
Collaborations
• The client builds (or is given) the sentence as an abstract syntax tree
of NonterminalExpression and TerminalExpression instances. Then
the client initializes the context and invokes the Interpret operation.
• Each NonterminalExpression node defines Interpret in terms of
Interpret on each subexpression. The Interpret operation of each
TerminalExpression defines the base case in the recursion.
• The Interpret operations at each node use the context to store and
access the state of the interpreter.
Consequences
The Interpreter pattern has the following benefits and liabilities:
1. It’s easy to change and extend the grammar. Because the pattern
uses classes to represent grammar rules, you can use inheritance to


## стр. 300

change or extend the grammar. Existing expressions can be modified
incrementally, and new expressions can be defined as variations on
old ones.
2. Implementing the grammar is easy, too. Classes defining nodes in
the abstract syntax tree have similar implementations. These classes
are easy to write, and often their generation can be automated with a
compiler or parser generator.
3. Complex grammars are hard to maintain. The Interpreter pattern
defines at least one class for every rule in the grammar (grammar
rules defined using BNF may require multiple classes). Hence
grammars containing many rules can be hard to manage and
maintain. Other design patterns can be applied to mitigate the
problem (see Implementation). But when the grammar is very
complex, other techniques such as parser or compiler generators are
more appropriate.
4. Adding new ways to interpret expressions. The Interpreter pattern
makes it easier to evaluate an expression in a new way. For example,
you can support pretty printing or type-checking an expression by
defining a new operation on the expression classes. If you keep
creating new ways of interpreting an expression, then consider using
the Visitor (331) pattern to avoid changing the grammar classes.
Implementation
The Interpreter and Composite (163) patterns share many
implementation issues. The following issues are specific to Interpreter:
1. Creating the abstract syntax tree. The Interpreter pattern doesn’t
explain how to create an abstract syntax tree. In other words, it
doesn’t address parsing. The abstract syntax tree can be created by a
table-driven parser, by a hand-crafted (usually recursive descent)
parser, or directly by the client.
2. Defining the Interpret operation. You don’t have to define the
Interpret operation in the expression classes. If it’s common to create
a new interpreter, then it’s better to use the Visitor (331) pattern to
put Interpret in a separate “visitor” object. For example, a grammar
for a programming language will have many operations on abstract
syntax trees, such as as type-checking, optimization, code
generation, and so on. It will be more likely to use a visitor to avoid
defining these operations on every grammar class.


## стр. 301

3. Sharing terminal symbols with the Flyweight pattern. Grammars
whose sentences contain many occurrences of a terminal symbol
might benefit from sharing a single copy of that symbol. Grammars
for computer programs are good examples—each program variable
will appear in many places throughout the code. In the Motivation
example, a sentence can have the terminal symbol dog (modeled by
the LiteralExpression class) appearing many times.
Terminal nodes generally don’t store information about their
position in the abstract syntax tree. Parent nodes pass them whatever
context they need during interpretation. Hence there is a distinction
between shared (intrinsic) state and passed-in (extrinsic) state, and
the Flyweight (195) pattern applies.
For example, each instance of LiteralExpression for dog receives a
context containing the substring matched so far. And every such
LiteralExpression does the same thing in its Interpret operation—it
checks whether the next part of the input contains a dog—no matter
where the instance appears in the tree.
Sample Code
Here are two examples. The first is a complete example in Smalltalk for
checking whether a sequence matches a regular expression. The second
is a C++ program for evaluating Boolean expressions.
The regular expression matcher tests whether a string is in the language
defined by the regular expression. The regular expression is defined by
the following grammar:
This grammar is a slight modification of the Motivation example. We
changed the concrete syntax of regular expressions a little, because
symbol "*" can’t be a postfix operation in Smalltalk. So we use repeat
instead. For example, the regular expression
(('dog ' | 'cat ') repeat & 'weather')
matches the input string "dog dog cat weather".


## стр. 302

To implement the matcher, we define the five classes described on page
243. The class SequenceExpression has instance variables expression1 and expression2 for
its children in the abstract syntax tree. AlternationExpression stores its
alternatives in the instance variables alternativel and alternative2, while
RepetitionExpression holds the expression it repeats in its repetition instance
variable. LiteralExpression has a components instance variable that holds a
list of objects (probably characters). These represent the literal string that
must match the input sequence.
The match: operation implements an interpreter for the regular expression.
Each of the classes defining the abstract syntax tree implements this
operation. It takes inputState as an argument representing the current state of
the matching process, having read part of the input string.
This current state is characterized by a set of input streams representing
the set of inputs that the regular expression could have accepted so far.
(This is roughly equivalent to recording all states that the equivalent
finite state automata would be in, having recognized the input stream to
this point).
The current state is most important to the repeat operation. For example, if
the regular expression were
'a' repeat
then the interpreter could match "a", "aa", "aaa", and so on. If it were
'a' repeat & 'be'
then it could match "abc", "aabc", "aaabc", and so on. But if the regular
expression were
'a' repeat & 'abc'
then matching the input "aabc" against the subexpression "'a' repeat" would
yield two input streams, one having matched one character of the input,
and the other having matched two characters. Only the stream that has
accepted one character will match the remaining "abc".
Now we consider the definitions of match: for each class defining the
regular expression. The definition for SequenceExpression matches each of its
subexpressions in sequence. Usually it will eliminate input streams from
its inputState.
An AlternationExpression will return a state that consists of the union of states
from either alternative. The definition of match: for AlternationExpression is


## стр. 303

The match: operation for RepetitionExpression tries to find as many states that
could match as possible:
Its output state usually contains more states than its input state, because a
RepetitionExpression can match one, two, or many occurrences of repetition on the
input state. The output states represent all these possibilities, allowing
subsequent elements of the regular expression to decide which state is
the correct one.
Finally, the definition of match: for LiteralExpression tries to match its
components against each possible input stream. It keeps only those input
streams that have a match:
The nextAvailable: message advances the input stream. This is the only match:
operation that advances the stream. Notice how the state that’s returned
contains a copy of the input stream, thereby ensuring that matching a


## стр. 304

literal never changes the input stream. This is important because each
alternative of an AlternationExpression should see identical copies of the input
stream.
Now that we’ve defined the classes that make up an abstract syntax tree,
we can describe how to build it. Rather than write a parser for regular
expressions, we’ll define some operations on the RegularExpression classes so
that evaluating a Smalltalk expression will produce an abstract syntax
tree for the corresponding regular expression. That lets us use the built-in
Smalltalk compiler as if it were a parser for regular expressions.
To build the abstract syntax tree, we’ll need to define "|", "repeat", and "&" as
operations on RegularExpression. These operations are defined in class
RegularExpression like this:
The asRExp operation will convert literals into RegularExpressions. These
operations are defined in class String:


## стр. 305

If we defined these operations higher up in the class hierarchy (Sequenceable-
Collection in Smalltalk-80, IndexedCollection in Smalltalk/V), then they would
also be defined for classes such as Array and OrderedCollection. This would let
regular expressions match sequences of any kind of object.
The second example is a system for manipulating and evaluating
Boolean expressions implemented in C++. The terminal symbols in this
language are Boolean variables, that is, the constants true and false.
Nonterminal symbols represent expressions containing the operators and,
or, and not. The grammar is defined as follows1:
1For simplicity, we ignore operator precedence and assume it’s the responsibility of whichever object constructs the
syntax tree.
We define two operations on Boolean expressions. The first, Evaluate,
evaluates a Boolean expression in a context that assigns a true or false
value to each variable. The second operation, Replace, produces a new
Boolean expression by replacing a variable with an expression. Replace
shows how the Interpreter pattern can be used for more than just
evaluating expressions. In this case, it manipulates the expression itself.
We give details of just the BooleanExp, VariableExp, and AndExp classes here. Classes
OrExp and NotExp are similar to AndExp. The Constant class represents the Boolean
constants.
BooleanExp defines the interface for all classes that define a Boolean
expression:
The class Context defines a mapping from variables to Boolean values,
which we represent with the C++ constants true and false. Context has the
following interface:


## стр. 306

A VariableExp represents a named variable:
The constructor takes the variable’s name as an argument:
Evaluating a variable returns its value in the current context.
Copying a variable returns a new VariableExp:
To replace a variable with an expression, we check to see if the variable
has the same name as the one it is passed as an argument:


## стр. 307

An AndExp represents an expression made by ANDing two Boolean
expressions together.
Evaluating an AndExp evaluates its operands and returns the logical “and” of
the results.
An AndExp implements Copy and Replace by making recursive calls on its
operands:


## стр. 308

Now we can define the Boolean expression
(true and x) or (y and (not x))
and evaluate it for a given assignment of true or false to the variables x and
y:
The expression evaluates to true for this assignment to x and y. We can
evaluate the expression with a different assignment to the variables
simply by changing the context.
Finally, we can replace the variable y with a new expression and then
reevaluate it:


## стр. 309

This example illustrates an important point about the Interpreter pattern:
many kinds of operations can “interpret” a sentence. Of the three
operations defined for BooleanExp, Evaluate fits our idea of what an interpreter
should do most closely—that is, it interprets a program or expression and
returns a simple result.
However, Replace can be viewed as an interpreter as well. It’s an interpreter
whose context is the name of the variable being replaced along with the
expression that replaces it, and whose result is a new expression. Even
Copy can be thought of as an interpreter with an empty context. It may
seem a little strange to consider Replace and Copy to be interpreters, because
these are just basic operations on trees. The examples in Visitor (331)
illustrate how all three operations can be refactored into a separate
“interpreter” visitor, thus showing that the similarity is deep.
The Interpreter pattern is more than just an operation distributed over a
class hierarchy that uses the Composite (163) pattern. We consider Evaluate
an interpreter because we think of the BooleanExp class hierarchy as
representing a language. Given a similar class hierarchy for representing
automotive part assemblies, it’s unlikely we’d consider operations like
Weight and Copy as interpreters even though they are distributed over a class
hierarchy that uses the Composite pattern—we just don’t think of
automotive parts as a language. It’s a matter of perspective; if we started
publishing grammars of automotive parts, then we could consider
operations on those parts to be ways of interpreting the language.
Known Uses
The Interpreter pattern is widely used in compilers implemented with
object-oriented languages, as the Smalltalk compilers are. SPECTalk
uses the pattern to interpret descriptions of input file formats [Sza92].
The QOCA constraint-solving toolkit uses it to evaluate constraints
[HHMV92].
Considered in its most general form (i.e., an operation distributed over a
class hierarchy based on the Composite pattern), nearly every use of the


## стр. 310

Composite pattern will also contain the Interpreter pattern. But the
Interpreter pattern should be reserved for those cases in which you want
to think of the class hierarchy as defining a language.
Related Patterns
Composite (163): The abstract syntax tree is an instance of the
Composite pattern.
Flyweight (195) shows how to share terminal symbols within the
abstract syntax tree.
Iterator (257): The interpreter can use an Iterator to traverse the structure.
Visitor (331) can be used to maintain the behavior in each node in the
abstract syntax tree in one class.
Object Behavioral: Iterator
Intent
Provide a way to access the elements of an aggregate object sequentially
without exposing its underlying representation.
Also Known As
Cursor
Motivation
An aggregate object such as a list should give you a way to access its
elements without exposing its internal structure. Moreover, you might
want to traverse the list in different ways, depending on what you want
to accomplish. But you probably don’t want to bloat the List interface
with operations for different traversals, even if you could anticipate the
ones you will need. You might also need to have more than one traversal
pending on the same list.
The Iterator pattern lets you do all this. The key idea in this pattern is to
take the responsibility for access and traversal out of the list object and
put it into an iterator object. The Iterator class defines an interface for
accessing the list’s elements. An iterator object is responsible for keeping
track of the current element; that is, it knows which elements have been
traversed already.


## стр. 311

For example, a List class would call for a ListIterator with the following
relationship between them:
Before you can instantiate ListIterator, you must supply the List to
traverse. Once you have the ListIterator instance, you can access the
list’s elements sequentially. The CurrentItem operation returns the
current element in the list, First initializes the current element to the first
element, Next advances the current element to the next element, and
IsDone tests whether we’ve advanced beyond the last element—that is,
we’re finished with the traversal.
Separating the traversal mechanism from the List object lets us define
iterators for different traversal policies without enumerating them in the
List interface. For example, FilteringListIterator might provide access
only to those elements that satisfy specific filtering constraints.
Notice that the iterator and the list are coupled, and the client must know
that it is a list that’s traversed as opposed to some other aggregate
structure. Hence the client commits to a particular aggregate structure. It
would be better if we could change the aggregate class without changing
client code. We can do this by generalizing the iterator concept to
support polymorphic iteration.
As an example, let’s assume that we also have a SkipList implementation
of a list. A skiplist [Pug90] is a probabilistic data structure with
characteristics similar to balanced trees. We want to be able to write code
that works for both List and SkipList objects.
We define an AbstractList class that provides a common interface for
manipulating lists. Similarly, we need an abstract Iterator class that
defines a common iteration interface. Then we can define concrete
Iterator subclasses for the different list implementations. As a result, the
iteration mechanism becomes independent of concrete aggregate classes.


## стр. 312

The remaining problem is how to create the iterator. Since we want to
write code that’s independent of the concrete List subclasses, we cannot
simply instantiate a specific class. Instead, we make the list objects
responsible for creating their corresponding iterator. This requires an
operation like CreateIterator through which clients request an iterator
object.
CreateIterator is an example of a factory method (see Factory Method
(107)). We use it here to let a client ask a list object for the appropriate
iterator. The Factory Method approach give rise to two class hierarchies,
one for lists and another for iterators. The CreateIterator factory method
“connects” the two hierarchies.
Applicability
Use the Iterator pattern
• to access an aggregate object’s contents without exposing its internal
representation.
• to support multiple traversals of aggregate objects.
• to provide a uniform interface for traversing different aggregate
structures (that is, to support polymorphic iteration).
Structure


## стр. 313

Participants
• Iterator
– defines an interface for accessing and traversing elements.
• ConcreteIterator
– implements the Iterator interface.
– keeps track of the current position in the traversal of the
aggregate.
• Aggregate
– defines an interface for creating an Iterator object.
• ConcreteAggregate
– implements the Iterator creation interface to return an instance of
the proper ConcreteIterator.
Collaborations
• A ConcreteIterator keeps track of the current object in the aggregate
and can compute the succeeding object in the traversal.
Consequences
The Iterator pattern has three important consequences:
1. It supports variations in the traversal of an aggregate. Complex
aggregates may be traversed in many ways. For example, code
generation and semantic checking involve traversing parse trees.
Code generation may traverse the parse tree inorder or preorder.


## стр. 314

Iterators make it easy to change the traversal algorithm: Just replace
the iterator instance with a different one. You can also define Iterator
subclasses to support new traversals.
2. Iterators simplify the Aggregate interface. Iterator’s traversal
interface obviates the need for a similar interface in Aggregate,
thereby simplifying the aggregate’s interface.
3. More than one traversal can be pending on an aggregate. An
iterator keeps track of its own traversal state. Therefore you can
have more than one traversal in progress at once.
Implementation
Iterator has many implementation variants and alternatives. Some
important ones follow. The trade-offs often depend on the control
structures your language provides. Some languages (CLU [LG86], for
example) even support this pattern directly.
1. Who controls the iteration? A fundamental issue is deciding which
party controls the iteration, the iterator or the client that uses the
iterator. When the client controls the iteration, the iterator is called
an external iterator, and when the iterator controls it, the iterator is
an internal iterator.2 Clients that use an external iterator must
advance the traversal and request the next element explicitly from
the iterator. In contrast, the client hands an internal iterator an
operation to perform, and the iterator applies that operation to every
element in the aggregate.
2Booch refers to external and internal iterators as active and passive iterators, respectively [Boo94]. The terms “active”
and “passive” describe the role of the client, not the level of activity in the iterator.
External iterators are more flexible than internal iterators. It’s easy
to compare two collections for equality with an external iterator, for
example, but it’s practically impossible with internal iterators.
Internal iterators are especially weak in a language like C++ that
does not provide anonymous functions, closures, or continuations
like Smalltalk and CLOS. But on the other hand, internal iterators
are easier to use, because they define the iteration logic for you.
2. Who defines the traversal algorithm? The iterator is not the only
place where the traversal algorithm can be defined. The aggregate
might define the traversal algorithm and use the iterator to store just
the state of the iteration. We call this kind of iterator a cursor, since
it merely points to the current position in the aggregate. A client will


## стр. 315

invoke the Next operation on the aggregate with the cursor as an
argument, and the Next operation will change the state of the
cursor.3
3Cursors are a simple example of the Memento (283) pattern and share many of its implementation issues.
If the iterator is responsible for the traversal algorithm, then it’s easy
to use different iteration algorithms on the same aggregate, and it
can also be easier to reuse the same algorithm on different
aggregates. On the other hand, the traversal algorithm might need to
access the private variables of the aggregate. If so, putting the
traversal algorithm in the iterator violates the encapsulation of the
aggregate.
3. How robust is the iterator? It can be dangerous to modify an
aggregate while you’re traversing it. If elements are added or deleted
from the aggregate, you might end up accessing an element twice or
missing it completely. A simple solution is to copy the aggregate
and traverse the copy, but that’s too expensive to do in general.
A robust iterator ensures that insertions and removals won’t
interfere with traversal, and it does it without copying the aggregate.
There are many ways to implement robust iterators. Most rely on
registering the iterator with the aggregate. On insertion or removal,
the aggregate either adjusts the internal state of iterators it has
produced, or it maintains information internally to ensure proper
traversal.
Kofler provides a good discussion of how robust iterators are
implemented in ET++ [Kof93]. Murray discusses the
implementation of robust iterators for the USL
StandardComponents’ List class [Mur93].
4. Additional Iterator operations. The minimal interface to Iterator
consists of the operations First, Next, IsDone, and CurrentItem.4
Some additional operations might prove useful. For example,
ordered aggregates can have a Previous operation that positions the
iterator to the previous element. A SkipTo operation is useful for
sorted or indexed collections. SkipTo positions the iterator to an
object matching specific criteria.
4We can make this interface even smaller by merging Next, IsDone, and CurrentItem into a single operation that advances
to the next object and returns it. If the traversal is finished, then this operation returns a special value (0, for instance)
that marks the end of the iteration.
5. Using polymorphic iterators in C++. Polymorphic iterators have
their cost. They require the iterator object to be allocated


## стр. 316

dynamically by a factory method. Hence they should be used only
when there’s a need for polymorphism. Otherwise use concrete
iterators, which can be allocated on the stack.
Polymorphic iterators have another drawback: the client is
responsible for deleting them. This is error-prone, because it’s easy
to forget to free a heap-allocated iterator object when you’re finished
with it. That’s especially likely when there are multiple exit points in
an operation. And if an exception is triggered, the iterator object will
never be freed.
The Proxy (207) pattern provides a remedy. We can use a stack-
allocated proxy as a stand-in for the real iterator. The proxy deletes
the iterator in its destructor. Thus when the proxy goes out of scope,
the real iterator will get deallocated along with it. The proxy ensures
proper cleanup, even in the face of exceptions. This is an application
of the well-known C++ technique “resource allocation is
initialization” [ES90]. The Sample Code gives an example.
6. Iterators may have privileged access. An iterator can be viewed as
an extension of the aggregate that created it. The iterator and the
aggregate are tightly coupled. We can express this close relationship
in C++ by making the iterator a friend of its aggregate. Then you don’t
need to define aggregate operations whose sole purpose is to let
iterators implement traversal efficiently.
However, such privileged access can make defining new traversals
difficult, since it’ll require changing the aggregate interface to add
another friend. To avoid this problem, the Iterator class can include
protected operations for accessing important but publicly unavailable
members of the aggregate. Iterator subclasses (and only Iterator
subclasses) may use these protected operations to gain privileged
access to the aggregate.
7. Iterators for composites. External iterators can be difficult to
implement over recursive aggregate structures like those in the
Composite (163) pattern, because a position in the structure may
span many levels of nested aggregates. Therefore an external iterator
has to store a path through the Composite to keep track of the
current object. Sometimes it’s easier just to use an internal iterator. It
can record the current position simply by calling itself recursively,
thereby storing the path implicitly in the call stack.


## стр. 317

If the nodes in a Composite have an interface for moving from a
node to its siblings, parents, and children, then a cursor-based
iterator may offer a better alternative. The cursor only needs to keep
track of the current node; it can rely on the node interface to traverse
the Composite.
Composites often need to be traversed in more than one way.
Preorder, postorder, inorder, and breadth-first traversals are
common. You can support each kind of traversal with a different
class of iterator.
8. Null iterators. A NullIterator is a degenerate iterator that’s helpful
for handling boundary conditions. By definition, a NullIterator is
always done with traversal; that is, its IsDone operation always
evaluates to true.
NullIterator can make traversing tree-structured aggregates (like
Composites) easier. At each point in the traversal, we ask the current
element for an iterator for its children. Aggregate elements return a
concrete iterator as usual. But leaf elements return an instance of
NullIterator. That lets us implement traversal over the entire
structure in a uniform way.
Sample Code
We’ll look at the implementation of a simple List class, which is part of
our foundation library (Appendix C). We’ll show two Iterator
implementations, one for traversing the List in front-to-back order, and
another for traversing back-to-front (the foundation library supports only
the first one). Then we show how to use these iterators and how to avoid
committing to a particular implementation. After that, we change the
design to make sure iterators get deleted properly. The last example
illustrates an internal iterator and compares it to its external counterpart.
1. List and Iterator interfaces. First let’s look at the part of the List
interface that’s relevant to implementing iterators. Refer to
Appendix C for the full interface.


## стр. 318

The List class provides a reasonably efficient way to support iteration
through its public interface. It’s sufficient to implement both
traversals. So there’s no need to give iterators privileged access to
the underlying data structure; that is, the iterator classes are not
friends of List. To enable transparent use of the different traversals
we define an abstract Iterator class, which defines the iterator
interface.
2. Iterator subclass implementations. ListIterator is a subclass of Iterator.


## стр. 319

The implementation of ListIterator is straightforward. It stores the List
along with an index _current into the list:
First positions the iterator to the first element:
Next advances the current element:
IsDone checks whether the index refers to an element within the List:
Finally, CurrentItem returns the item at the current index. If the iteration
has already terminated, then we throw an IteratorOutOfBounds exception:


## стр. 320

The implementation of ReverseListIterator is identical, except its
First operation positions _current to the end of the list, and Next
decrements _current toward the first item.
3. Using the iterators. Let’s assume we have a List of Employee objects, and
we would like to print all the contained employees. The Employee class
supports this with a Print operation. To print the list, we define a
PrintEmployees operation that takes an iterator as an argument. It uses the
iterator to traverse and print the list.
Since we have iterators for both back-to-front and front-to-back
traversals, we can reuse this operation to print the employees in both
orders.
4. Avoiding commitment to a specific list implementation. Let’s
consider how a skiplist variation of List would affect our iteration
code. A SkipList subclass of List must provide a SkipListIterator that
implements the Iterator interface. Internally, the SkipListIterator has to
keep more than just an index to do the iteration efficiently. But since
SkipListIterator conforms to the Iterator interface, the PrintEmployees operation
can also be used when the employees are stored in a SkipList object.


## стр. 321

Although this approach works, it would be better if we didn’t have
to commit to a specific List implementation, namely SkipList. We can
introduce an AbstractList class to standardize the list interface for
different list implementations. List and SkipList become subclasses of
AbstractList.
To enable polymorphic iteration, AbstractList defines a factory method
CreateIterator, which subclasses override to return their corresponding
iterator:
An alternative would be to define a general mixin class Traversable that
defines the interface for creating an iterator. Aggregate classes can
mix in Traversable to support polymorphic iteration.
List overrides CreateIterator to return a ListIterator object:
Now we’re in a position to write the code for printing the employees
independent of a concrete representation.
5. Making sure iterators get deleted. Notice that CreateIterator returns a
newly allocated iterator object. We’re responsible for deleting it. If
we forget, then we’ve created a storage leak. To make life easier for
clients, we’ll provide an IteratorPtr that acts as a proxy for an iterator.


## стр. 322

It takes care of cleaning up the Iterator object when it goes out of
scope.
IteratorPtr is always allocated on the stack.5 C++ automatically takes
care of calling its destructor, which deletes the real iterator. IteratorPtr
overloads both operator-> and operator* in such a way that an IteratorPtr can
be treated just like a pointer to an iterator. The members of IteratorPtr
are all implemented inline; thus they can incur no overhead.
5You can ensure this at compile-time just by declaring private new and delete operators. An accompanying
implementation isn’t needed.
IteratorPtr lets us simplify our printing code:
6. An internal ListIterator. As a final example, let’s look at a possible
implementation of an internal or passive ListIterator class. Here the
iterator controls the iteration, and it applies an operation to each
element.
The issue in this case is how to parameterize the iterator with the
operation we want to perform on each element. C++ does not
support anonymous functions or closures that other languages
provide for this task. There are at least two options: (1) Pass in a
pointer to a function (global or static), or (2) rely on subclassing. In


## стр. 323

the first case, the iterator calls the operation passed to it at each
point in the iteration. In the second case, the iterator calls an
operation that a subclass overrides to enact specific behavior.
Neither option is perfect. Often you want to accumulate state during
the iteration, and functions aren’t well-suited to that; we would have
to use static variables to remember the state. An Iterator subclass
provides us with a convenient place to store the accumulated state,
like in an instance variable. But creating a subclass for every
different traversal is more work.
Here’s a sketch of the second option, which uses subclassing. We
call the internal iterator a ListTraverser.
ListTraverser takes a List instance as a parameter. Internally it uses an
external ListIterator to do the traversal. Traverse starts the traversal and
calls ProcessItem for each item. The internal iterator can choose to
terminate a traversal by returning false from ProcessItem. Traverse returns
whether the traversal terminated prematurely.


## стр. 324

Let’s use a ListTraverser to print the first 10 employees from our
employee list. To do it we have to subclass ListTraverser and override
ProcessItem. We count the number of printed employees in a _count
instance variable.
Here’s how PrintNEmployees prints the first 10 employees on the list:


## стр. 325

Note how the client doesn’t specify the iteration loop. The entire
iteration logic can be reused. This is the primary benefit of an
internal iterator. It’s a bit more work than an external iterator,
though, because we have to define a new class. Contrast this with
using an external iterator:
Internal iterators can encapsulate different kinds of iteration. For
example, FilteringListTraverser encapsulates an iteration that processes
only items that satisfy a test:


## стр. 326

This interface is the same as ListTraverser’s except for an added TestItem
member function that defines the test. Subclasses override TestItem to
specify the test.
Traverse decides to continue the traversal based on the outcome of the
test:
A variant of this class could define Traverse to return if at least one
item satisfies the test.6
6The Traverse operation in these examples is a Template Method (325) with primitive operations TestItem and
ProcessItem.
Known Uses
Iterators are common in object-oriented systems. Most collection class
libraries offer iterators in one form or another.
Here’s an example from the Booch components [Boo94], a popular
collection class library. It provides both a fixed size (bounded) and
dynamically growing (unbounded) implementation of a queue. The
queue interface is defined by an abstract Queue class. To support
polymorphic iteration over the different queue implementations, the
queue iterator is implemented in the terms of the abstract Queue class
interface. This variation has the advantage that you don’t need a factory
method to ask the queue implementations for their appropriate iterator.
However, it requires the interface of the abstract Queue class to be
powerful enough to implement the iterator efficiently.


## стр. 327

Iterators don’t have to be defined as explicitly in Smalltalk. The standard
collection classes (Bag, Set, Dictionary, OrderedCollection, String, etc.)
define an internal iterator method do:, which takes a block (i.e., closure)
as an argument. Each element in the collection is bound to the local
variable in the block; then the block is executed. Smalltalk also includes
a set of Stream classes that support an iterator-like interface. ReadStream
is essentially an Iterator, and it can act as an external iterator for all the
sequential collections. There are no standard external iterators for
nonsequential collections such as Set and Dictionary.
Polymorphic iterators and the cleanup Proxy described earlier are
provided by the ET++ container classes [WGM88]. The Unidraw
graphical editing framework classes use cursor-based iterators [VL90].
ObjectWindows 2.0 [Bor94] provides a class hierarchy of iterators for
containers. You can iterate over different container types in the same
way. The ObjectWindow iteration syntax relies on overloading the
postincrement operator ++ to advance the iteration.
Related Patterns
Composite (163): Iterators are often applied to recursive structures such
as Composites.
Factory Method (107): Polymorphic iterators rely on factory methods to
instantiate the appropriate Iterator subclass.
Memento (283) is often used in conjunction with the Iterator pattern. An
iterator can use a memento to capture the state of an iteration. The
iterator stores the memento internally.
Object Behavioral: Mediator
Intent
Define an object that encapsulates how a set of objects interact. Mediator
promotes loose coupling by keeping objects from referring to each other
explicitly, and it lets you vary their interaction independently.
Motivation
Object-oriented design encourages the distribution of behavior among
objects. Such distribution can result in an object structure with many


## стр. 328

connections between objects; in the worst case, every object ends up
knowing about every other.
Though partitioning a system into many objects generally enhances
reusability, proliferating interconnections tend to reduce it again. Lots of
interconnections make it less likely that an object can work without the
support of others—the system acts as though it were monolithic.
Moreover, it can be difficult to change the system’s behavior in any
significant way, since behavior is distributed among many objects. As a
result, you may be forced to define many subclasses to customize the
system’s behavior.
As an example, consider the implementation of dialog boxes in a
graphical user interface. A dialog box uses a window to present a
collection of widgets such as buttons, menus, and entry fields, as shown
here:


## стр. 329

Often there are dependencies between the widgets in the dialog. For
example, a button gets disabled when a certain entry field is empty.
Selecting an entry in a list of choices called a list box might change the
contents of an entry field. Conversely, typing text into the entry field
might automatically select one or more corresponding entries in the list
box. Once text appears in the entry field, other buttons may become
enabled that let the user do something with the text, such as changing or
deleting the thing to which it refers.


## стр. 330

Different dialog boxes will have different dependencies between
widgets. So even though dialogs display the same kinds of widgets, they
can’t simply reuse stock widget classes; they have to be customized to
reflect dialog-specific dependencies. Customizing them individually by
subclassing will be tedious, since many classes are involved.
You can avoid these problems by encapsulating collective behavior in a
separate mediator object. A mediator is responsible for controlling and
coordinating the interactions of a group of objects. The mediator serves
as an intermediary that keeps objects in the group from referring to each
other explicitly. The objects only know the mediator, thereby reducing
the number of interconnections.
For example, FontDialogDirector can be the mediator between the
widgets in a dialog box. A FontDialogDirector object knows the widgets
in a dialog and coordinates their interaction. It acts as a hub of
communication for widgets:
The following interaction diagram illustrates how the objects cooperate
to handle a change in a list box’s selection:


## стр. 331

Here’s the succession of events by which a list box’s selection passes to
an entry field:
1. The list box tells its director that it’s changed.
2. The director gets the selection from the list box.
3. The director passes the selection to the entry field.
4. Now that the entry field contains some text, the director enables
button(s) for initiating an action (e.g., “demibold,” “oblique”).
Note how the director mediates between the list box and the entry field.
Widgets communicate with each other only indirectly, through the
director. They don’t have to know about each other; all they know is the
director. Furthermore, because the behavior is localized in one class, it
can be changed or replaced by extending or replacing that class.
Here’s how the FontDialogDirector abstraction can be integrated into a
class library:


## стр. 332

DialogDirector is an abstract class that defines the overall behavior of a
dialog. Clients call the ShowDialog operation to display the dialog on the
screen. CreateWidgets is an abstract operation for creating the widgets of
a dialog. WidgetChanged is another abstract operation; widgets call it to
inform their director that they have changed. DialogDirector subclasses
override CreateWidgets to create the proper widgets, and they override
WidgetChanged to handle the changes.
Applicability
Use the Mediator pattern when
• a set of objects communicate in well-defined but complex ways. The
resulting interdependencies are unstructured and difficult to
understand.
• reusing an object is difficult because it refers to and communicates
with many other objects.
• a behavior that’s distributed between several classes should be
customizable without a lot of subclassing.
Structure
A typical object structure might look like this:


## стр. 333

Participants
• Mediator (DialogDirector)
– defines an interface for communicating with Colleague objects.
• ConcreteMediator (FontDialogDirector)
– implements cooperative behavior by coordinating Colleague
objects.
– knows and maintains its colleagues.
• Colleague classes (ListBox, EntryField)
– each Colleague class knows its Mediator object.
– each colleague communicates with its mediator whenever it
would have otherwise communicated with another colleague.
Collaborations
• Colleagues send and receive requests from a Mediator object. The
mediator implements the cooperative behavior by routing requests
between the appropriate colleague(s).
Consequences


## стр. 334

The Mediator pattern has the following benefits and drawbacks:
1. It limits subclassing. A mediator localizes behavior that otherwise
would be distributed among several objects. Changing this behavior
requires subclassing Mediator only; Colleague classes can be reused
as is.
2. It decouples colleagues. A mediator promotes loose coupling
between colleagues. You can vary and reuse Colleague and Mediator
classes independently.
3. It simplifies object protocols. A mediator replaces many-to-many
interactions with one-to-many interactions between the mediator and
its colleagues. One-to-many relationships are easier to understand,
maintain, and extend.
4. It abstracts how objects cooperate. Making mediation an
independent concept and encapsulating it in an object lets you focus
on how objects interact apart from their individual behavior. That
can help clarify how objects interact in a system.
5. It centralizes control. The Mediator pattern trades complexity of
interaction for complexity in the mediator. Because a mediator
encapsulates protocols, it can become more complex than any
individual colleague. This can make the mediator itself a monolith
that’s hard to maintain.
Implementation
The following implementation issues are relevant to the Mediator
pattern:
1. Omitting the abstract Mediator class. There’s no need to define an
abstract Mediator class when colleagues work with only one
mediator. The abstract coupling that the Mediator class provides lets
colleagues work with different Mediator subclasses, and vice versa.
2. Colleague-Mediator communication. Colleagues have to
communicate with their mediator when an event of interest occurs.
One approach is to implement the Mediator as an Observer using the
Observer (293) pattern. Colleague classes act as Subjects, sending
notifications to the mediator whenever they change state. The
mediator responds by propagating the effects of the change to other
colleagues.
Another approach defines a specialized notification interface in
Mediator that lets colleagues be more direct in their communication.


## стр. 335

Smalltalk/V for Windows uses a form of delegation: When
communicating with the mediator, a colleague passes itself as an
argument, allowing the mediator to identify the sender. The Sample
Code uses this approach, and the Smalltalk/V implementation is
discussed further in the Known Uses.
Sample Code
We’ll use a DialogDirector to implement the font dialog box shown in
the Motivation. The abstract class DialogDirector defines the interface for
directors.
Widget is the abstract base class for widgets. A widget knows its director.
Changed calls the director’s WidgetChanged operation. Widgets call WidgetChanged on their
director to inform it of a significant event.


## стр. 336

Subclasses of DialogDirector override WidgetChanged to affect the appropriate
widgets. The widget passes a reference to itself as an argument to
WidgetChanged to let the director identify the widget that changed. DialogDirector
subclasses redefine the CreateWidgets pure virtual to construct the widgets in
the dialog.
The ListBox, EntryField, and Button are subclasses of Widget for specialized user
interface elements. ListBox provides a GetSelection operation to get the current
selection, and EntryField’s SetText operation puts new text into the field.
Button is a simple widget that calls Changed whenever it’s pressed. This gets
done in its implementation of HandleMouse:


## стр. 337

The FontDialogDirector class mediates between widgets in the dialog box.
FontDialogDirector is a subclass of DialogDirector:
FontDialogDirector keeps track of the widgets it displays. It redefines CreateWidgets
to create the widgets and initialize its references to them:


## стр. 338

WidgetChanged ensures that the widgets work together properly:
The complexity of WidgetChanged increases proportionally with the complexity
of the dialog. Large dialogs are undesirable for other reasons, of course,
but mediator complexity might mitigate the pattern’s benefits in other
applications.
Known Uses
Both ET++ [WGM88] and the THINK C class library [Sym93b] use
director-like objects in dialogs as mediators between widgets.
The application architecture of Smalltalk/V for Windows is based on a
mediator structure [LaL94]. In that environment, an application consists
of a Window containing a set of panes. The library contains several
predefined Pane objects; examples include TextPane, ListBox, Button,
and so on. These panes can be used without subclassing. An application
developer only subclasses from ViewManager, a class that’s responsible
for doing inter-pane coordination. ViewManager is the Mediator, and


## стр. 339

each pane only knows its view manager, which is considered the
“owner” of the pane. Panes don’t refer to each other directly.
The following object diagram shows a snapshot of an application at run-
time:
Smalltalk/V uses an event mechanism for Pane-ViewManager
communication. A pane generates an event when it wants to get
information from the mediator or when it wants to inform the mediator
that something significant happened. An event defines a symbol (e.g.,
#select) that identifies the event. To handle the event, the view manager
registers a method selector with the pane. This selector is the event’s
handler; it will be invoked whenever the event occurs.
The following code excerpt shows how a ListPane object gets created
inside a ViewManager subclass and how ViewManager registers an
event handler for the #select event:


## стр. 340

Another application of the Mediator pattern is in coordinating complex
updates. An example is the ChangeManager class mentioned in Observer
(293). Change-Manager mediates between subjects and observers to
avoid redundant updates. When an object changes, it notifies the
ChangeManager, which in turn coordinates the update by notifying the
object’s dependents.
A similar application appears in the Unidraw drawing framework
[VL90] and uses a class called CSolver to enforce connectivity
constraints between “connectors.” Objects in graphical editors can
appear to stick to one another in different ways. Connectors are useful in
applications that maintain connectivity automatically, like diagram
editors and circuit design systems. CSolver is a mediator between
connectors. It solves the connectivity constraints and updates the
connectors’ positions to reflect them.
Related Patterns
Facade (185) differs from Mediator in that it abstracts a subsystem of
objects to provide a more convenient interface. Its protocol is
unidirectional; that is, Facade objects make requests of the subsystem
classes but not vice versa. In contrast, Mediator enables cooperative
behavior that colleague objects don’t or can’t provide, and the protocol is
multidirectional.
Colleagues can communicate with the mediator using the Observer (293)
pattern.
Object Behavioral: Memento
Intent
Without violating encapsulation, capture and externalize an object’s
internal state so that the object can be restored to this state later.
Also Known As


## стр. 341

Token
Motivation
Sometimes it’s necessary to record the internal state of an object. This is
required when implementing checkpoints and undo mechanisms that let
users back out of tentative operations or recover from errors. You must
save state information somewhere so that you can restore objects to their
previous states. But objects normally encapsulate some or all of their
state, making it inaccessible to other objects and impossible to save
externally. Exposing this state would violate encapsulation, which can
compromise the application’s reliability and extensibility.
Consider for example a graphical editor that supports connectivity
between objects. A user can connect two rectangles with a line, and the
rectangles stay connected when the user moves either of them. The editor
ensures that the line stretches to maintain the connection.
A well-known way to maintain connectivity relationships between
objects is with a constraint-solving system. We can encapsulate this
functionality in a ConstraintSolver object. ConstraintSolver records
connections as they are made and generates mathematical equations that
describe them. It solves these equations whenever the user makes a
connection or otherwise modifies the diagram. Constraint-Solver uses
the results of its calculations to rearrange the graphics so that they
maintain the proper connections.
Supporting undo in this application isn’t as easy as it may seem. An
obvious way to undo a move operation is to store the original distance
moved and move the object back an equivalent distance. However, this
does not guarantee all objects will appear where they did before.
Suppose there is some slack in the connection. In that case, simply
moving the rectangle back to its original location won’t necessarily
achieve the desired effect.


## стр. 342

In general, the ConstraintSolver’s public interface might be insufficient
to allow precise reversal of its effects on other objects. The undo
mechanism must work more closely with ConstraintSolver to reestablish
previous state, but we should also avoid exposing the ConstraintSolver’s
internals to the undo mechanism.
We can solve this problem with the Memento pattern. A memento is an
object that stores a snapshot of the internal state of another object—the
memento’s originator. The undo mechanism will request a memento
from the originator when it needs to checkpoint the originator’s state.
The originator initializes the memento with information that
characterizes its current state. Only the originator can store and retrieve
information from the memento—the memento is “opaque” to other
objects.
In the graphical editor example just discussed, the ConstraintSolver can
act as an originator. The following sequence of events characterizes the
undo process:
1. The editor requests a memento from the ConstraintSolver as a side-
effect of the move operation.
2. The ConstraintSolver creates and returns a memento, an instance of
a class SolverState in this case. A SolverState memento contains
data structures that describe the current state of the
ConstraintSolver’s internal equations and variables.
3. Later when the user undoes the move operation, the editor gives the
SolverState back to the ConstraintSolver.
4. Based on the information in the SolverState, the ConstraintSolver
changes its internal structures to return its equations and variables to
their exact previous state.
This arrangement lets the ConstraintSolver entrust other objects with the
information it needs to revert to a previous state without exposing its
internal structure and representations.
Applicability


## стр. 343

Use the Memento pattern when
• a snapshot of (some portion of) an object’s state must be saved so
that it can be restored to that state later, and
• a direct interface to obtaining the state would expose implementation
details and break the object’s encapsulation.
Structure
Participants
• Memento (SolverState)
– stores internal state of the Originator object. The memento may
store as much or as little of the originator’s internal state as
necessary at its originator’s discretion.
– protects against access by objects other than the originator.
Mementos have effectively two interfaces. Caretaker sees a
narrow interface to the Memento—it can only pass the memento
to other objects. Originator, in contrast, sees a wide interface, one
that lets it access all the data necessary to restore itself to its
previous state. Ideally, only the originator that produced the
memento would be permitted to access the memento’s internal
state.
• Originator (ConstraintSolver)
– creates a memento containing a snapshot of its current internal
state.
– uses the memento to restore its internal state.
• Caretaker (undo mechanism)
– is responsible for the memento’s safekeeping.
– never operates on or examines the contents of a memento.


## стр. 344

Collaborations
• A caretaker requests a memento from an originator, holds it for a
time, and passes it back to the originator, as the following
interaction diagram illustrates:
Sometimes the caretaker won’t pass the memento back to the
originator, because the originator might never need to revert to an
earlier state.
• Mementos are passive. Only the originator that created a memento
will assign or retrieve its state.
Consequences
The Memento pattern has several consequences:
1. Preserving encapsulation boundaries. Memento avoids exposing
information that only an originator should manage but that must be
stored nevertheless outside the originator. The pattern shields other
objects from potentially complex Originator internals, thereby
preserving encapsulation boundaries.
2. It simplifies Originator. In other encapsulation-preserving designs,
Originator keeps the versions of internal state that clients have
requested. That puts all the storage management burden on
Originator. Having clients manage the state they ask for simplifies
Originator and keeps clients from having to notify originators when
they’re done.


## стр. 345

3. Using mementos might be expensive. Mementos might incur
considerable overhead if Originator must copy large amounts of
information to store in the memento or if clients create and return
mementos to the originator often enough. Unless encapsulating and
restoring Originator state is cheap, the pattern might not be
appropriate. See the discussion of incrementality in the
Implementation section.
4. Defining narrow and wide interfaces. It may be difficult in some
languages to ensure that only the originator can access the
memento’s state.
5. Hidden costs in caring for mementos. A caretaker is responsible for
deleting the mementos it cares for. However, the caretaker has no
idea how much state is in the memento. Hence an otherwise
lightweight caretaker might incur large storage costs when it stores
mementos.
Implementation
Here are two issues to consider when implementing the Memento
pattern:
1. Language support. Mementos have two interfaces: a wide one for
originators and a narrow one for other objects. Ideally the
implementation language will support two levels of static protection.
C++ lets you do this by making the Originator a friend of Memento
and making Memento’s wide interface private. Only the narrow
interface should be declared public. For example:


## стр. 346

2. Storing incremental changes. When mementos get created and
passed back to their originator in a predictable sequence, then
Memento can save just the incremental change to the originator’s
internal state.
For example, undoable commands in a history list can use mementos
to ensure that commands are restored to their exact state when
they’re undone (see Command (233)). The history list defines a
specific order in which commands can be undone and redone. That
means mementos can store just the incremental change that a
command makes rather than the full state of every object they affect.
In the Motivation example given earlier, the constraint solver can
store only those internal structures that change to keep the line
connecting the rectangles, as opposed to storing the absolute
positions of these objects.


## стр. 347

Sample Code
The C++ code given here illustrates the ConstraintSolver example
discussed earlier. We use MoveCommand objects (see Command (233))
to (un)do the translation of a graphical object from one position to
another. The graphical editor calls the command’s Execute operation to
move a graphical object and Unexecute to undo the move. The command
stores its target, the distance moved, and an instance of ConstraintSolverMemento,
a memento containing state from the constraint solver.
The connection constraints are established by the class ConstraintSolver. Its
key member function is Solve, which solves the constraints registered with
the AddConstraint operation. To support undo, ConstraintSolver’s state can be
externalized with CreateMemento into a ConstraintSolverMemento instance. The
constraint solver can be returned to a previous state by calling SetMemento.
ConstraintSolver is a Singleton (127).


## стр. 348

Given these interfaces, we can implement MoveCommand members Execute and
Unexecute as follows:
Execute acquires a ConstraintSolverMemento memento before it moves the graphic.
Unexecute moves the graphic back, sets the constraint solver’s state to the


## стр. 349

previous state, and finally tells the constraint solver to solve the
constraints.
Known Uses
The preceding sample code is based on Unidraw’s support for
connectivity through its CSolver class [VL90].
Collections in Dylan [App92] provide an iteration interface that reflects
the Memento pattern. Dylan’s collections have the notion of a “state”
object, which is a memento that represents the state of the iteration. Each
collection can represent the current state of the iteration in any way it
chooses; the representation is completely hidden from clients. The Dylan
iteration approach might be translated to C++ as follows:
CreatelnitialState returns an initialized IterationState object for the collection. Next
advances the state object to the next position in the iteration; it
effectively increments the iteration index. IsDone returns true if Next has
advanced beyond the last element in the collection. CurrentItem dereferences
the state object and returns the element in the collection to which it
refers. Copy returns a copy of the given state object. This is useful for
marking a point in an iteration.
Given a class ItemType, we can iterate over a collection of its instances as
follows7:
7Note that our example deletes the state object at the end of the iteration. But delete won’t get called if ProcessItem
throws an exception, thus creating garbage. This is a problem in C++ but not in Dylan, which has garbage collection. We
discuss a solution to this problem on page 266.


## стр. 350

The memento-based iteration interface has two interesting benefits:
1. More than one state can work on the same collection. (The same is
true of the Iterator (257) pattern.)
2. It doesn’t require breaking a collection’s encapsulation to support
iteration. The memento is only interpreted by the collection itself; no
one else has access to it. Other approaches to iteration require
breaking encapsulation by making iterator classes friends of their
collection classes (see Iterator (257)). The situation is reversed in the
memento-based implementation: Collection is a friend of the iteratorState.
The QOCA constraint-solving toolkit stores incremental information in
mementos [HHMV92]. Clients can obtain a memento that characterizes
the current solution to a system of constraints. The memento contains
only those constraint variables that have changed since the last solution.
Usually only a small subset of the solver’s variables changes for each
new solution. This subset is enough to return the solver to the preceding
solution; reverting to earlier solutions requires restoring mementos from
the intervening solutions. Hence you can’t set mementos in any order;
QOCA relies on a history mechanism to revert to earlier solutions.
Related Patterns


## стр. 351

Command (233): Commands can use mementos to maintain state for
undoable operations.
Iterator (257): Mementos can be used for iteration as described earlier.
Object Behavioral: Observer
Intent
Define a one-to-many dependency between objects so that when one
object changes state, all its dependents are notified and updated
automatically.
Also Known As
Dependents, Publish-Subscribe
Motivation
A common side-effect of partitioning a system into a collection of
cooperating classes is the need to maintain consistency between related
objects. You don’t want to achieve consistency by making the classes
tightly coupled, because that reduces their reusability.
For example, many graphical user interface toolkits separate the
presentational aspects of the user interface from the underlying
application data [KP88, LVC89, P+88, WGM88]. Classes defining
application data and presentations can be reused independently. They can
work together, too. Both a spreadsheet object and bar chart object can
depict information in the same application data object using different
presentations. The spreadsheet and the bar chart don’t know about each
other, thereby letting you reuse only the one you need. But they behave
as though they do. When the user changes the information in the
spreadsheet, the bar chart reflects the changes immediately, and vice
versa.


## стр. 352

This behavior implies that the spreadsheet and bar chart are dependent
on the data object and therefore should be notified of any change in its
state. And there’s no reason to limit the number of dependent objects to
two; there may be any number of different user interfaces to the same
data.
The Observer pattern describes how to establish these relationships. The
key objects in this pattern are subject and observer. A subject may have
any number of dependent observers. All observers are notified whenever
the subject undergoes a change in state. In response, each observer will
query the subject to synchronize its state with the subject’s state.
This kind of interaction is also known as publish-subscribe. The subject
is the publisher of notifications. It sends out these notifications without
having to know who its observers are. Any number of observers can
subscribe to receive notifications.
Applicability
Use the Observer pattern in any of the following situations:
• When an abstraction has two aspects, one dependent on the other.
Encapsulating these aspects in separate objects lets you vary and
reuse them independently.
• When a change to one object requires changing others, and you
don’t know how many objects need to be changed.
• When an object should be able to notify other objects without
making assumptions about who these objects are. In other words,
you don’t want these objects tightly coupled.


## стр. 353

Structure
Participants
• Subject
– knows its observers. Any number of Observer objects may
observe a subject.
– provides an interface for attaching and detaching Observer
objects.
• Observer
– defines an updating interface for objects that should be notified
of changes in a subject.
• ConcreteSubject
– stores state of interest to ConcreteObserver objects.
– sends a notification to its observers when its state changes.
• ConcreteObserver
– maintains a reference to a ConcreteSubject object.
– stores state that should stay consistent with the subject’s.
– implements the Observer updating interface to keep its state
consistent with the subject’s.
Collaborations
• ConcreteSubject notifies its observers whenever a change occurs that
could make its observers’ state inconsistent with its own.
• After being informed of a change in the concrete subject, a
ConcreteObserver object may query the subject for information.


## стр. 354

ConcreteObserver uses this information to reconcile its state with
that of the subject.
The following interaction diagram illustrates the collaborations
between a subject and two observers:
Note how the Observer object that initiates the change request
postpones its update until it gets a notification from the subject.
Notify is not always called by the subject. It can be called by an
observer or by another kind of object entirely. The Implementation
section discusses some common variations.
Consequences
The Observer pattern lets you vary subjects and observers independently.
You can reuse subjects without reusing their observers, and vice versa. It
lets you add observers without modifying the subject or other observers.
Further benefits and liabilities of the Observer pattern include the
following:
1. Abstract coupling between Subject and Observer. All a subject
knows is that it has a list of observers, each conforming to the
simple interface of the abstract Observer class. The subject doesn’t
know the concrete class of any observer. Thus the coupling between
subjects and observers is abstract and minimal.
Because Subject and Observer aren’t tightly coupled, they can
belong to different layers of abstraction in a system. A lower-level
subject can communicate and inform a higher-level observer,
thereby keeping the system’s layering intact. If Subject and
Observer are lumped together, then the resulting object must either


## стр. 355

span two layers (and violate the layering), or it must be forced to
live in one layer or the other (which might compromise the layering
abstraction).
2. Support for broadcast communication. Unlike an ordinary request,
the notification that a subject sends needn’t specify its receiver. The
notification is broadcast automatically to all interested objects that
subscribed to it. The subject doesn’t care how many interested
objects exist; its only responsibility is to notify its observers. This
gives you the freedom to add and remove observers at any time. It’s
up to the observer to handle or ignore a notification.
3. Unexpected updates. Because observers have no knowledge of each
other’s presence, they can be blind to the ultimate cost of changing
the subject. A seemingly innocuous operation on the subject may
cause a cascade of updates to observers and their dependent objects.
Moreover, dependency criteria that aren’t well-defined or
maintained usually lead to spurious updates, which can be hard to
track down.
This problem is aggravated by the fact that the simple update
protocol provides no details on what changed in the subject. Without
additional protocol to help observers discover what changed, they
may be forced to work hard to deduce the changes.
Implementation
Several issues related to the implementation of the dependency
mechanism are discussed in this section.
1. Mapping subjects to their observers. The simplest way for a subject
to keep track of the observers it should notify is to store references
to them explicitly in the subject. However, such storage may be too
expensive when there are many subjects and few observers. One
solution is to trade space for time by using an associative look-up
(e.g., a hash table) to maintain the subject-to-observer mapping.
Thus a subject with no observers does not incur storage overhead.
On the other hand, this approach increases the cost of accessing the
observers.
2. Observing more than one subject. It might make sense in some
situations for an observer to depend on more than one subject. For
example, a spreadsheet may depend on more than one data source.
It’s necessary to extend the Update interface in such cases to let the


## стр. 356

observer know which subject is sending the notification. The subject
can simply pass itself as a parameter in the Update operation,
thereby letting the observer know which subject to examine.
3. Who triggers the update? The subject and its observers rely on the
notification mechanism to stay consistent. But what object actually
calls Notify to trigger the update? Here are two options:
(a) Have state-setting operations on Subject call Notify after they
change the subject’s state. The advantage of this approach is that
clients don’t have to remember to call Notify on the subject. The
disadvantage is that several consecutive operations will cause
several consecutive updates, which may be inefficient.
(b) Make clients responsible for calling Notify at the right time. The
advantage here is that the client can wait to trigger the update
until after a series of state changes has been made, thereby
avoiding needless intermediate updates. The disadvantage is that
clients have an added responsibility to trigger the update. That
makes errors more likely, since clients might forget to call
Notify.
4. Dangling references to deleted subjects. Deleting a subject should
not produce dangling references in its observers. One way to avoid
dangling references is to make the subject notify its observers as it is
deleted so that they can reset their reference to it. In general, simply
deleting the observers is not an option, because other objects may
reference them, or they may be observing other subjects as well.
5. Making sure Subject state is self-consistent before notification. It’s
important to make sure Subject state is self-consistent before calling
Notify, because observers query the subject for its current state in
the course of updating their own state.
This self-consistency rule is easy to violate unintentionally when
Subject subclass operations call inherited operations. For example,
the notification in the following code sequence is trigged when the
subject is in an inconsistent state:


## стр. 357

You can avoid this pitfall by sending notifications from template
methods (Template Method (325)) in abstract Subject classes.
Define a primitive operation for subclasses to override, and make
Notify the last operation in the template method, which will ensure
that the object is self-consistent when subclasses override Subject
operations.
By the way, it’s always a good idea to document which Subject
operations trigger notifications.
6. Avoiding observer-specific update protocols: the push and pull
models. Implementations of the Observer pattern often have the
subject broadcast additional information about the change. The
subject passes this information as an argument to Update. The
amount of information may vary widely.
At one extreme, which we call the push model, the subject sends
observers detailed information about the change, whether they want
it or not. At the other extreme is the pull model; the subject sends
nothing but the most minimal notification, and observers ask for
details explicitly thereafter.
The pull model emphasizes the subject’s ignorance of its observers,
whereas the push model assumes subjects know something about
their observers’ needs. The push model might make observers less
reusable, because Subject classes make assumptions about Observer
classes that might not always be true. On the other hand, the pull
model may be inefficient, because Observer classes must ascertain
what changed without help from the Subject.
7. Specifying modifications of interest explicitly. You can improve
update efficiency by extending the subject’s registration interface to


## стр. 358

allow registering observers only for specific events of interest.
When such an event occurs, the subject informs only those observers
that have registered interest in that event. One way to support this
uses the notion of aspects for Subject objects. To register interest in
particular events, observers are attached to their subjects using
where interest specifies the event of interest. At notification time, the
subject supplies the changed aspect to its observers as a parameter to
the Update operation. For example:
8. Encapsulating complex update semantics. When the dependency
relationship between subjects and observers is particularly complex,
an object that maintains these relationships might be required. We
call such an object a Change-Manager. Its purpose is to minimize
the work required to make observers reflect a change in their
subject. For example, if an operation involves changes to several
interdependent subjects, you might have to ensure that their
observers are notified only after all the subjects have been modified
to avoid notifying observers more than once.
ChangeManager has three responsibilities:
(a) It maps a subject to its observers and provides an interface to
maintain this mapping. This eliminates the need for subjects to
maintain references to their observers and vice versa.
(b) It defines a particular update strategy.
(c) It updates all dependent observers at the request of a subject.
The following diagram depicts a simple ChangeManager-based
implementation of the Observer pattern. There are two specialized
ChangeManagers. SimpleChangeManager is naive in that it always
updates all observers of each subject. In contrast,
DAGChangeManager handles directed-acyclic graphs of
dependencies between subjects and their observers. A
DAGChangeManager is preferable to a SimpleChangeManager
when an observer observes more than one subject. In that case, a
change in two or more subjects might cause redundant updates. The
DAGChangeManager ensures the observer receives just one update.
SimpleChangeManager is fine when multiple updates aren’t an
issue.


## стр. 359

ChangeManager is an instance of the Mediator (273) pattern. In
general there is only one ChangeManager, and it is known globally.
The Singleton (127) pattern would be useful here.
9. Combining the Subject and Observer classes. Class libraries written
in languages that lack multiple inheritance (like Smalltalk) generally
don’t define separate Subject and Observer classes but combine their
interfaces in one class. That lets you define an object that acts as
both a subject and an observer without multiple inheritance. In
Smalltalk, for example, the Subject and Observer interfaces are
defined in the root class Object, making them available to all
classes.
Sample Code
An abstract class defines the Observer interface:
This implementation supports multiple subjects for each observer. The
subject passed to the Update operation lets the observer determine which
subject changed when it observes more than one.


## стр. 360

Similarly, an abstract class defines the Subject interface:
ClockTimer is a concrete subject for storing and maintaining the time of day.
It notifies its observers every second. ClockTimer provides the interface for
retrieving individual time units such as the hour, minute, and second.
The Tick operation gets called by an internal timer at regular intervals to
provide an accurate time base. Tick updates the ClockTimer’s internal state and
calls Notify to inform observers of the change:


## стр. 361

Now we can define a class DigitalClock that displays the time. It inherits its
graphical functionality from a Widget class provided by a user interface
toolkit. The Observer interface is mixed into the DigitalClock interface by
inheriting from Observer.
Before the Update operation draws the clock face, it checks to make sure
the notifying subject is the clock’s subject:


## стр. 362

An AnalogClock class can be defined in the same way.
The following code creates an AnalogClock and a DigitalClock that always show
the same time:
Whenever the timer ticks, the two clocks will be updated and will
redisplay themselves appropriately.
Known Uses
The first and perhaps best-known example of the Observer pattern
appears in Smalltalk Model/View/Controller (MVC), the user interface
framework in the Smalltalk environment [KP88]. MVC’s Model class
plays the role of Subject, while View is the base class for observers.
Smalltalk, ET++ [WGM88], and the THINK class library [Sym93b]
provide a general dependency mechanism by putting Subject and
Observer interfaces in the parent class for all other classes in the system.
Other user interface toolkits that employ this pattern are Interviews
[LVC89], the Andrew Toolkit [P+88], and Unidraw [VL90]. Interviews


## стр. 363

defines Observer and Observable (for subjects) classes explicitly.
Andrew calls them “view” and “data object,” respectively. Unidraw
splits graphical editor objects into View (for observers) and Subject
parts.
Related Patterns
Mediator (273): By encapsulating complex update semantics, the
ChangeManager acts as mediator between subjects and observers.
Singleton (127): The ChangeManager may use the Singleton pattern to
make it unique and globally accessible.
Object Behavioral: State
Intent
Allow an object to alter its behavior when its internal state changes. The
object will appear to change its class.
Also Known As
Objects for States
Motivation
Consider a class TCPConnection that represents a network connection. A
TCP-Connection object can be in one of several different states:
Established, Listening, Closed. When a TCPConnection object receives
requests from other objects, it responds differently depending on its
current state. For example, the effect of an Open request depends on
whether the connection is in its Closed state or its Established state. The
State pattern describes how TCPConnection can exhibit different
behavior in each state.
The key idea in this pattern is to introduce an abstract class called
TCPState to represent the states of the network connection. The
TCPState class declares an interface common to all classes that represent
different operational states. Subclasses of TCPState implement state-
specific behavior. For example, the classes TCPEstablished and
TCPClosed implement behavior particular to the Established and Closed
states of TCPConnection.


## стр. 364

The class TCPConnection maintains a state object (an instance of a
subclass of TCPState) that represents the current state of the TCP
connection. The class TCP-Connection delegates all state-specific
requests to this state object. TCPConnection uses its TCPState subclass
instance to perform operations particular to the state of the connection.
Whenever the connection changes state, the TCPConnection object
changes the state object it uses. When the connection goes from
established to closed, for example, TCPConnection will replace its
TCPEstablished instance with a TCPClosed instance.
Applicability
Use the State pattern in either of the following cases:
• An object’s behavior depends on its state, and it must change its
behavior at run-time depending on that state.
• Operations have large, multipart conditional statements that depend
on the object’s state. This state is usually represented by one or more
enumerated constants. Often, several operations will contain this
same conditional structure. The State pattern puts each branch of the
conditional in a separate class. This lets you treat the object’s state
as an object in its own right that can vary independently from other
objects.
Structure


## стр. 365

Participants
• Context (TCPConnection)
– defines the interface of interest to clients.
– maintains an instance of a ConcreteState subclass that defines the
current state.
• State (TCPState)
– defines an interface for encapsulating the behavior associated
with a particular state of the Context.
• ConcreteState subclasses (TCPEstablished, TCPListen,
TCPClosed)
– each subclass implements a behavior associated with a state of
the Context.
Collaborations
• Context delegates state-specific requests to the current ConcreteState
object.
• A context may pass itself as an argument to the State object handling
the request. This lets the State object access the context if necessary.
• Context is the primary interface for clients. Clients can configure a
context with State objects. Once a context is configured, its clients
don’t have to deal with the State objects directly.
• Either Context or the ConcreteState subclasses can decide which
state succeeds another and under what circumstances.
Consequences
The State pattern has the following consequences:


## стр. 366

1. It localizes state-specific behavior and partitions behavior for
different states. The State pattern puts all behavior associated with a
particular state into one object. Because all state-specific code lives
in a State subclass, new states and transitions can be added easily by
defining new subclasses.
An alternative is to use data values to define internal states and have
Context operations check the data explicitly. But then we’d have
look-alike conditional or case statements scattered throughout
Context’s implementation. Adding a new state could require
changing several operations, which complicates maintenance.
The State pattern avoids this problem but might introduce another,
because the pattern distributes behavior for different states across
several State subclasses. This increases the number of classes and is
less compact than a single class. But such distribution is actually
good if there are many states, which would otherwise necessitate
large conditional statements.
Like long procedures, large conditional statements are undesirable.
They’re monolithic and tend to make the code less explicit, which in
turn makes them difficult to modify and extend. The State pattern
offers a better way to structure state-specific code. The logic that
determines the state transitions doesn’t reside in monolithic if or switch
statements but instead is partitioned between the State subclasses.
Encapsulating each state transition and action in a class elevates the
idea of an execution state to full object status. That imposes
structure on the code and makes its intent clearer.
2. It makes state transitions explicit. When an object defines its current
state solely in terms of internal data values, its state transitions have
no explicit representation; they only show up as assignments to
some variables. Introducing separate objects for different states
makes the transitions more explicit.
Also, State objects can protect the Context from inconsistent internal
states, because state transitions are atomic from the Context’s
perspective—they happen by rebinding one variable (the Context’s
State object variable), not several [dCLF93].
3. State objects can be shared. If State objects have no instance
variables—that is, the state they represent is encoded entirely in
their type—then contexts can share a State object. When states are


## стр. 367

shared in this way, they are essentially flyweights (see Flyweight
(195)) with no intrinsic state, only behavior.
Implementation
The State pattern raises a variety of implementation issues:
1. Who defines the state transitions? The State pattern does not specify
which participant defines the criteria for state transitions. If the
criteria are fixed, then they can be implemented entirely in the
Context. It is generally more flexible and appropriate, however, to
let the State subclasses themselves specify their successor state and
when to make the transition. This requires adding an interface to the
Context that lets State objects set the Context’s current state
explicitly.
Decentralizing the transition logic in this way makes it easy to
modify or extend the logic by defining new State subclasses. A
disadvantage of decentralization is that one State subclass will have
knowledge of at least one other, which introduces implementation
dependencies between subclasses.
2. A table-based alternative. In C++ Programming Style [Car92],
Cargill describes another way to impose structure on state-driven
code: He uses tables to map inputs to state transitions. For each
state, a table maps every possible input to a succeeding state. In
effect, this approach converts conditional code (and virtual
functions, in the case of the State pattern) into a table look-up.
The main advantage of tables is their regularity: You can change the
transition criteria by modifying data instead of changing program
code. There are some disadvantages, however:
• A table look-up is often less efficient than a (virtual) function
call.
• Putting transition logic into a uniform, tabular format makes the
transition criteria less explicit and therefore harder to understand.
• It’s usually difficult to add actions to accompany the state
transitions. The table-driven approach captures the states and
their transitions, but it must be augmented to perform arbitrary
computation on each transition.
The key difference between table-driven state machines and the
State pattern can be summed up like this: The State pattern models


## стр. 368

state-specific behavior, whereas the table-driven approach focuses
on defining state transitions.
3. Creating and destroying State objects. A common implementation
trade-off worth considering is whether (1) to create State objects
only when they are needed and destroy them thereafter versus (2)
creating them ahead of time and never destroying them.
The first choice is preferable when the states that will be entered
aren’t known at run-time, and contexts change state infrequently.
This approach avoids creating objects that won’t be used, which is
important if the State objects store a lot of information. The second
approach is better when state changes occur rapidly, in which case
you want to avoid destroying states, because they may be needed
again shortly. Instantiation costs are paid once up-front, and there
are no destruction costs at all. This approach might be inconvenient,
though, because the Context must keep references to all states that
might be entered.
4. Using dynamic inheritance. Changing the behavior for a particular
request could be accomplished by changing the object’s class at run-
time, but this is not possible in most object-oriented programming
languages. Exceptions include Self [US87] and other delegation-
based languages that provide such a mechanism and hence support
the State pattern directly. Objects in Self can delegate operations to
other objects to achieve a form of dynamic inheritance. Changing
the delegation target at run-time effectively changes the inheritance
structure. This mechanism lets objects change their behavior and
amounts to changing their class.
Sample Code
The following example gives the C++ code for the TCP connection
example described in the Motivation section. This example is a
simplified version of the TCP protocol; it doesn’t describe the complete
protocol or all the states of TCP connections.8
8This example is based on the TCP connection protocol described by Lynch and Rose [LR93].
First, we define the class TCPConnection, which provides an interface for
transmitting data and handles requests to change state.


## стр. 369

TCPConnection keeps an instance of the TCPState class in the _state member
variable. The class TCPState duplicates the state-changing interface of
TCPConnection. Each TCPState operation takes a TCPConnection instance as a parameter,
letting TCPState access data from TCPConnection and change the connection’s
state.


## стр. 370

TCPConnection delegates all state-specific requests to its TCPState instance _state.
TCPConnection also provides an operation for changing this variable to a new
TCPState. The constructor for TCPConnection initializes the object to the TCPClosed
state (defined later).


## стр. 371

TCPState implements default behavior for all requests delegated to it. It can
also change the state of a TCPConnection with the ChangeState operation. TCPState is
declared a friend of TCPConnection to give it privileged access to this
operation.


## стр. 372

Subclasses of TCPState implement state-specific behavior. A TCP
connection can be in many states: Established, Listening, Closed, etc.,
and there’s a subclass of TCPState for each state. We’ll discuss three
subclasses in detail: TCPEstablished, TCPListen, and TCPClosed.
TCPState subclasses maintain no local state, so they can be shared, and only
one instance of each is required. The unique instance of each TCPState
subclass is obtained by the static Instance operation.9
9This makes each TCPState subclass a Singleton (see Singleton (127)).
Each TCPState subclass implements state-specific behavior for valid requests
in the state:


## стр. 373

After performing state-specific work, these operations call the ChangeState
operation to change the state of the TCPConnection. TCPConnection itself doesn’t
know a thing about the TCP connection protocol; it’s the TCPState
subclasses that define each state transition and action in TCP.
Known Uses
Johnson and Zweig [JZ91] characterize the State pattern and its
application to TCP connection protocols.
Most popular interactive drawing programs provide “tools” for
performing operations by direct manipulation. For example, a line-


## стр. 374

drawing tool lets a user click and drag to create a new line. A selection
tool lets the user select shapes. There’s usually a palette of such tools to
choose from. The user thinks of this activity as picking up a tool and
wielding it, but in reality the editor’s behavior changes with the current
tool: When a drawing tool is active we create shapes; when the selection
tool is active we select shapes; and so forth. We can use the State pattern
to change the editor’s behavior depending on the current tool.
We can define an abstract Tool class from which to define subclasses that
implement tool-specific behavior. The drawing editor maintains a current
Tool object and delegates requests to it. It replaces this object when the
user chooses a new tool, causing the behavior of the drawing editor to
change accordingly.
This technique is used in both the HotDraw [Joh92] and Unidraw
[VL90] drawing editor frameworks. It allows clients to define new kinds
of tools easily. In HotDraw, the DrawingController class forwards the
requests to the current Tool object. In Unidraw, the corresponding classes
are Viewer and Tool. The following class diagram sketches the Tool and
DrawingController interfaces:
Coplien’s Envelope-Letter idiom [Cop92] is related to State. Envelope-
Letter is a technique for changing an object’s class at run-time. The State
pattern is more specific, focusing on how to deal with an object whose
behavior depends on its state.
Related Patterns
The Flyweight (195) pattern explains when and how State objects can be
shared.
State objects are often Singletons (127).
Object Behavioral: Strategy


## стр. 375

Intent
Define a family of algorithms, encapsulate each one, and make them
interchangeable. Strategy lets the algorithm vary independently from
clients that use it.
Also Known As
Policy
Motivation
Many algorithms exist for breaking a stream of text into lines. Hard-
wiring all such algorithms into the classes that require them isn’t
desirable for several reasons:
• Clients that need linebreaking get more complex if they include the
line-breaking code. That makes clients bigger and harder to
maintain, especially if they support multiple linebreaking
algorithms.
• Different algorithms will be appropriate at different times. We don’t
want to support multiple linebreaking algorithms if we don’t use
them all.
• It’s difficult to add new algorithms and vary existing ones when
linebreaking is an integral part of a client.
We can avoid these problems by defining classes that encapsulate
different line-breaking algorithms. An algorithm that’s encapsulated in
this way is called a strategy.
Suppose a Composition class is responsible for maintaining and updating
the linebreaks of text displayed in a text viewer. Linebreaking strategies
aren’t implemented by the class Composition. Instead, they are
implemented separately by subclasses of the abstract Compositor class.
Compositor subclasses implement different strategies:


## стр. 376

• SimpleCompositor implements a simple strategy that determines
linebreaks one at a time.
• TeXCompositor implements the TEX algorithm for finding
linebreaks. This strategy tries to optimize linebreaks globally, that is,
one paragraph at a time.
• ArrayCompositor implements a strategy that selects breaks so that
each row has a fixed number of items. It’s useful for breaking a
collection of icons into rows, for example.
A Composition maintains a reference to a Compositor object. Whenever
a Composition reformats its text, it forwards this responsibility to its
Compositor object. The client of Composition specifies which
Compositor should be used by installing the Compositor it desires into
the Composition.
Applicability
Use the Strategy pattern when
• many related classes differ only in their behavior. Strategies provide
a way to configure a class with one of many behaviors.
• you need different variants of an algorithm. For example, you might
define algorithms reflecting different space/time trade-offs.
Strategies can be used when these variants are implemented as a
class hierarchy of algorithms [HO87].
• an algorithm uses data that clients shouldn’t know about. Use the
Strategy pattern to avoid exposing complex, algorithm-specific data
structures.
• a class defines many behaviors, and these appear as multiple
conditional statements in its operations. Instead of many
conditionals, move related conditional branches into their own
Strategy class.
Structure


## стр. 377

Participants
• Strategy (Compositor)
– declares an interface common to all supported algorithms.
Context uses this interface to call the algorithm defined by a
ConcreteStrategy.
• ConcreteStrategy (SimpleCompositor, TeXCompositor,
ArrayCompositor)
– implements the algorithm using the Strategy interface.
• Context (Composition)
– is configured with a ConcreteStrategy object.
– maintains a reference to a Strategy object.
– may define an interface that lets Strategy access its data.
Collaborations
• Strategy and Context interact to implement the chosen algorithm. A
context may pass all data required by the algorithm to the strategy
when the algorithm is called. Alternatively, the context can pass
itself as an argument to Strategy operations. That lets the strategy
call back on the context as required.
• A context forwards requests from its clients to its strategy. Clients
usually create and pass a ConcreteStrategy object to the context;
thereafter, clients interact with the context exclusively. There is
often a family of ConcreteStrategy classes for a client to choose
from.
Consequences
The Strategy pattern has the following benefits and drawbacks:


## стр. 378

1. Families of related algorithms. Hierarchies of Strategy classes
define a family of algorithms or behaviors for contexts to reuse.
Inheritance can help factor out common functionality of the
algorithms.
2. An alternative to subclassing. Inheritance offers another way to
support a variety of algorithms or behaviors. You can subclass a
Context class directly to give it different behaviors. But this hard-
wires the behavior into Context. It mixes the algorithm
implementation with Context’s, making Context harder to
understand, maintain, and extend. And you can’t vary the algorithm
dynamically. You wind up with many related classes whose only
difference is the algorithm or behavior they employ. Encapsulating
the algorithm in separate Strategy classes lets you vary the algorithm
independently of its context, making it easier to switch, understand,
and extend.
3. Strategies eliminate conditional statements. The Strategy pattern
offers an alternative to conditional statements for selecting desired
behavior. When different behaviors are lumped into one class, it’s
hard to avoid using conditional statements to select the right
behavior. Encapsulating the behavior in separate Strategy classes
eliminates these conditional statements.
For example, without strategies, the code for breaking text into lines
could look like
The Strategy pattern eliminates this case statement by delegating the
line-breaking task to a Strategy object:


## стр. 379

Code containing many conditional statements often indicates the
need to apply the Strategy pattern.
4. A choice of implementations. Strategies can provide different
implementations of the same behavior. The client can choose among
strategies with different time and space trade-offs.
5. Clients must be aware of different Strategies. The pattern has a
potential drawback in that a client must understand how Strategies
differ before it can select the appropriate one. Clients might be
exposed to implementation issues. Therefore you should use the
Strategy pattern only when the variation in behavior is relevant to
clients.
6. Communication overhead between Strategy and Context. The
Strategy interface is shared by all ConcreteStrategy classes whether
the algorithms they implement are trivial or complex. Hence it’s
likely that some ConcreteStrategies won’t use all the information
passed to them through this interface; simple ConcreteStrategies
may use none of it! That means there will be times when the context
creates and initializes parameters that never get used. If this is an
issue, then you’ll need tighter coupling between Strategy and
Context.
7. Increased number of objects. Strategies increase the number of
objects in an application. Sometimes you can reduce this overhead
by implementing strategies as stateless objects that contexts can
share. Any residual state is maintained by the context, which passes
it in each request to the Strategy object. Shared strategies should not
maintain state across invocations. The Flyweight (195) pattern
describes this approach in more detail.
Implementation
Consider the following implementation issues:
1. Defining the Strategy and Context interfaces. The Strategy and
Context interfaces must give a ConcreteStrategy efficient access to
any data it needs from a context, and vice versa.
One approach is to have Context pass data in parameters to Strategy
operations—in other words, take the data to the strategy. This keeps
Strategy and Context decoupled. On the other hand, Context might
pass data the Strategy doesn’t need.


## стр. 380

Another technique has a context pass itself as an argument, and the
strategy requests data from the context explicitly. Alternatively, the
strategy can store a reference to its context, eliminating the need to
pass anything at all. Either way, the strategy can request exactly
what it needs. But now Context must define a more elaborate
interface to its data, which couples Strategy and Context more
closely.
The needs of the particular algorithm and its data requirements will
determine the best technique.
2. Strategies as template parameters. In C++ templates can be used to
configure a class with a strategy. This technique is only applicable if
(1) the Strategy can be selected at compile-time, and (2) it does not
have to be changed at run-time. In this case, the class to be
configured (e.g., Context) is defined as a template class that has a Strategy
class as a parameter:
The class is then configured with a Strategy class when it’s instantiated:
With templates, there’s no need to define an abstract class that
defines the interface to the Strategy. Using Strategy as a template
parameter also lets you bind a Strategy to its Context statically, which can
increase efficiency.
3. Making Strategy objects optional. The Context class may be
simplified if it’s meaningful not to have a Strategy object. Context
checks to see if it has a Strategy object before accessing it. If there is
one, then Context uses it normally. If there isn’t a strategy, then
Context carries out default behavior. The benefit of this approach is
that clients don’t have to deal with Strategy objects at all unless they
don’t like the default behavior.


## стр. 381

Sample Code
We’ll give the high-level code for the Motivation example, which is
based on the implementation of Composition and Compositor classes in
Interviews [LCI+92].
The Composition class maintains a collection of Component instances, which
represent text and graphical elements in a document. A composition
arranges component objects into lines using an instance of a Compositor
subclass, which encapsulates a linebreaking strategy. Each component
has an associated natural size, stretchability, and shrinkability. The
stretchability defines how much the component can grow beyond its
natural size; shrinkability is how much it can shrink. The composition
passes these values to a compositor, which uses them to determine the
best location for linebreaks.
When a new layout is required, the composition asks its compositor to
determine where to place linebreaks. The composition passes the
compositor three arrays that define natural sizes, stretchabilities, and
shrinkabilities of the components. It also passes the number of
components, how wide the line is, and an array that the compositor fills
with the position of each linebreak. The compositor returns the number
of calculated breaks.
The Compositor interface lets the composition pass the compositor all the
information it needs. This is an example of “taking the data to the
strategy”:


## стр. 382

Note that Compositor is an abstract class. Concrete subclasses define specific
linebreaking strategies.
The composition calls its compositor in its Repair operation. Repair first
initializes arrays with the natural size, stretchability, and shrinkability of
each component (the details of which we omit for brevity). Then it calls
on the compositor to obtain the linebreaks and finally lays out the
components according to the breaks (also omitted):
Now let’s look at the Compositor subclasses. SimpleCompositor examines
components a line at a time to determine where breaks should go:


## стр. 383

TeXCompositor uses a more global strategy. It examines a paragraph at a time,
taking into account the components’ size and stretchability. It also tries
to give an even “color” to the paragraph by minimizing the whitespace
between components.
ArrayCompositor breaks the components into lines at regular intervals.
These classes don’t use all the information passed in Compose. SimpleCompositor
ignores the stretchability of the components, taking only their natural
widths into account. TeXCompositor uses all the information passed to it,
whereas ArrayCompositor ignores everything.
To instantiate Composition, you pass it the compositor you want to use:


## стр. 384

Compositor’s interface is carefully designed to support all layout algorithms
that subclasses might implement. You don’t want to have to change this
interface with every new subclass, because that will require changing
existing subclasses. In general, the Strategy and Context interfaces
determine how well the pattern achieves its intent.
Known Uses
Both ET++ [WGM88] and Interviews use strategies to encapsulate
different line-breaking algorithms as we’ve described.
In the RTL System for compiler code optimization [JML92], strategies
define different register allocation schemes (RegisterAllocator) and
instruction set scheduling policies (RISCscheduler, CISCscheduler). This
provides flexibility in targeting the optimizer for different machine
architectures.
The ET++SwapsManager calculation engine framework computes prices
for different financial instruments [EG92]. Its key abstractions are
Instrument and Yield-Curve. Different instruments are implemented as
subclasses of Instrument. Yield-Curve calculates discount factors, which
determine the present value of future cash flows. Both of these classes
delegate some behavior to Strategy objects. The framework provides a
family of ConcreteStrategy classes for generating cash flows, valuing
swaps, and calculating discount factors. You can create new calculation
engines by configuring Instrument and YieldCurve with the different
ConcreteStrategy objects. This approach supports mixing and matching
existing Strategy implementations as well as defining new ones.
The Booch components [BV90] use strategies as template arguments.
The Booch collection classes support three different kinds of memory
allocation strategies: managed (allocation out of a pool), controlled
(allocations/deallocations are protected by locks), and unmanaged (the
normal memory allocator). These strategies are passed as template
arguments to a collection class when it’s instantiated. For example, an
UnboundedCollection that uses the unmanaged strategy is instantiated as
UnboundedCollection<MyItemType*, Unmanaged>.
RApp is a system for integrated circuit layout [GA89, AG90]. RApp
must lay out and route wires that connect subsystems on the circuit.
Routing algorithms in RApp are defined as subclasses of an abstract
Router class. Router is a Strategy class.


## стр. 385

Borland’s ObjectWindows [Bor94] uses strategies in dialogs boxes to
ensure that the user enters valid data. For example, numbers might have
to be in a certain range, and a numeric entry field should accept only
digits. Validating that a string is correct can require a table look-up.
ObjectWindows uses Validator objects to encapsulate validation
strategies. Validators are examples of Strategy objects. Data entry fields
delegate the validation strategy to an optional Validator object. The client
attaches a validator to a field if validation is required (an example of an
optional strategy). When the dialog is closed, the entry fields ask their
validators to validate the data. The class library provides validators for
common cases, such as a Range Validator for numbers. New client-
specific validation strategies can be defined easily by subclassing the
Validator class.
Related Patterns
Flyweight (195): Strategy objects often make good flyweights.
Class Behavioral: Template Method
Intent
Define the skeleton of an algorithm in an operation, deferring some steps
to subclasses. Template Method lets subclasses redefine certain steps of
an algorithm without changing the algorithm’s structure.
Motivation
Consider an application framework that provides Application and
Document classes. The Application class is responsible for opening
existing documents stored in an external format, such as a file. A
Document object represents the information in a document once it’s read
from the file.
Applications built with the framework can subclass Application and
Document to suit specific needs. For example, a drawing application
defines Draw Application and DrawDocument subclasses; a spreadsheet
application defines Spreadsheet-Application and SpreadsheetDocument
subclasses.


## стр. 386

The abstract Application class defines the algorithm for opening and
reading a document in its OpenDocument operation:
OpenDocument defines each step for opening a document. It checks if
the document can be opened, creates the application-specific Document
object, adds it to its set of documents, and reads the Document from a
file.
We call OpenDocument a template method. A template method defines
an algorithm in terms of abstract operations that subclasses override to
provide concrete behavior. Application subclasses define the steps of the
algorithm that check if the document can be opened
(CanOpenDocument) and that create the Document
(DoCreateDocument). Document classes define the step that reads the
document (DoRead). The template method also defines an operation that


## стр. 387

lets Application subclasses know when the document is about to be
opened (AboutToOpenDocument), in case they care.
By defining some of the steps of an algorithm using abstract operations,
the template method fixes their ordering, but it lets Application and
Document subclasses vary those steps to suit their needs.
Applicability
The Template Method pattern should be used
• to implement the invariant parts of an algorithm once and leave it up
to subclasses to implement the behavior that can vary.
• when common behavior among subclasses should be factored and
localized in a common class to avoid code duplication. This is a
good example of “refactoring to generalize” as described by Opdyke
and Johnson [OJ93]. You first identify the differences in the existing
code and then separate the differences into new operations. Finally,
you replace the differing code with a template method that calls one
of these new operations.
• to control subclasses extensions. You can define a template method
that calls “hook” operations (see Consequences) at specific points,
thereby permitting extensions only at those points.
Structure
Participants


## стр. 388

• AbstractClass (Application)
– defines abstract primitive operations that concrete subclasses
define to implement steps of an algorithm.
– implements a template method defining the skeleton of an
algorithm. The template method calls primitive operations as well
as operations defined in AbstractClass or those of other objects.
• ConcreteClass (MyApplication)
– implements the primitive operations to carry out subclass-
specific steps of the algorithm.
Collaborations
• ConcreteClass relies on AbstractClass to implement the invariant
steps of the algorithm.
Consequences
Template methods are a fundamental technique for code reuse. They are
particularly important in class libraries, because they are the means for
factoring out common behavior in library classes.
Template methods lead to an inverted control structure that’s sometimes
referred to as “the Hollywood principle,” that is, “Don’t call us, we’ll
call you” [Swe85]. This refers to how a parent class calls the operations
of a subclass and not the other way around.
Template methods call the following kinds of operations:
• concrete operations (either on the ConcreteClass or on client
classes);
• concrete AbstractClass operations (i.e., operations that are generally
useful to subclasses);
• primitive operations (i.e., abstract operations);
• factory methods (see Factory Method (107)); and
• hook operations, which provide default behavior that subclasses
can extend if necessary. A hook operation often does nothing by
default.
It’s important for template methods to specify which operations are
hooks (may be overridden) and which are abstract operations (must be


## стр. 389

overridden). To reuse an abstract class effectively, subclass writers must
understand which operations are designed for overriding.
A subclass can extend a parent class operation’s behavior by overriding
the operation and calling the parent operation explicitly:
Unfortunately, it’s easy to forget to call the inherited operation. We can
transform such an operation into a template method to give the parent
control over how subclasses extend it. The idea is to call a hook
operation from a template method in the parent class. Then subclasses
can then override this hook operation:
HookOperation does nothing in ParentClass:
Subclasses override HookOperation to extend its behavior:
Implementation
Three implementation issues are worth noting:
1. Using C++ access control. In C++, the primitive operations that a
template method calls can be declared protected members. This
ensures that they are only called by the template method. Primitive
operations that must be overridden are declared pure virtual. The
template method itself should not be overridden; therefore you can
make the template method a nonvirtual member function.
2. Minimizing primitive operations. An important goal in designing
template methods is to minimize the number of primitive operations
that a subclass must override to flesh out the algorithm. The more


## стр. 390

operations that need overriding, the more tedious things get for
clients.
3. Naming conventions. You can identify the operations that should be
overridden by adding a prefix to their names. For example, the
MacApp framework for Macintosh applications [App89] prefixes
template method names with “Do-”: “DoCreateDocument”,
“DoRead”, and so forth.
Sample Code
The following C++ example shows how a parent class can enforce an
invariant for its subclasses. The example comes from NeXT’s AppKit
[Add94]. Consider a class View that supports drawing on the screen. View
enforces the invariant that its subclasses can draw into a view only after
it becomes the “focus,” which requires certain drawing state (for
example, colors and fonts) to be set up properly.
We can use a Display template method to set up this state. View defines two
concrete operations, SetFocus and ResetFocus, that set up and clean up the
drawing state, respectively. View’s DoDisplay hook operation performs the
actual drawing. Display calls SetFocus before DoDisplay to setup the drawing state;
Display calls ResetFocus afterwards to release the drawing state.
To maintain the invariant, the View’s clients always call Display, and View
subclasses always override DoDisplay.
DoDisplay does nothing in View:
void View::DoDisplay () { }
Subclasses override it to add their specific drawing behavior:
Known Uses
Template methods are so fundamental that they can be found in almost
every abstract class. Wirfs-Brock et al. [WBWW90, WBJ90] provide a
good overview and discussion of template methods.


## стр. 391

Related Patterns
Factory Methods (107) are often called by template methods. In the
Motivation example, the factory method DoCreateDocument is called by
the template method OpenDocument.
Strategy (315): Template methods use inheritance to vary part of an
algorithm. Strategies use delegation to vary the entire algorithm.
Object Behavioral: Visitor
Intent
Represent an operation to be performed on the elements of an object
structure. Visitor lets you define a new operation without changing the
classes of the elements on which it operates.
Motivation
Consider a compiler that represents programs as abstract syntax trees. It
will need to perform operations on abstract syntax trees for “static
semantic” analyses like checking that all variables are defined. It will
also need to generate code. So it might define operations for type-
checking, code optimization, flow analysis, checking for variables being
assigned values before they’re used, and so on. Moreover, we could use
the abstract syntax trees for pretty-printing, program restructuring, code
instrumentation, and computing various metrics of a program.
Most of these operations will need to treat nodes that represent
assignment statements differently from nodes that represent variables or
arithmetic expressions. Hence there will be one class for assignment
statements, another for variable accesses, another for arithmetic
expressions, and so on. The set of node classes depends on the language
being compiled, of course, but it doesn’t change much for a given
language.


## стр. 392

This diagram shows part of the Node class hierarchy. The problem here
is that distributing all these operations across the various node classes
leads to a system that’s hard to understand, maintain, and change. It will
be confusing to have type-checking code mixed with pretty-printing code
or flow analysis code. Moreover, adding a new operation usually
requires recompiling all of these classes. It would be better if each new
operation could be added separately, and the node classes were
independent of the operations that apply to them.
We can have both by packaging related operations from each class in a
separate object, called a visitor, and passing it to elements of the abstract
syntax tree as it’s traversed. When an element “accepts” the visitor, it
sends a request to the visitor that encodes the element’s class. It also
includes the element as an argument. The visitor will then execute the
operation for that element—the operation that used to be in the class of
the element.
For example, a compiler that didn’t use visitors might type-check a
procedure by calling the TypeCheck operation on its abstract syntax tree.
Each of the nodes would implement TypeCheck by calling TypeCheck
on its components (see the preceding class diagram). If the compiler


## стр. 393

type-checked a procedure using visitors, then it would create a
TypeCheckingVisitor object and call the Accept operation on the abstract
syntax tree with that object as an argument. Each of the nodes would
implement Accept by calling back on the visitor: an assignment node
calls VisitAssignment operation on the visitor, while a variable reference
calls VisitVariableReference. What used to be the TypeCheck operation
in class AssignmentNode is now the VisitAssignment operation on
TypeCheckingVisitor.
To make visitors work for more than just type-checking, we need an
abstract parent class NodeVisitor for all visitors of an abstract syntax
tree. NodeVisitor must declare an operation for each node class. An
application that needs to compute program metrics will define new
subclasses of NodeVisitor and will no longer need to add application-
specific code to the node classes. The Visitor pattern encapsulates the
operations for each compilation phase in a Visitor associated with that
phase.


## стр. 394

With the Visitor pattern, you define two class hierarchies: one for the
elements being operated on (the Node hierarchy) and one for the visitors
that define operations on the elements (the NodeVisitor hierarchy). You
create a new operation by adding a new subclass to the visitor class
hierarchy. As long as the grammar that the compiler accepts doesn’t
change (that is, we don’t have to add new Node subclasses), we can add
new functionality simply by defining new NodeVisitor subclasses.
Applicability
Use the Visitor pattern when
• an object structure contains many classes of objects with differing
interfaces, and you want to perform operations on these objects that
depend on their concrete classes.
• many distinct and unrelated operations need to be performed on
objects in an object structure, and you want to avoid “polluting”
their classes with these operations. Visitor lets you keep related
operations together by defining them in one class. When the object
structure is shared by many applications, use Visitor to put
operations in just those applications that need them.
• the classes defining the object structure rarely change, but you often
want to define new operations over the structure. Changing the
object structure classes requires redefining the interface to all
visitors, which is potentially costly. If the object structure classes


## стр. 395

change often, then it’s probably better to define the operations in
those classes.
Structure
Participants
• Visitor (NodeVisitor)
– declares a Visit operation for each class of ConcreteElement in
the object structure. The operation’s name and signature identifies
the class that sends the Visit request to the visitor. That lets the
visitor determine the concrete class of the element being visited.
Then the visitor can access the element directly through its
particular interface.
• Concrete Visitor (TypeCheckingVisitor)
– implements each operation declared by Visitor. Each operation
implements a fragment of the algorithm defined for the
corresponding class of object in the structure. ConcreteVisitor
provides the context for the algorithm and stores its local state.


## стр. 396

This state often accumulates results during the traversal of the
structure.
• Element (Node)
– defines an Accept operation that takes a visitor as an argument.
• ConcreteElement (AssignmentNode, VariableRefNode)
– implements an Accept operation that takes a visitor as an
argument.
• ObjectStructure (Program)
– can enumerate its elements.
– may provide a high-level interface to allow the visitor to visit its
elements.
– may either be a composite (see Composite (163)) or a collection
such as a list or a set.
Collaborations
• A client that uses the Visitor pattern must create a ConcreteVisitor
object and then traverse the object structure, visiting each element
with the visitor.
• When an element is visited, it calls the Visitor operation that
corresponds to its class. The element supplies itself as an argument
to this operation to let the visitor access its state, if necessary.
The following interaction diagram illustrates the collaborations
between an object structure, a visitor, and two elements:
Consequences


## стр. 397

Some of the benefits and liabilities of the Visitor pattern are as follows:
1. Visitor makes adding new operations easy. Visitors make it easy to
add operations that depend on the components of complex objects.
You can define a new operation over an object structure simply by
adding a new visitor. In contrast, if you spread functionality over
many classes, then you must change each class to define a new
operation.
2. A visitor gathers related operations and separates unrelated ones.
Related behavior isn’t spread over the classes defining the object
structure; it’s localized in a visitor. Unrelated sets of behavior are
partitioned in their own visitor subclasses. That simplifies both the
classes defining the elements and the algorithms defined in the
visitors. Any algorithm-specific data structures can be hidden in the
visitor.
3. Adding new ConcreteElement classes is hard. The Visitor pattern
makes it hard to add new subclasses of Element. Each new
ConcreteElement gives rise to a new abstract operation on Visitor
and a corresponding implementation in every ConcreteVisitor class.
Sometimes a default implementation can be provided in Visitor that
can be inherited by most of the ConcreteVisitors, but this is the
exception rather than the rule.
So the key consideration in applying the Visitor pattern is whether
you are mostly likely to change the algorithm applied over an object
structure or the classes of objects that make up the structure. The
Visitor class hierarchy can be difficult to maintain when new
ConcreteElement classes are added frequently. In such cases, it’s
probably easier just to define operations on the classes that make up
the structure. If the Element class hierarchy is stable, but you are
continually adding operations or changing algorithms, then the
Visitor pattern will help you manage the changes.
4. Visiting across class hierarchies. An iterator (see Iterator (257)) can
visit the objects in a structure as it traverses them by calling their
operations. But an iterator can’t work across object structures with
different types of elements. For example, the Iterator interface
defined on page 263 can access only objects of type Item:


## стр. 398

This implies that all elements the iterator can visit have a common
parent class Item.
Visitor does not have this restriction. It can visit objects that don’t
have a common parent class. You can add any type of object to a
Visitor interface. For example, in
MyType and YourType do not have to be related through inheritance at all.
5. Accumulating state. Visitors can accumulate state as they visit each
element in the object structure. Without a visitor, this state would be
passed as extra arguments to the operations that perform the
traversal, or they might appear as global variables.
6. Breaking encapsulation. Visitor’s approach assumes that the
ConcreteElement interface is powerful enough to let visitors do their
job. As a result, the pattern often forces you to provide public
operations that access an element’s internal state, which may
compromise its encapsulation.
Implementation
Each object structure will have an associated Visitor class. This abstract
visitor class declares a VisitConcreteElement operation for each class of
ConcreteElement defining the object structure. Each Visit operation on
the Visitor declares its argument to be a particular ConcreteElement,
allowing the Visitor to access the interface of the ConcreteElement
directly. Concrete Visitor classes override each Visit operation to
implement visitor-specific behavior for the corresponding
ConcreteElement class.
The Visitor class would be declared like this in C++:


## стр. 399

Each class of ConcreteElement implements an Accept operation that calls
the matching Visit. . . operation on the visitor for that ConcreteElement.
Thus the operation that ends up getting called depends on both the class
of the element and the class of the visitor.10
10We could use function overloading to give these operations the same simple name, like Visit, since the operations are
already differentiated by the parameter they’re passed. There are pros and cons to such overloading. On the one hand, it
reinforces the fact that each operation involves the same analysis, albeit on a different argument. On the other hand, that
might make what’s going on at the call site less obvious to someone reading the code. It really boils down to whether
you believe function overloading is good or not.
The concrete elements are declared as
A CompositeElement class might implement Accept like this:


## стр. 400

Here are two other implementation issues that arise when you apply the
Visitor pattern:
1. Double dispatch. Effectively, the Visitor pattern lets you add
operations to classes without changing them. Visitor achieves this by
using a technique called double-dispatch. It’s a well-known
technique. In fact, some programming languages support it directly
(CLOS, for example). Languages like C++ and Smalltalk support
single-dispatch.
In single-dispatch languages, two criteria determine which operation
will fulfill a request: the name of the request and the type of
receiver. For example, the operation that a GenerateCode request
will call depends on the type of node object you ask. In C++, calling
GenerateCode on an instance of VariableRefNode will call VariableRefNode::GenerateCode
(which generates code for a variable reference). Calling GenerateCode on
an AssignmentNode will call AssignmentNode::GenerateCode (which will generate code
for an assignment). The operation that gets executed depends both
on the kind of request and the type of the receiver.
“Double-dispatch” simply means the operation that gets executed
depends on the kind of request and the types of two receivers. Accept is
a double-dispatch operation. Its meaning depends on two types: the
Visitor’s and the Element’s. Double-dispatching lets visitors request
different operations on each class of element.11


## стр. 401

11If we can have double-dispatch, then why not triple or quadruple, or any other number? Actually, double-dispatch is
just a special case of multiple dispatch, in which the operation is chosen based on any number of types. (CLOS actually
supports multiple dispatch.) Languages that support double- or multiple dispatch lessen the need for the Visitor pattern.
This is the key to the Visitor pattern: The operation that gets
executed depends on both the type of Visitor and the type of
Element it visits. Instead of binding operations statically into the
Element interface, you can consolidate the operations in a Visitor
and use Accept to do the binding at run-time. Extending the Element
interface amounts to defining one new Visitor subclass rather than
many new Element subclasses.
2. Who is responsible for traversing the object structure? A visitor
must visit each element of the object structure. The question is, how
does it get there? We can put responsibility for traversal in any of
three places: in the object structure, in the visitor, or in a separate
iterator object (see Iterator (257)).
Often the object structure is responsible for iteration. A collection
will simply iterate over its elements, calling the Accept operation on
each. A composite will commonly traverse itself by having each
Accept operation traverse the element’s children and call Accept on
each of them recursively.
Another solution is to use an iterator to visit the elements. In C++,
you could use either an internal or external iterator, depending on
what is available and what is most efficient. In Smalltalk, you
usually use an internal iterator using do: and a block. Since internal
iterators are implemented by the object structure, using an internal
iterator is a lot like making the object structure responsible for
iteration. The main difference is that an internal iterator will not
cause double-dispatching—it will call an operation on the visitor
with an element as an argument as opposed to calling an operation
on the element with the visitor as an argument. But it’s easy to use
the Visitor pattern with an internal iterator if the operation on the
visitor simply calls the operation on the element without recursing.
You could even put the traversal algorithm in the visitor, although
you’ll end up duplicating the traversal code in each ConcreteVisitor
for each aggregate ConcreteElement. The main reason to put the
traversal strategy in the visitor is to implement a particularly
complex traversal, one that depends on the results of the operations
on the object structure. We’ll give an example of such a case in the
Sample Code.


## стр. 402

Sample Code
Because visitors are usually associated with composites, we’ll use the
Equipment classes defined in the Sample Code of Composite (163) to
illustrate the Visitor pattern. We will use Visitor to define operations for
computing the inventory of materials and the total cost for a piece of
equipment. The Equipment classes are so simple that using Visitor isn’t really
necessary, but they make it easy to see what’s involved in implementing
the pattern.
Here again is the Equipment class from Composite (163). We’ve augmented it
with an Accept operation to let it work with a visitor.
The Equipment operations return the attributes of a piece of equipment, such
as its power consumption and cost. Subclasses redefine these operations
appropriately for specific types of equipment (e.g., a chassis, drives, and
planar boards).
The abstract class for all visitors of equipment has a virtual function for
each subclass of equipment, as shown next. All of the virtual functions
do nothing by default.


## стр. 403

Equipment subclasses define Accept in basically the same way: It calls the
EquipmentVisitor operation that corresponds to the class that received the Accept
request, like this:
Equipment that contains other equipment (in particular, subclasses of
CompositeEquipment in the Composite pattern) implements Accept by iterating over
its children and calling Accept on each of them. Then it calls the Visit
operation as usual. For example, Chassis::Accept could traverse all the parts in
the chassis as follows:
Subclasses of EquipmentVisitor define particular algorithms over the equipment
structure. The PricingVisitor computes the cost of the equipment structure. It
computes the net price of all simple equipment (e.g., floppies) and the
discount price of all composite equipment (e.g., chassis and buses).


## стр. 404

PricingVisitor will compute the total cost of all nodes in the equipment
structure. Note that PricingVisitor chooses the appropriate pricing policy for a
class of equipment by dispatching to the corresponding member
function. What’s more, we can change the pricing policy of an
equipment structure just by changing the PricingVisitor class.
We can define a visitor for computing inventory like this:


## стр. 405

The InventoryVisitor accumulates the totals for each type of equipment in the
object structure. InventoryVisitor uses an Inventory class that defines an interface
for adding equipment (which we won’t bother defining here).
Here’s how we can use an InventoryVisitor on an equipment structure:
Now we’ll show how to implement the Smalltalk example from the
Interpreter pattern (see page 248) with the Visitor pattern. Like the
previous example, this one is so small that Visitor probably won’t buy us
much, but it provides a good illustration of how to use the pattern.
Further, it illustrates a situation in which iteration is the visitor’s
responsibility.


## стр. 406

The object structure (regular expressions) is made of four classes, and all
of them have an accept: method that takes the visitor as an argument. In
class SequenceExpression, the accept: method is
In class RepeatExpression, the accept: method sends the visitRepeat: message. In class
AlternationExpression, it sends the visitAlternation: message. In class LiteralExpression, it
sends the visitLiteral: message.
The four classes also must have accessing functions that the visitor can
use. For SequenceExpression these are expressionl and expression2; for AlternationExpression
these are alternativel and alternative2; for RepeatExpression it is repetition; and for
LiteralExpression these are components.
The ConcreteVisitor class is REMatchingVisitor. It is responsible for the
traversal because its traversal algorithm is irregular. The biggest
irregularity is that a RepeatExpression will repeatedly traverse its component.
The class REMatchingVisitor has an instance variable inputState. Its methods are
essentially the same as the match: methods of the expression classes in the
Interpreter pattern except they replace the argument named inputState with
the expression node being matched. However, they still return the set of
streams that the expression would match to identify the current state.


## стр. 407

Known Uses
The Smalltalk-80 compiler has a Visitor class called
ProgramNodeEnumerator. It’s used primarily for algorithms that analyze
source code. It isn’t used for code generation or pretty-printing, although
it could be.
IRIS Inventor [Str93] is a toolkit for developing 3-D graphics
applications. Inventor represents a three-dimensional scene as a
hierarchy of nodes, each representing either a geometric object or an
attribute of one. Operations like rendering a scene or mapping an input
event require traversing this hierarchy in different ways. Inventor does
this using visitors called “actions.” There are different visitors for
rendering, event handling, searching, filing, and determining bounding
boxes.
To make adding new nodes easier, Inventor implements a double-
dispatch scheme for C++. The scheme relies on run-time type


## стр. 408

information and a two-dimensional table in which rows represent visitors
and columns represent node classes. The cells store a pointer to the
function bound to the visitor and node class.
Mark Linton coined the term “Visitor” in the X Consortium’s Fresco
Application Toolkit specification [LP93].
Related Patterns
Composite (163): Visitors can be used to apply an operation over an
object structure defined by the Composite pattern.
Interpreter (243): Visitor may be applied to do the interpretation.
Discussion of Behavioral Patterns
Encapsulating Variation
Encapsulating variation is a theme of many behavioral patterns. When an
aspect of a program changes frequently, these patterns define an object
that encapsulates that aspect. Then other parts of the program can
collaborate with the object whenever they depend on that aspect. The
patterns usually define an abstract class that describes the encapsulating
object, and the pattern derives its name from that object.12 For example,
12This theme runs through other kinds of patterns, too. Abstract Factory (87), Builder (97), and Prototype (117) all
encapsulate knowledge about how objects are created. Decorator (175) encapsulates responsibility that can be added to
an object. Bridge (151) separates an abstraction from its implementation, letting them vary independently.
• a Strategy object encapsulates an algorithm (Strategy (315)),
• a State object encapsulates a state-dependent behavior (State (305)),
• a Mediator object encapsulates the protocol between objects
(Mediator (273)), and
• an Iterator object encapsulates the way you access and traverse the
components of an aggregate object (Iterator (257)).
These patterns describe aspects of a program that are likely to change.
Most patterns have two kinds of objects: the new object(s) that
encapsulate the aspect, and the existing object(s) that use the new ones.
Usually the functionality of new objects would be an integral part of the
existing objects were it not for the pattern. For example, code for a
Strategy would probably be wired into the strategy’s Context, and code
for a State would be implemented directly in the state’s Context.


## стр. 409

But not all object behavioral patterns partition functionality like this. For
example, Chain of Responsibility (223) deals with an arbitrary number
of objects (i.e., a chain), all of which may already exist in the system.
Chain of Responsibility illustrates another difference in behavioral
patterns: Not all define static communication relationships between
classes. Chain of Responsibility prescribes communication between an
open-ended number of objects. Other patterns involve objects that are
passed around as arguments.
Objects as Arguments
Several patterns introduce an object that’s always used as an argument.
One of these is Visitor (331). A Visitor object is the argument to a
polymorphic Accept operation on the objects it visits. The visitor is
never considered a part of those objects, even though the conventional
alternative to the pattern is to distribute Visitor code across the object
structure classes.
Other patterns define objects that act as magic tokens to be passed
around and invoked at a later time. Both Command (233) and Memento
(283) fall into this category. In Command, the token represents a request;
in Memento, it represents the internal state of an object at a particular
time. In both cases, the token can have a complex internal representation,
but the client is never aware of it. But even here there are differences.
Polymorphism is important in the Command pattern, because executing
the Command object is a polymorphic operation. In contrast, the
Memento interface is so narrow that a memento can only be passed as a
value. So it’s likely to present no polymorphic operations at all to its
clients.
Should Communication be Encapsulated or Distributed?
Mediator (273) and Observer (293) are competing patterns. The
difference between them is that Observer distributes communication by
introducing Observer and Subject objects, whereas a Mediator object
encapsulates the communication between other objects.
In the Observer pattern, there is no single object that encapsulates a
constraint. Instead, the Observer and the Subject must cooperate to
maintain the constraint. Communication patterns are determined by the
way observers and subjects are interconnected: a single subject usually
has many observers, and sometimes the observer of one subject is a


## стр. 410

subject of another observer. The Mediator pattern centralizes rather than
distributes. It places the responsibility for maintaining a constraint
squarely in the mediator.
We’ve found it easier to make reusable Observers and Subjects than to
make reusable Mediators. The Observer pattern promotes partitioning
and loose coupling between Observer and Subject, and that leads to
finer-grained classes that are more apt to be reused.
On the other hand, it’s easier to understand the flow of communication in
Mediator than in Observer. Observers and subjects are usually connected
shortly after they’re created, and it’s hard to see how they are connected
later in the program. If you know the Observer pattern, then you
understand that the way observers and subjects are connected is
important, and you also know what connections to look for. However,
the indirection that Observer introduces will still make a system harder
to understand.
Observers in Smalltalk can be parameterized with messages to access the
Subject state, and so they are even more reusable than they are in C++.
This makes Observer more attractive than Mediator in Smalltalk. Thus a
Smalltalk programmer will often use Observer where a C++ programmer
would use Mediator.
Decoupling Senders and Receivers
When collaborating objects refer to each other directly, they become
dependent on each other, and that can have an adverse impact on the
layering and reusability of a system. Command, Observer, Mediator, and
Chain of Responsibility address how you can decouple senders and
receivers, but with different trade-offs.
The Command pattern supports decoupling by using a Command object
to define the binding between a sender and receiver:


## стр. 411

The Command object provides a simple interface for issuing the request
(that is, the Execute operation). Defining the sender-receiver connection
in a separate object lets the sender work with different receivers. It keeps
the sender decoupled from the receivers, making senders easy to reuse.
Moreover, you can reuse the Command object to parameterize a receiver
with different senders. The Command pattern nominally requires a
subclass for each sender-receiver connection, although the pattern
describes implementation techniques that avoid subclassing.
The Observer pattern decouples senders (subjects) from receivers
(observers) by defining an interface for signaling changes in subjects.
Observer defines a looser sender-receiver binding than Command, since
a subject may have multiple observers, and their number can vary at run-
time.
The Subject and Observer interfaces in the Observer pattern are designed
for communicating changes. Therefore the Observer pattern is best for
decoupling objects when there are data dependencies between them.
The Mediator pattern decouples objects by having them refer to each
other indirectly through a Mediator object.


## стр. 412

A Mediator object routes requests between Colleague objects and
centralizes their communication. Consequently, colleagues can only talk
to each other through the Mediator interface. Because this interface is
fixed, the Mediator might have to implement its own dispatching scheme
for added flexibility. Requests can be encoded and arguments packed in
such a way that colleagues can request an open-ended set of operations.
The Mediator pattern can reduce subclassing in a system, because it
centralizes communication behavior in one class instead of distributing it
among subclasses. However, ad hoc dispatching schemes often decrease
type safety.
Finally, the Chain of Responsibility pattern decouples the sender from
the receiver by passing the request along a chain of potential receivers:
Since the interface between senders and receivers is fixed, Chain of
Responsibility may also require a custom dispatching scheme. Hence it


## стр. 413

has the same type-safety drawbacks as Mediator. Chain of Responsibility
is a good way to decouple the sender and the receiver if the chain is
already part of the system’s structure, and one of several objects may be
in a position to handle the request. Moreover, the pattern offers added
flexibility in that the chain can be changed or extended easily.
Summary
With few exceptions, behavioral design patterns complement and
reinforce each other. A class in a chain of responsibility, for example,
will probably include at least one application of Template Method (325).
The template method can use primitive operations to determine whether
the object should handle the request and to choose the object to forward
to. The chain can use the Command pattern to represent requests as
objects. Interpreter (243) can use the State pattern to define parsing
contexts. An iterator can traverse an aggregate, and a visitor can apply an
operation to each element in the aggregate.
Behavioral patterns work well with other patterns, too. For example, a
system that uses the Composite (163) pattern might use a visitor to
perform operations on components of the composition. It could use
Chain of Responsibility to let components access global properties
through their parent. It could also use Decorator (175) to override these
properties on parts of the composition. It could use the Observer pattern
to tie one object structure to another and the State pattern to let a
component change its behavior as its state changes. The composition
itself might be created using the approach in Builder (97), and it might
be treated as a Prototype (117) by some other part of the system.
Well-designed object-oriented systems are just like this—they have
multiple patterns embedded in them—but not because their designers
necessarily thought in these terms. Composition at the pattern level
rather than the class or object levels lets us achieve the same synergy
with greater ease.


## стр. 414




## стр. 415

Chapter 6. Conclusion
It’s possible to argue that this book hasn’t accomplished much. After all,
it doesn’t present any algorithms or programming techniques that haven’t
been used before. It doesn’t give a rigorous method for designing
systems, nor does it develop a new theory of design—it just documents
existing designs. You could conclude that it makes a reasonable tutorial,
perhaps, but it certainly can’t offer much to an experienced object-
oriented designer.
We hope you think differently. Cataloging design patterns is important. It
gives us standard names and definitions for the techniques we use. If we
don’t study design patterns in software, we won’t be able to improve
them, and it’ll be harder to come up with new ones.
This book is only a start. It contains some of the most common design
patterns that expert object-oriented designers use, and yet people hear
and learn about them solely by word of mouth or by studying existing
systems. Early drafts of the book prompted other people to write down
the design patterns they use, and it should prompt even more in its
current form. We hope this will mark the start of a movement to
document the expertise of software practitioners.
This chapter discusses the impact we think design patterns will have,
how they are related to other work in design, and how you can get
involved in finding and cataloging patterns.
6.1 What to Expect from Design Patterns
Here are several ways in which the design patterns in this book can
affect the way you design object-oriented software, based on our day-to-
day experience with them.
A Common Design Vocabulary
Studies of expert programmers for conventional languages have shown
that knowledge and experience isn’t organized simply around syntax but
in larger conceptual structures such as algorithms, data structures and
idioms [AS85, Cop92, Cur89, SS86], and plans for fulfilling a particular
goal [SE84]. Designers probably don’t think about the notation they’re


## стр. 416

using for recording the design as much as they try to match the current
design situation against plans, algorithms, data structures, and idioms
they have learned in the past.
Computer scientists name and catalog algorithms and data structures, but
we don’t often name other kinds of patterns. Design patterns provide a
common vocabulary for designers to use to communicate, document, and
explore design alternatives. Design patterns make a system seem less
complex by letting you talk about it at a higher level of abstraction than
that of a design notation or programming language. Design patterns raise
the level at which you design and discuss design with your colleagues.
Once you’ve absorbed the design patterns in this book, your design
vocabulary will almost certainly change. You will speak directly in terms
of the names of the design patterns. You’ll find yourself saying things
like, “Let’s use an Observer here,” or, “Let’s make a Strategy out of
these classes.”
A Documentation and Learning Aid
Knowing the design patterns in this book makes it easier to understand
existing systems. Most large object-oriented systems use these design
patterns. People learning object-oriented programming often complain
that the systems they’re working with use inheritance in convoluted ways
and that it’s difficult to follow the flow of control. In large part this is
because they do not understand the design patterns in the system.
Learning these design patterns will help you understand existing object-
oriented systems.
These design patterns can also make you a better designer. They provide
solutions to common problems. If you work with object-oriented systems
long enough, you’ll probably learn these design patterns on your own.
But reading the book will help you learn them much faster. Learning
these patterns will help a novice act more like an expert.
Moreover, describing a system in terms of the design patterns that it uses
will make it a lot easier to understand. Otherwise, people will have to
reverse-engineer the design to unearth the patterns it uses. Having a
common vocabulary means you don’t have to describe the whole design
pattern; you can just name it and expect your reader to know it. A reader
who doesn’t know the patterns will have to look them up at first, but
that’s still easier than reverse-engineering.


## стр. 417

We use these patterns in our own designs, and we’ve found them
invaluable. Yet we use the patterns in arguably naive ways. We use them
to pick names for classes, to think about and teach good design, and to
describe designs in terms of the sequence of design patterns we applied
[BJ94]. It’s easy to imagine more sophisticated ways of using patterns,
such as pattern-based CASE tools or hypertext documents. But patterns
are a big help even without sophisticated tools.
An Adjunct to Existing Methods
Object-oriented design methods are supposed to promote good design, to
teach new designers how to design well, and to standardize the way
designs are developed. A design method typically defines a set of
notations (usually graphical) for modeling various aspects of a design,
along with a set of rules that govern how and when to use each notation.
Design methods usually describe problems that occur in a design, how to
resolve them, and how to evaluate design. But they haven’t been able to
capture the experience of expert designers.
We believe our design patterns are an important piece that’s been missing
from object-oriented design methods. The design patterns show how to
use primitive techniques such as objects, inheritance, and polymorphism.
They show how to parameterize a system with an algorithm, a behavior,
a state, or the kind of objects it’s supposed to create. Design patterns
provide a way to describe more of the “why” of a design and not just
record the results of your decisions. The Applicability, Consequences,
and Implementation sections of the design patterns help guide you in the
decisions you have to make.
Design patterns are especially useful in turning an analysis model into an
implementation model. Despite many claims that promise a smooth
transition from object-oriented analysis to design, in practice the
transition is anything but smooth. A flexible and reusable design will
contain objects that aren’t in the analysis model. The programming
language and class libraries you use affect the design. Analysis models
often must be redesigned to make them reusable. Many of the design
patterns in the catalog address these issues, which is why we call them
design patterns.
A full-fledged design method requires more kinds of patterns than just
design patterns. There can also be analysis patterns, user interface design


## стр. 418

patterns, or performance-tuning patterns. But the design patterns are an
essential part, one that’s been missing until now.
A Target for Refactoring
One of the problems in developing reusable software is that it often has
to be reorganized or refactored [OJ90]. Design patterns help you
determine how to reorganize a design, and they can reduce the amount of
refactoring you need to do later.
The lifecycle of object-oriented software has several phases. Brian Foote
identifies these phases as the prototyping, expansionary, and
consolidating phases [Foo92].
The prototyping phase is a flurry of activity as the software is brought to
life through rapid prototyping and incremental changes, until it meets an
initial set of requirements and reaches adolescence. At this point, the
software usually consists of class hierarchies that closely reflect entities
in the initial problem domain. The main kind of reuse is white-box reuse
by inheritance.
Once the software has reached adolescence and is put into service, its
evolution is governed by two conflicting needs: (1) the software must
satisfy more requirements, and (2) the software must be more reusable.
New requirements usually add new classes and operations and perhaps
whole class hierarchies. The software goes through an expansionary
phase to meet new requirements. This can’t continue for long, however.
Eventually the software will become too inflexible and arthritic for
further change. The class hierarchies will no longer match any problem
domain. Instead they’ll reflect many problem domains, and classes will
define many unrelated operations and instance variables.
To continue to evolve, the software must be reorganized in a process
known as refactoring. This is the phase in which frameworks often
emerge. Refactoring involves tearing apart classes into special- and
general-purpose components, moving operations up or down the class
hierarchy, and rationalizing the interfaces of classes. This consolidation
phase produces many new kinds of objects, often by decomposing
existing objects and using object composition instead of inheritance.
Hence black-box reuse replaces white-box reuse. The continual need to
satisfy more requirements along with the need for more reuse propels
object-oriented software through repeated phases of expansion and


## стр. 419

consolidation—expansion as new requirements are satisfied, and
consolidation as the software becomes more general.
This cycle is unavoidable. But good designers are aware of the changes
that can prompt refactorings. Good designers also know class and object
structures that can help avoid refactorings—their designs are robust in
the face of requirement changes. A thorough requirements analysis will
highlight those requirements that are likely to change during the life of
the software, and a good design will be robust to them.
Our design patterns capture many of the structures that result from
refactoring. Using these patterns early in the life of a design prevents
later refactorings. But even if you don’t see how to apply a pattern until
after you’ve built your system, the pattern can still show you how to
change it. Design patterns thus provide targets for your refactorings.
6.2 A Brief History
The catalog began as a part of Erich’s Ph.D. thesis [Gam91, Gam92].
Roughly half of the current patterns were in his thesis. By OOPSLA ’91
it was officially an independent catalog, and Richard had joined Erich to
work on it. John started working on it soon thereafter. By OOPSLA ’92,
Ralph had joined the group. We worked hard to make the catalog fit for


## стр. 420

publication at ECOOP ’93, but soon we realized that a 90-page paper
was not going to be accepted. So we summarized the catalog and
submitted the summary, which was accepted. We decided to turn the
catalog into a book shortly thereafter.
Our names for the patterns have changed a little along the way.
“Wrapper” became “Decorator,” “Glue” became “Facade,” “Solitaire”
became “Singleton,” and “Walker” became “Visitor.” A couple of
patterns got dropped because they didn’t seem important enough. But
otherwise the set of patterns in the catalog has changed little since the
end of 1992. The patterns themselves, however, have evolved
tremendously.
In fact, noticing that something is a pattern is the easy part. All four of us
are actively working on building object-oriented systems, and we’ve
found that it’s easy to spot patterns when you look at enough systems.
But finding patterns is much easier than describing them.
If you build systems and then reflect on what you build, you will see
patterns in what you do. But it’s hard to describe patterns so that people
who don’t know them will understand them and realize why they are
important. Experts immediately recognized the value of the catalog in its
early stages. But the only ones who could understand the patterns were
those who had already used them.
Since one of the main purposes of the book was to teach object-oriented
design to new designers, we knew we had to improve the catalog. We
expanded the average size of a pattern from less than 2 to more than 10
pages by including a detailed motivating example and sample code. We
also started examining the trade-offs and the various ways of
implementing the pattern. This made the patterns easier to learn.
Another important change over the past year has been a greater emphasis
on the problem that a pattern solves. It’s easiest to see a pattern as a
solution, as a technique that can be adapted and reused. It’s harder to see
when it is appropriate—to characterize the problems it solves and the
context in which it’s the best solution. In general, it’s easier to see what
someone is doing than to know why, and the “why” for a pattern is the
problem it solves. Knowing the purpose of a pattern is important too,
because it helps us choose patterns to apply. It also helps us understand
the design of existing systems. A pattern author must determine and
characterize the problem that the pattern solves, even if you have to do it
after you’ve discovered its solution.


## стр. 421

6.3 The Pattern Community
We aren’t the only ones interested in writing books that catalog the
patterns experts use. We are a part of a larger community interested in
patterns in general and software-related patterns in particular.
Christopher Alexander is the architect who first studied patterns in
buildings and communities and developed a “pattern language” for
generating them. His work has inspired us time and again. So it’s fitting
and worthwhile to compare our work to his. Then we’ll look at others’
work in software-related patterns.
Alexander’s Pattern Languages
There are many ways in which our work is like Alexander’s. Both are
based on observing existing systems and looking for patterns in them.
Both have templates for describing patterns (although our templates are
quite different). Both rely on natural language and lots of examples to
describe patterns rather than formal languages, and both give rationales
for each pattern.
But there are just as many ways in which our works are different:
1. People have been making buildings for thousands of years, and there
are many classic examples to draw upon. We have been making
software systems for a relatively short time, and few are considered
classics.
2. Alexander gives an order in which his patterns should be used; we
have not.
3. Alexander’s patterns emphasize the problems they address, whereas
design patterns describe the solutions in more detail.
4. Alexander claims his patterns will generate complete buildings. We
do not claim that our patterns will generate complete programs.
When Alexander claims you can design a house simply by applying his
patterns one after another, he has goals similar to those of object-oriented
design methodologists who give step-by-step rules for design. Alexander
doesn’t deny the need for creativity; some of his patterns require
understanding the living habits of the people who will use the building,
and his belief in the “poetry” of design implies a level of expertise
beyond the pattern language itself.1 But his description of how patterns
generate designs implies that a pattern language can make the design
process deterministic and repeatable.


## стр. 422

1See “The poetry of the language” [AIS+77].
The Alexandrian point of view has helped us focus on design trade-offs
—the different “forces” that help shape a design. His influence made us
work harder to understand the applicability and consequences of our
patterns. It also kept us from worrying about defining a formal
representation of patterns. Although such a representation might make
automating patterns possible, at this stage it’s more important to explore
the space of design patterns than to formalize it.
From Alexander’s point of view, the patterns in this book do not form a
pattern language. Given the variety of software systems that people
build, it’s hard to see how we could provide a “complete” set of patterns,
one that offers step-by-step instructions for designing an application. We
can do that for certain classes of applications, such as report-writing or
making a forms-entry system. But our catalog is just a collection of
related patterns; we can’t pretend it’s a pattern language.
In fact, we think it’s unlikely that there will ever be a complete pattern
language for software. But it’s certainly possible to make one that is
more complete. Additions would have to include frameworks and how to
use them [Joh92], patterns for user interface design [BJ94], analysis
patterns [Coa92], and all the other aspects of developing software.
Design patterns are just a part of a larger pattern language for software.
Patterns in Software
Our first collective experience in the study of software architecture was
at an OOPSLA ’91 workshop led by Bruce Anderson. The workshop was
dedicated to developing a handbook for software architects. (Judging
from this book, we suspect “architecture encyclopedia” will be a more
appropriate name than “architecture handbook.”) That first workshop has
led to a series of meetings, the most recent of which being the first
conference on Pattern Languages of Programs held in August 1994. This
has created a community of people interested in documenting software
expertise.
Of course, others have had this goal as well. Donald Knuth’s The Art of
Computer Programming [Knu73] was one of the first attempts to catalog
software knowledge, though he focused on describing algorithms. Even
so, the task proved too great to finish. The Graphics Gems series [Gla90,
Arv91, Kir92] is another catalog of design knowledge, though it too
tends to focus on algorithms. The Domain Specific Software


## стр. 423

Architecture program sponsored by the U.S. Department of Defense
[GM92] concentrates on gathering architectural information. The
knowledge-based software engineering community tries to represent
software-related knowledge in general. There are many other groups
with goals at least a little like ours.
James Coplien’s Advanced C++: Programming Styles and Idioms
[Cop92] has influenced us, too. The patterns in his book tend to be more
C++-specific than our design patterns, and his book contains lots of
lower-level patterns as well. But there is some overlap, as we point out in
our patterns. Jim has been active in the pattern community. He’s
currently working on patterns that describe people’s roles in software
development organizations.
There are a lot of other places in which to find descriptions of patterns.
Kent Beck was one of the first people in the software community to
advocate Christopher Alexander’s work. In 1993 he started writing a
column in The Smalltalk Report on Smalltalk patterns. Peter Coad has
also been collecting patterns for some time. His paper on patterns seems
to us to contain mostly analysis patterns [Coa92]; we haven’t seen his
latest patterns, though we know he is still working on them. We’ve heard
of several books on patterns that are in the works, but we haven’t seen
any of them, either. All we can do is let you know they’re coming. One
of these books will be from the Pattern Languages of Programs
conference.
6.4 An Invitation
What can you do if you are interested in patterns? First, use them and
look for other patterns that fit the way you design. A lot of books and
articles about patterns will be coming out in the next few years, so there
will be plenty of sources for new patterns. Develop your vocabulary of
patterns, and use it. Use it when you talk with other people about your
designs. Use it when you think and write about them.
Second, be a critical consumer. The design pattern catalog is the result of
hard work, not just ours but that of dozens of reviewers who gave us
feedback. If you spot a problem or believe more explanation is needed,
contact us. The same goes for any other catalog of patterns: Give the
authors feedback! One of the great things about patterns is that they
move design decisions out of the realm of vague intuition. They let
authors be explicit about the trade-offs they make. This makes it easier to


## стр. 424

see what is wrong with their patterns and to argue with them. Take
advantage of that.
Third, look for patterns you use, and write them down. Make them a part
of your documentation. Show them to other people. You don’t have to be
in a research lab to find patterns. In fact, finding relevant patterns is
nearly impossible if you don’t have practical experience. Feel free to
write your own catalog of patterns...but make sure someone else helps
you beat them into shape!
6.5 A Parting Thought
The best designs will use many design patterns that dovetail and
intertwine to produce a greater whole. As Christopher Alexander says:
It is possible to make buildings by stringing together patterns,
in a rather loose way. A building made like this, is an
assembly of patterns. It is not dense. It is not profound. But it
is also possible to put patterns together in such a way that
many patterns overlap in the same physical space: the
building is very dense; it has many meanings captured in a
small space; and through this density, it becomes profound.
A Pattern Language [AIS+77, page xli]


## стр. 425




## стр. 426

Appendix A. Glossary
abstract class A class whose primary purpose is to define an interface.
An abstract class defers some or all of its implementation to
subclasses. An abstract class cannot be instantiated.
abstract coupling Given a class A that maintains a reference to an
abstract class B, class A is said to be abstractly coupled to B. We
call this abstract coupling because A refers to a type of object, not a
concrete object.
abstract operation An operation that declares a signature but doesn’t
implement it. In C++, an abstract operation corresponds to a pure
virtual member function.
acquaintance relationship A class that refers to another class has an
acquaintance with that class.
aggregate object An object that’s composed of subobjects. The
subobjects are called the aggregate’s parts, and the aggregate is
responsible for them.
aggregation relationship The relationship of an aggregate object to its
parts. A class defines this relationship for its instances (e.g.,
aggregate objects).
black-box reuse A style of reuse based on object composition.
Composed objects reveal no internal details to each other and are
thus analogous to “black boxes.”
class A class defines an object’s interface and implementation. It
specifies the object’s internal representation and defines the
operations the object can perform.
class diagram A diagram that depicts classes, their internal structure and
operations, and the static relationships between them.
class operation An operation targeted to a class and not to an individual
object. In C++, class operations are are called static member
functions.


## стр. 427

concrete class A class having no abstract operations. It can be
instantiated.
constructor In C++, an operation that is automatically invoked to
initialize new instances.
coupling The degree to which software components depend on each
other.
delegation An implementation mechanism in which an object forwards
or delegates a request to another object. The delegate carries out
the request on behalf of the original object.
design pattern A design pattern systematically names, motivates, and
explains a general design that addresses a recurring design problem
in object-oriented systems. It describes the problem, the solution,
when to apply the solution, and its consequences. It also gives
implementation hints and examples. The solution is a general
arrangement of objects and classes that solve the problem. The
solution is customized and implemented to solve the problem in a
particular context.
destructor In C++, an operation that is automatically invoked to finalize
an object that is about to be deleted.
dynamic binding The run-time association of a request to an object and
one of its operations. In C++, only virtual functions are
dynamically bound.
encapsulation The result of hiding a representation and implementation
in an object. The representation is not visible and cannot be
accessed directly from outside the object. Operations are the only
way to access and modify an object’s representation.
framework A set of cooperating classes that makes up a reusable design
for a specific class of software. A framework provides architectural
guidance by partitioning the design into abstract classes and
defining their responsibilities and collaborations. A developer
customizes the framework to a particular application by subclassing
and composing instances of framework classes.


## стр. 428

friend class In C++, a class that has the same access rights to the
operations and data of a class as that class itself.
inheritance A relationship that defines one entity in terms of another.
Class inheritance defines a new class in terms of one or more
parent classes. The new class inherits its interface and
implementation from its parents. The new class is called a subclass
or (in C++) a derived class. Class inheritance combines interface
inheritance and implementation inheritance. Interface
inheritance defines a new interface in terms of one or more existing
interfaces. Implementation inheritance defines a new
implementation in terms of one or more existing implementations.
instance variable A piece of data that defines part of an object’s
representation. C++ uses the term data member.
interaction diagram A diagram that shows the flow of requests between
objects.
interface The set of all signatures defined by an object’s operations. The
interface describes the set of requests to which an object can
respond.
metaclass Classes are objects in Smalltalk. A metaclass is the class of a
class object.
mixin class A class designed to be combined with other classes through
inheritance. Mixin classes are usually abstract.
object A run-time entity that packages both data and the procedures that
operate on that data.
object composition Assembling or composing objects to get more
complex behavior.
object diagram A diagram that depicts a particular object structure at
run-time.
object reference A value that identifies another object.
operation An object’s data can be manipulated only by its operations. An
object performs an operation when it receives a request. In C++,


## стр. 429

operations are called member functions. Smalltalk uses the term
method.
overriding Redefining an operation (inherited from a parent class) in a
subclass.
parameterized type A type that leaves some constituent types
unspecified. The unspecified types are supplied as parameters at the
point of use. In C++, parameterized types are called templates.
parent class The class from which another class inherits. Synonyms are
superclass (Smalltalk), base class (C++), and ancestor class.
polymorphism The ability to substitute objects of matching interface for
one another at run-time.
private inheritance In C++, a class inherited solely for its
implementation.
protocol Extends the concept of an interface to include the allowable
sequences of requests.
receiver The target object of a request.
request An object performs an operation when it receives a
corresponding request from another object. A common synonym
for request is message.
signature An operation’s signature defines its name, parameters, and
return value.
subclass A class that inherits from another class. In C++, a subclass is
called a derived class.
subsystem An independent group of classes that collaborate to fulfill a
set of responsibilities.
subtype A type is a subtype of another if its interface contains the
interface of the other type.
supertype The parent type from which a type inherits.


## стр. 430

toolkit A collection of classes that provides useful functionality but does
not define the design of an application.
type The name of a particular interface.
white-box reuse A style of reuse based on class inheritance. A subclass
reuses the interface and implementation of its parent class, but it
may have access to otherwise private aspects of its parent.


## стр. 431




## стр. 432

Appendix B. Guide to Notation
We use diagrams throughout the book to illustrate important ideas. Some
diagrams are informal, like a screen shot of a dialog box or a schematic
showing a tree of objects. But the design patterns in particular use more
formal notations to denote relationships and interactions between classes
and objects. This appendix describes these notations in detail.
We use three different diagrammatic notations:
1. A class diagram depicts classes, their structure, and the static
relationships between them.
2. An object diagram depicts a particular object structure at run-time.
3. An interaction diagram shows the flow of requests between
objects.
Each design pattern includes at least one class diagram. The other
notations are used as needed to supplement the discussion. The class and
object diagrams are based on OMT (Object Modeling Technique)
[RBP+91, Rum94].1 The interaction diagrams are taken from Objectory
[JCJO92] and the Booch method [Boo94]. These notations are
summarized on the inside back cover of the book.
1OMT uses the term “object diagram” to refer to class diagrams. We use “object diagram” exclusively to refer to diagrams
of object structures.
B.1 Class Diagram
Figure B.1a shows the OMT notation for abstract and concrete classes. A
class is denoted by a box with the class name in bold type at the top. The
key operations of the class appear below the class name. Any instance
variables appear below the operations.
Figure B.1: Class diagram notation


## стр. 433

Type information is optional; we use the C++ convention, which puts the
type name before the name of the operation (to signify the return type),
instance variable, or actual parameter. Slanted type indicates that the
class or operation is abstract.
In some design patterns it’s helpful to see where client classes reference
Participant classes. When a pattern includes a Client class as one of its
participants (meaning the client has a responsibility in the pattern), the
Client appears as an ordinary class. This is true in Flyweight (195), for
example. When the pattern does not include a Client participant (i.e.,
clients have no responsibilities in the pattern), but including it
nevertheless clarifies which pattern participants interact with clients,
then the Client class is shown in gray, as shown in Figure B.1b. An
example is Proxy (207). A gray Client also makes it clear that we haven’t
accidentally omitted the Client from the Participants discussion.
Figure B.1c shows various relationships between classes. The OMT
notation for class inheritance is a triangle connecting a subclass


## стр. 434

(LineShape in the figure) to its parent class (Shape). An object reference
representing a part-of or aggregation relationship is indicated by an
arrowheaded line with a diamond at the base. The arrow points to the
class that is aggregated (e.g., Shape). An arrowheaded line without the
diamond denotes acquaintance (e.g., a LineShape keeps a reference to a
Color object, which other shapes may share). A name for the reference
may appear near the base to distinguish it from other references.2
2OMT also defines associations between classes, which appear as plain lines between class boxes. Associations are
bidirectional. Although associations are appropriate during analysis, we feel they’re too high-level for expressing the
relationships in design patterns, simply because associations must be mapped down to object references or pointers
during design. Object references are intrinsically directed and are therefore better suited to the relationships that concern
us. For example, Drawing knows about Shapes, but the Shapes don’t know about the Drawing they’re in. You can’t
express this relationship with associations alone.
Another useful thing to show is which classes instantiate which others.
We use a dashed arrowheaded line to indicate this, since OMT doesn’t
support it. We call this the “creates” relationship. The arrow points to the
class that’s instantiated. In Figure B.1c, CreationTool creates LineShape
objects.
OMT also defines a filled circle to mean “more than one.” When the
circle appears at the head of a reference, it means multiple objects are
being referenced or aggregated. Figure B.1c shows that Drawing
aggregates multiple objects of type Shape.
Finally, we’ve augmented OMT with pseudocode annotations to let us
sketch the implementations of operations. Figure B.1d shows the
pseudocode annotation for the Draw operation on the Drawing class.
B.2 Object Diagram
An object diagram shows instances exclusively. It provides a snapshot of
the objects in a design pattern. The objects are named “aSomething”,
where Something is the class of the object. Our symbol for an object
(modified slightly from standard OMT) is a rounded box with a line
separating the object name from any object references. Arrows indicate
the object referenced. Figure B.2 shows an example.
Figure B.2: Object diagram notation


## стр. 435

B.3 Interaction Diagram
An interaction diagram shows the order in which requests between
objects get executed. Figure B.3 is an interaction diagram that shows
how a shape gets added to a drawing.
Figure B.3: Interaction diagram notation
Time flows from top to bottom in an interaction diagram. A solid vertical
line indicates the lifetime of a particular object. The naming convention


## стр. 436

for objects is the same as for object diagrams—the class name prefixed
by the letter “a” (e.g., aShape). If the object doesn’t get instantiated until
after the beginning of time as recorded in the diagram, then its vertical
line appears dashed until the point of creation.
A vertical rectangle shows that an object is active; that is, it is handling a
request. The operation can send requests to other objects; these are
indicated with a horizontal arrow pointing to the receiving object. The
name of the request is shown above the arrow. A request to create an
object is shown with a dashed arrowheaded line. A request to the sending
object itself points back to the sender.
Figure B.3 shows that the first request is from aCreationTool to create
aLineShape. Later, aLineShape is Added to aDrawing, which prompts
aDrawing to send a Refresh request to itself. Note that aDrawing sends a
Draw request to aLineShape as part of the Refresh operation.


## стр. 437




## стр. 438

Appendix C. Foundation Classes
This appendix documents the foundation classes we use in the C++
sample code of several design patterns. We’ve intentionally kept the
classes simple and minimal. We describe the following classes:
• List, an ordered list of objects.
• Iterator, the interface for accessing an aggregate’s objects in a
sequence.
• ListIterator, an iterator for traversing a List.
• Point, a two-dimensional point.
• Rect, an axis-aligned rectangle.
Some newer C++ standard types may not be available on all compilers.
In particular, if your compiler doesn’t define bool, then define it manually
as
C.1 List
The List class template provides a basic container for storing an ordered
list of objects. List stores elements by value, which means it works for
built-in types as well as class instances. For example, List<int> declares a
list of ints. But most of the patterns use List to store pointers to objects, as
in List<Glyph*>. That way List can be used for heterogeneous lists.
For convenience, List also provides synonyms for stack operations, which
make code that uses List for stacks more explicit without defining another
class.


## стр. 439

The following sections describe these operations in greater detail.
Construction, Destruction, Initialization, and Assignment
List(long size)
initializes the list. The size parameter is a hint for the initial number
of elements.
List(List&)
overrides the default copy constructor so that member data are
initialized properly.
~List()
frees the list’s internal data structures but not the elements in the
list. The class is not designed for subclassing; therefore the


## стр. 440

destructor isn’t virtual.
List& operator=(const List&)
implements the assignment operation to assign member data
properly.
Accessing
These operations provide basic access to the list’s elements.
long Count() const
returns the number of objects in the list.
Item& Get (long index) const
returns the object at the given index.
Item& First() const
returns the first object in the list.
Item& Last() const
returns the last object in the list.
Adding
void Append(const Item&)
adds the argument to the list, making it the last element.
void Prepend(const Item&)
adds the argument to the list, making it the first element.
Removing
void Remove(const Item&)
removes the given element from the list. This operation requires that
the type of elements in the list supports the == operator for
comparison.
void RemoveFirst()
removes the first element from the list.
void RemoveLast()
removes the last element from the list.
void RemoveAll()
removes all elements from the list.
Stack Interface
Item& Top() const
returns the top element (when the List is viewed as a stack).


## стр. 441

void Push(const Item&)
pushes the element onto the stack.
Item& Pop()
pops the top element from the stack.
C.2 Iterator
Iterator is an abstract class that defines a traversal interface for aggregates.
The operations do the following:
virtual void First()
positions the iterator to the first object in the aggregate.
virtual void Next()
positions the iterator to the next object in the sequence.
virtual bool IsDone() const
returns true when there are no more objects in the sequence.
virtual Item CurrentItem() const
returns the object at the current position in the sequence.
C.3 ListIterator
ListIterator implements the Iterator interface to traverse List objects. Its
constructor takes a list to traverse as an argument.


## стр. 442

C.4 Point
Point represents a point in a two-dimensional Cartesian coordinate space.
Point supports some minimal vector arithmetic. The coordinates of a Point
are defined as
typedef float Coord;
Point’s operations are self-explanatory.


## стр. 443

The static member Zero represents Point (0, 0).
C.5 Rect
Rect represents an axis-aligned rectangle. A Rect is defined by an origin
point and an extent (that is, width and height). The Rect operations are
self-explanatory.


## стр. 444

The static member Zero is equivalent to the rectangle
Rect(Point(0, 0), Point(0, 0));


## стр. 445




## стр. 446

Bibliography
[Add94]
Addison-Wesley, Reading, MA. NEXTSTEP General
Reference: Release 3, Volumes 1 and 2, 1994.
[AG90]
D.B. Anderson and S. Gossain. Hierarchy evolution and the
software lifecycle. In TOOLS ’90 Conference Proceedings,
pages 41-50, Paris, June 1990. Prentice Hall.
[AIS+77]
Christopher Alexander, Sara Ishikawa, Murray Silverstein,
Max Jacobson, Ingrid Fiksdahl-King, and Shlomo Angel. A
Pattern Language. Oxford University Press, New York, 1977.
[App89]
Apple Computer, Inc., Cupertino, CA. Macintosh Programmers
Workshop Pascal 3.0 Reference, 1989.
[App92]
Apple Computer, Inc., Cupertino, CA. Dylan. An object-
oriented dynamic language, 1992.
[Arv91]
James Arvo. Graphics Gems II. Academic Press, Boston, MA,
1991.
[AS85]
B. Adelson and E. Soloway. The role of domain experience in
software design. IEEE Transactions on Software Engineering,
11(11):1351-1360, 1985.
[BE93]
Andreas Birrer and Thomas Eggenschwiler. Frameworks in the
financial engineering domain: An experience report. In
European Conference on Object-Oriented Programming, pages
21-35, Kaiserslautern, Germany, July 1993. Springer-Verlag.


## стр. 447

[BJ94]
Kent Beck and Ralph Johnson. Patterns generate architectures.
In European Conference on Object-Oriented Programming,
pages 139-149, Bologna, Italy, July 1994. Springer-Verlag.
[Boo94]
Grady Booch. Object-Oriented Analysis and Design with
Applications. Benjamin/Cummings, Redwood City, CA, 1994.
Second Edition.
[Bor81]
A. Borning. The programming language aspects of ThingLab—
a constraint-oriented simulation laboratory. ACM Transactions
on Programming Languages and Systems, 3(4):343-387,
October 1981.
[Bor94]
Borland International, Inc., Scotts Valley, CA. A Technical
Comparison of Borland ObjectWindows 2.0 and Microsoft
MFC 2.5, 1994.
[BV90]
Grady Booch and Michael Vilot. The design of the C++ Booch
components. In Object-Oriented Programming Systems,
Languages, and Applications Conference Proceedings, pages
1-11, Ottawa, Canada, October 1990. ACM Press.
[Cal93]
Paul R. Calder. Building User Interfaces with Lightweight
Objects. PhD thesis, Stanford University, 1993.
[Car89]
J. Carolan. Constructing bullet-proof classes. In Proceedings
C++ at Work ’89. SIGS Publications, 1989.
[Car92]
Tom Cargill. C++ Programming Style. Addison-Wesley,
Reading, MA, 1992.
[CIRM93]


## стр. 448

Roy H. Campbell, Nayeem Islam, David Raila, and Peter
Madeany. Designing and implementing Choices: An object-
oriented system in C++. Communications of the ACM,
36(9):117-126, September 1993.
[CL90]
Paul R. Calder and Mark A. Linton. Glyphs: Flyweight objects
for user interfaces. In ACM User Interface Software
Technologies Conference, pages 92-101, Snowbird, UT,
October 1990.
[CL92]
Paul R. Calder and Mark A. Linton. The object-oriented
implementation of a document editor. In Object-Oriented
Programming Systems, Languages, and Applications
Conference Proceedings, pages 154-165, Vancouver, British
Columbia, Canada, October 1992. ACM Press.
[Coa92]
Peter Coad. Object-oriented patterns. Communications of the
ACM, 35(9):152-159, September 1992.
[Coo92]
William R. Cook. Interfaces and specifications for the
Smalltalk-80 collection classes. In Object-Oriented
Programming Systems, Languages, and Applications
Conference Proceedings, pages 1-15, Vancouver, British
Columbia, Canada, October 1992. ACM Press.
[Cop92]
James O. Coplien. Advanced C++ Programming Styles and
Idioms. Addison-Wesley, Reading, MA, 1992.
[Cur89]
Bill Curtis. Cognitive issues in reusing software artifacts. In
Ted J. Bigger-staff and Alan J. Perlis, editors, Software
Reusability, Volume II: Applications and Experience, pages
269-287. Addison-Wesley, Reading, MA, 1989.
[dCLF93]


## стр. 449

Dennis de Champeaux, Doug Lea, and Penelope Faure. Object-
Oriented System Development. Addison-Wesley, Reading, MA,
1993.
[Deu89]
L. Peter Deutsch. Design reuse and frameworks in the
Smalltalk-80 system. In Ted J. Biggerstaff and Alan J. Perlis,
editors, Software Reusability, Volume II: Applications and
Experience, pages 57-71. Addison-Wesley, Reading, MA,
1989.
[Ede92]
D. R. Edelson. Smart pointers: They’re smart, but they’re not
pointers. In Proceedings of the 1992 USENIX C++ Conference,
pages 1-19, Portland, OR, August 1992. USENIX Association.
[EG92]
Thomas Eggenschwiler and Erich Gamma. The
ET++SwapsManager: Using object technology in the financial
engineering domain. In Object-Oriented Programming
Systems, Languages, and Applications Conference
Proceedings, pages 166-178, Vancouver, British Columbia,
Canada, October 1992. ACM Press.
[ES90]
Margaret A. Ellis and Bjarne Stroustrup. The Annotated C++
Reference Manual. Addison-Wesley, Reading, MA, 1990.
[Foo92]
Brian Foote. A fractal model of the lifecycles of reusable
objects. OOPSLA ’92 Workshop on Reuse, October 1992.
Vancouver, British Columbia, Canada.
[GA89]
S. Gossain and D.B. Anderson. Designing a class hierarchy for
domain representation and reusability. In TOOLS ’89
Conference Proceedings, pages 201-210, CNIT Paris—La
Defense, France, November 1989. Prentice Hall.
[Gam91]


## стр. 450

Erich Gamma. Object-Oriented Software Development based
on ET++: Design Patterns, Class Library, Tools (in German).
PhD thesis, University of Zurich Institut für Informatik, 1991.
[Gam92]
Erich Gamma. Object-Oriented Software Development based
on ET++: Design Patterns, Class Library, Tools (in German).
Springer-Verlag, Berlin, 1992.
[Gla90]
Andrew Glassner. Graphics Gems. Academic Press, Boston,
MA, 1990.
[GM92]
M. Graham and E. Mettala. The Domain-Specific Software
Architecture Program. In Proceedings of DARPA Software
Technology Conference, 1992, pages 204-210, April 1992. Also
published in CrossTalk, The Journal of Defense Software
Engineering, pages 19-21,32, October 1992.
[GR83]
Adele J. Goldberg and David Robson. Smalltalk-80: The
Language and Its Implementation. Addison-Wesley, Reading,
MA, 1983.
[HHMV92]
Richard Helm, Tien Huynh, Kim Marriott, and John Vlissides.
An object-oriented architecture for constraint-based graphical
editing. In Proceedings of the Third Eurographics Workshop on
Object-Oriented Graphics, pages 1-22, Champéry, Switzerland,
October 1992. Also available as IBM Research Division
Technical Report RC 18524 (79392).
[HO87]
Daniel C. Halbert and Patrick D. O’Brien. Object-oriented
development. IEEE Software, 4(5):71-79, September 1987.
[ION94]
IONA Technologies, Ltd., Dublin, Ireland. Programmer’s
Guide for Orbix, Version 1.2, 1994.
[JCJO92]


## стр. 451

Ivar Jacobson, Magnus Christerson, Patrik Jonsson, and
Gunnar Over-gaard. Object-Oriented Software Engineering—A
Use Case Driven Approach. Addison-Wesley, Wokingham,
England, 1992.
[JF88]
Ralph E. Johnson and Brian Foote. Designing reusable classes.
Journal of Object-Oriented Programming, 1(2):22-35,
June/July 1988.
[JML92]
Ralph E. Johnson, Carl McConnell, and J. Michael Lake. The
RTL system: A framework for code optimization. In Robert
Giegerich and Susan L. Graham, editors, Code Generation—
Concepts, Tools, Techniques. Proceedings of the International
Workshop on Code Generation, pages 255-274, Dagstuhl,
Germany, 1992. Springer-Verlag.
[Joh92]
Ralph Johnson. Documenting frameworks using patterns. In
Object-Oriented Programming Systems, Languages, and
Applications Conference Proceedings, pages 63-76, Vancouver,
British Columbia, Canada, October 1992. ACM Press.
[JZ91]
Ralph E. Johnson and Jonathan Zweig. Delegation in C++.
Journal of Object-Oriented Programming, 4(11):22-35,
November 1991.
[Kir92]
David Kirk. Graphics Gems III. Harcourt, Brace, Jovanovich,
Boston, MA, 1992.
[Knu73]
Donald E. Knuth. The Art of Computer Programming, Volumes
1, 2, and 3. Addison-Wesley, Reading, MA, 1973.
[Knu84]
Donald E. Knuth. The TEXbook. Addison-Wesley, Reading,
MA, 1984.
[Kof93]


## стр. 452

Thomas Kofler. Robust iterators in ET++. Structured
Programming, 14:62-85, March 1993.
[KP88]
Glenn E. Krasner and Stephen T. Pope. A cookbook for using
the model-view controller user interface paradigm in Smalltalk-
80. Journal of Object-Oriented Programming, 1(3):26–49,
August/September 1988.
[LaL94]
Wilf LaLonde. Discovering Smalltalk. Benjamin/Cummings,
Redwood City, CA, 1994.
[LCI+92]
Mark Linton, Paul Calder, John Interrante, Steven Tang, and
John Vlissides. Interviews Reference Manual. CSL, Stanford
University, 3.1 edition, 1992.
[Lea88]
Doug Lea. libg++, the GNU C++ library. In Proceedings of the
1988 USENIX C++ Conference, pages 243-256, Denver, CO,
October 1988. USENIX Association.
[LG86]
Barbara Liskov and John Guttag. Abstraction and Specification
in Program Development. McGraw-Hill, New York, 1986.
[Lie85]
Henry Lieberman. There’s more to menu systems than meets
the screen. In SIGGRAPH Computer Graphics, pages 181-189,
San Francisco, CA, July 1985.
[Lie86]
Henry Lieberman. Using prototypical objects to implement
shared behavior in object-oriented systems. In Object-Oriented
Programming Systems, Languages, and Applications
Conference Proceedings, pages 214-223, Portland, OR,
November 1986.
[Lin92]
Mark A. Linton. Encapsulating a C++ library. In Proceedings
of the 1992 USENIX C++ Conference, pages 57-66, Portland,


## стр. 453

OR, August 1992. ACM Press.
[LP93]
Mark Linton and Chuck Price. Building distributed user
interfaces with Fresco. In Proceedings of the 7th X Technical
Conference, pages 77-87, Boston, MA, January 1993.
[LR93]
Daniel C. Lynch and Marshall T. Rose. Internet System
Handbook. Addison-Wesley, Reading, MA, 1993.
[LVC89]
Mark A. Linton, John M. Vlissides, and Paul R. Calder.
Composing user interfaces with Interviews. Computer, 22(2):8-
22, February 1989.
[Mar91]
Bruce Martin. The separation of interface and implementation
in C++. In Proceedings of the 1991 USENIX C++ Conference,
pages 51-63, Washington, D.C., April 1991. USENIX
Association.
[McC87]
Paul McCullough. Transparent forwarding: First steps. In
Object-Oriented Programming Systems, Languages, and
Applications Conference Proceedings, pages 331-341, Orlando,
FL, October 1987. ACM Press.
[Mey88]
Bertrand Meyer. Object-Oriented Software Construction. Series
in Computer Science. Prentice Hall, Englewood Cliffs, NJ,
1988.
[Mur93]
Robert B. Murray. C++ Strategies and Tactics. Addison-
Wesley, Reading, MA, 1993.
[OJ90]
William F. Opdyke and Ralph E. Johnson. Refactoring: An aid
in designing application frameworks and evolving object-
oriented systems. In SOOPPA Conference Proceedings, pages


## стр. 454

145-161, Marist College, Pough-keepsie, NY, September 1990.
ACM Press.
[OJ93]
William F. Opdyke and Ralph E. Johnson. Creating abstract
superclasses by refactoring. In Proceedings of the 21st Annual
Computer Science Conference (ACM CSC ’93), pages 66-73,
Indianapolis, IN, February 1993.
[P+88]
Andrew J. Palay et al. The Andrew Toolkit: An overview. In
Proceedings of the 1988 Winter USENIX Technical Conference,
pages 9-21, Dallas, TX, February 1988. USENIX Association.
[Par90]
ParcPlace Systems, Mountain View, CA.
ObjectWorks\Smalltalk Release 4 Users Guide, 1990.
[Pas86]
Geoffrey A. Pascoe. Encapsulators: A new software paradigm
in Smalltalk-80. In Object-Oriented Programming Systems,
Languages, and Applications Conference Proceedings, pages
341-346, Portland, OR, October 1986. ACM Press.
[Pug90]
William Pugh. Skiplists: A probabilistic alternative to balanced
trees. Communications of the ACM, 33(6):668-676, June 1990.
[RBP+91]
James Rumbaugh, Michael Blaha, William Premerlani,
Frederick Eddy, and William Lorenson. Object-Oriented
Modeling and Design. Prentice Hall, Englewood Cliffs, NJ,
1991.
[Rum94]
James Rumbaugh. The life of an object model: How the object
model changes during development. Journal of Object-
Oriented Programming, 7(1):24-32, March/April 1994.
[SE84]
Elliot Soloway and Kate Ehrlich. Empirical studies of
programming knowledge. IEEE Transactions on Software


## стр. 455

Engineering, 10(5):595-609, September 1984.
[Sha90]
Yen-Ping Shan. MoDE: A UIMS for Smalltalk. In ACM
OOPSLA/ECOOP ’90 Conference Proceedings, pages 258-268,
Ottawa, Ontario, Canada, October 1990. ACM Press.
[Sny86]
Alan Snyder. Encapsulation and inheritance in object-oriented
languages. In Object-Oriented Programming Systems,
Languages, and Applications Conference Proceedings, pages
38-45, Portland, OR, November 1986. ACM Press.
[SS86]
James C. Spohrer and Elliot Soloway. Novice mistakes: Are the
folk wisdoms correct? Communications of the ACM, 29(7):624-
632, July 1986.
[SS94]
Douglas C. Schmidt and Tatsuya Suda. The Service
Configurator Framework: An extensible architecture for
dynamically configuring concurrent, multi-service network
daemons. In Proceeding of the Second International Workshop
on Configurable Distributed Systems, pages 190-201,
Pittsburgh, PA, March 1994. IEEE Computer Society.
[Str91]
Bjarne Stroustrup. The C++ Programming Language.
Addison-Wesley, Reading, MA, 1991. Second Edition.
[Str93]
Paul S. Strauss. IRIS Inventor, a 3D graphics toolkit. In Object-
Oriented Programming Systems, Languages, and Applications
Conference Proceedings, pages 192-200, Washington, D.C.,
September 1993. ACM Press.
[Str94]
Bjarne Stroustrup. The Design and Evolution of C++. Addison-
Wesley, Reading, MA, 1994.
[Sut63]


## стр. 456

I.E. Sutherland. Sketchpad: A Man-Machine Graphical
Communication System. PhD thesis, MIT, 1963.
[Swe85]
Richard E. Sweet. The Mesa programming environment.
SIGPLAN Notices, 20(7):216-229, July 1985.
[Sym93a]
Symantec Corporation, Cupertino, CA. Bedrock Developer’s
Architecture Kit, 1993.
[Sym93b]
Symantec Corporation, Cupertino, CA. THINK Class Library
Guide, 1993.
[Sza92]
Duane Szafron. SPECTalk: An object-oriented data
specification language. In Technology of Object-Oriented
Languages and Systems (TOOLS 8), pages 123-138, Santa
Barbara, CA, August 1992. Prentice Hall.
[US87]
David Ungar and Randall B. Smith. Self: The power of
simplicity. In Object-Oriented Programming Systems,
Languages, and Applications Conference Proceedings, pages
227-242, Orlando, FL, October 1987. ACM Press.
[VL88]
John M. Vlissides and Mark A. Linton. Applying object-
oriented design to structured graphics. In Proceedings of the
1988 USENIX C++ Conference, pages 81-94, Denver, CO,
October 1988. USENIX Association.
[VL90]
John M. Vlissides and Mark A. Linton. Unidraw: A framework
for building domain-specific graphical editors. ACM
Transactions on Information Systems, 8(3):237-268, July 1990.
[WBJ90]
Rebecca Wirfs-Brock and Ralph E. Johnson. A survey of
current research in object-oriented design. Communications of
the ACM, 33(9):104-124, 1990.


## стр. 457

[WBWW90]
Rebecca Wirfs-Brock, Brian Wilkerson, and Lauren Wiener.
Designing Object-Oriented Software. Prentice Hall, Englewood
Cliffs, NJ, 1990.
[WGM88]
André Weinand, Erich Gamma, and Rudolf Marty. ET++—An
object-oriented application framework in C++. In Object-
Oriented Programming Systems, Languages, and Applications
Conference Proceedings, pages 46-57, San Diego, CA,
September 1988. ACM Press.


## стр. 458




## стр. 459

Index
Names of design patterns appear in small capitals: e.g., ADAPTER. Page
numbers in bold indicate the definition of a term. Numbers in italics
indicate a diagram for the term. Letters after a diagram’s page number
indicate the kind of diagram: a “c” denotes a class diagram, an “i”
denotes an interaction diagram, and an “o” denotes an object diagram.
For example, 88co means that a class and object diagram appears on
page 88.
A
abstract class 15, 16c, 359, 364, 365c
abstract coupling, see coupling, abstract
in OBSERVER 296
ABSTRACT FACTORY 87
extensibility of 91
in catalog summary 8
Lexi’s use of 51
used to configure a subsystem 193
Abstract Factory
participant of ABSTRACT FACTORY 88c, 89
abstract operation, see operation, abstract
use to implement ADAPTER 144
abstract syntax tree 244, 251, 331
class structure for 244c, 331c
constructing in Smalltalk 250
object structure for 244o
AbstractExpression
participant of INTERPRETER 245c, 245
Abstraction


## стр. 460

participant of BRIDGE 153c, 154
AbstractProduct
participant of ABSTRACT FACTORY 88c, 89
accumulating state 336
acquaintance 22, 359
C++, defined in 23
compared with aggregation 23
Smalltalk, defined in 23
Action, see COMMAND
active iterator, see iterator, active
Ada 4, 21
Adaptee
participant of ADAPTER 141, 141c
ADAPTER 139
compared with BRIDGE 161, 219
compared with DECORATOR 184
compared with PROXY 216
in catalog summary 8
Adapter
participant of ADAPTER 141, 141c
adapter 140
class adapter 141, 141c
object adapter 141, 141c
parameterized 145
pluggable, see pluggable adapter
two-way 143, 143c
adorner 179
Aggregate
participant of ITERATOR 259, 259c
aggregate object 257


## стр. 461

aggregation 22, 359
C++, defined in 23
compared with acquaintance 23
notation for 23
Smalltalk, defined in 23
Alexander, Christopher xiii, 2, 356, 358
algorithm
avoiding dependence on 24
defining steps of 326
family of 317
skeleton 327
AlternationExpression 244co, 343
implemented in Smalltalk 249
aluminum alloy 76
Ambassador, see also PROXY
C++idiom 208
AnalogClock 303
analysis object model
transforming to design object model 353
ancestor class 361, see also class, parent
Anderson, Bruce xi, 357
AndExp 253
Andrew Toolkit
use of OBSERVER 303
Application 107, 107c, 223o, 224ci, 231, 325, 325c
application programs 25
ApplicationWindow 53, 54c, 55c, 157, 233c, 234c
ArrayCompositor 42c, 315, 315c, 322
ASCII7Stream 183, 183c
aspect of an object 298


## стр. 462

AssignmentNode 333c
associations, see also acquaintance, aggregation
in OMT 364
B
BTree 202
base class, see class, parent
Beck, Kent xi, 357
Bedrock
use of DECORATOR 179, 180
behavioral pattern 10, 221
comparison between class and object scope 221
discussion 345
black-box reuse, see reuse, black-box
block, Smalltalk 270
BNF form 247
examples of 243, 248, 251
BombedMazeFactory 93
BombedMazeGame 115
BombedWall 93, 94, 124
Booch Components
use of ITERATOR 270
use of STRATEGY 323
Booch, Grady xiii, 260
Booch method 363
Boolean
expression 251
variable 254
BooleanExp 252
Border 44, 45c, 46o


## стр. 463

BorderDecorator 176o, 176c, 180
BRIDGE 151
compared with ADAPTER 219
configured by ABSTRACT FACTORY 155
in catalog summary 8
Lexi’s use of 58
use of delegation in 21
bridge 152
broadcast communication 296
BUILDER 97
compared with ABSTRACT FACTORY 105, 135
compared with PROTOTYPE 135
in catalog summary 8
use in compiler example 189
Builder
participant of BUILDER 98, 98c
Bureaucrat 232, see also CHAIN OF RESPONSIBILITY
Button 50c, 223o, 224ci, 229, 279
C
C 4
Calder, Paul 33, 38
callback function 235
Caretaker
participant of MEMENTO 285, 285c, 286i
Cargill, Tom 308
CHAIN OF RESPONSIBILITY 223
combined with COMPOSITE 166, 232
compared with MEDIATOR 348
compared with OBSERVER 348


## стр. 464

defined by parent references 166, 232
in catalog summary 8
use of delegation in 21
ChangeManager 282, 299, 300c
Character 38, 38c
character
represented as object 38, 195–196
Cheshire Cat 155
Choices operating system
use of FACADE 192
use of PROXY 209
class 14, 359
abstract, see abstract class
adapter, see adapter, class
compared with type 16
concrete, see concrete class
derived 360
friend, see friend class
inability to alter 24
inheritance, see inheritance
instance 15
library, see toolkit
mixin, see mixin class
notation for 15, 363
parent 15, 361
subclass 15
template, see template
class diagram 363, 365c, 359
class hierarchy
adding operations to 356


## стр. 465

connecting parallel 109, 258
explosion 25, 43, 151, 177
minimizing size of 113, 120, 177, 277, 317, 348
visiting multiple 336
class operation 359
alternatives provided by SINGLETON 128
Client
participant of ABSTRACT FACTORY 88c, 89
participant of ADAPTER 141, 141c
participant of BUILDER 98, 98c, 99i
participant of CHAIN OF RESPONSIBILITY 225ci, 226, 348i
participant of COMMAND 236, 236c, 237i
participant of COMPOSITE 164c, 165
participant of FLYWEIGHT 198c, 199
participant of INTERPRETER 245c, 246
participant of PROTOTYPE 119, 119c
client 11
isolating concrete classes from 89
ClockTimer 302
clone operation 117
used in PROTOTYPE 117
implementing 121
cloned object 117
initializing 121
CLOS 4, 260, 338
closure 260, 267
Coad, Peter 357
code structure
run-time versus compile-time 23
CodeGenerationVisitor 332c


## стр. 466

Colleague
communicating with Mediator 278, 282
participant of MEDIATOR 276co, 277, 348i
COMMAND 233
combined with MEMENTO 239, 287
combined with PROTOTYPE 238
in catalog summary 8
use in Lexi 64
Command 60, 61c, 233, 233c, 239
configured in MenuItem 61
history of 62
participant of COMMAND 236, 236c, 237i, 347i
command
C++ idiom, see functor
copying before execution 238
history, see history list
implemented through C++ templates 239, 240
intelligence of 238
common vocabulary 352
communication
encapsulated or distributed 346
between Strategy and Context 318
between Visitor and Element 337
compilation dependencies
reducing using FACADE 188
Compiler 185, 186c, 191
compiler
example in FACADE 185, 186c, 188
implemented using VISITOR 331
Smalltalk, see RTL Smalltalk compiler


## стр. 467

Component
participant of COMPOSITE 164c, 165, 168
participant of DECORATOR 177, 177c
COMPOSITE 163
caching children of 169
child management 167
combined with INTERPRETER 255
combined with ITERATOR 262
combined with VISITOR 339
compared with DECORATOR 219–220
compared with INTERPRETER 247
data structure for 169, 170
in catalog summary 8
interface of 167
Lexi’s use of 40
parent references 166
sharing components 166
use in Model/View/Controller 5
Composite
participant of COMPOSITE 164c, 165, 165o, 168
CompositeEquipment 171
Composition 41, 42c, 315, 315c, 320
composition, see object composition
Compositor 41, 42, 315, 315c, 321
interface 41
CompressingStream 183c, 184
concrete class, 15, 359
avoiding specification of 24
isolating clients from 89
ConcreteAggregate


## стр. 468

participant of ITERATOR 259, 259c
ConcreteBuilder
participant of BUILDER 98c, 99, 99i
ConcreteCommand
participant of COMMAND 236, 236c, 238
ConcreteComponent
participant of DECORATOR 177, 177c
ConcreteDecorator
participant of DECORATOR 177c, 178
ConcreteElement
participant of VISITOR 334, 334c, 335i
ConcreteFactory
participant of ABSTRACT FACTORY 89
ConcreteFlyweight
participant of FLYWEIGHT 198co, 199
ConcreteHandler
participant of CHAIN OF RESPONSIBILITY 225c, 226
ConcreteImplementor
participant of BRIDGE 153c, 154
ConcreteIterator
participant of ITERATOR 259, 259c
ConcreteObserver
participant of OBSERVER 294c, 295, 295i
ConcreteProduct
participant of ABSTRACT FACTORY 88, 89
participant of FACTORY METHOD 108, 108c
ConcretePrototype
participant of PROTOTYPE 119, 119c
ConcreteState
participant of STATE 307, 307c


## стр. 469

ConcreteStrategy
participant of STRATEGY 316c, 316
ConcreteSubject
participant of OBSERVER 294c, 295, 295i
Concrete Visitor
participant 334, 334c, 335i
conditional statements
avoiding using STATE 307
avoiding using STRATEGY 317
consolidation phase of lifecycle 353
constraint solving 282, 283 see also ThingLab, QOCA
ConstraintSolver 283–284, 288
constructor 360
Context 252
participant of INTERPRETER 245c, 246
participant of STATE 306, 306c
participant of STRATEGY 316c, 316
control flow
encapsulating, see MEDIATOR
inversion of 27
Coplien, James 125, 153, 160, 242, 313, 357
copy
deep 121
on write 210
shallow 121
CountingMazeBuilder 104
coupling 360
abstract 188, 278, 296, 359
loose 24, 26, 277, 347, see also decoupling
reducing 24, 187, 188, 223, 226


## стр. 470

tight 24
CreateMaze operation 84
ABSTRACT FACTORY variant (C++) 92
ABSTRACT FACTORY variant (Smalltalk) 94
BUILDER variant 102
FACTORY METHOD variant 114
PROTOTYPE variant (Smalltalk) 123, 125
creational pattern 10, 81
discussion of 135
Creator
participant of FACTORY METHOD 108, 108c
implementation of 111, 113
Cursor, see ITERATOR
cursor, see iterator, cursor
D
data member 360
DebuggingGlyph 182
DECORATOR 175
compared with ADAPTER 175, 184
compared with COMPOSITE 44, 173, 219–220
compared with PROXY 216, 219–220
compared with STRATEGY 179
in catalog summary 8
Lexi’s use of 45c, 46o, 47
lightweight versus heavyweight 179
Decorator 176, 180
participant of DECORATOR 177, 177c, 180o
decorator 175
decoupling, see also coupling, loose


## стр. 471

interface and implementation 154
senders and receivers 346
deep copy, see copy, deep
delegate 20, 144
delegation 20, 278, 360
compared with inheritance 20–21
implementing pluggable adapters with 144
patterns that rely on 21
dependency 293
managing complex 299
Dependents, see OBSERVER
derived class, see class, derived
design
déjà-vu 2
density 358
documenting with patterns 27, 352
for change 23
poetry of 356
for reuse 23
design object model 353
design pattern 360
adjunct to design methodology 353
aspects of design varied by 30
benefits 351
catalog summary 8
catalog template 6
classification 10
compared with frameworks 28
diagram of relationships 12
documenting designs with 27, 352


## стр. 472

essential elements 3
finding 355
history of 355
how to use 29
purpose 10
refactoring with 353
scope 10
selection of 28
table of 10
destructor 360
ensuring iterator’s is called 266
Dialog 223, 231
DialogDirector 274o, 275ci, 278
DialogWindow 53, 54c, 55c
DigitalClock 302
Director
participant of BUILDER 98c, 99, 99i
DirectoryBrowser 144, 144c, 145c
discretionary glyph 75
dispatch
double 338
multiple 339
single 338
Doc 205, see also Lexi
Document 107, 107c, 233c, 234, 234c, 325, 325c
document
color 42, 322
formatting 40
logical structure 40
physical structure 35


## стр. 473

documenting design with patterns 27, 352
doesNotUnderstand message
used to implement CHAIN OF RESPONSIBILITY 229
used to implement PROXY 212, 215
Domain 192, 192c
Door 82c, 83
extensions for PROTOTYPE 123
double-dispatch, see dispatch, double
downcast 91
Dylan 4
use of MEMENTO 289
dynamic binding 14, 360
dynamic inheritance 309
dynamic_cast in C++ 91, 168
E
e-mail address
reaching the authors xii
Eiffel 17, 21
Element
participant of VISITOR 334, 334c
encapsulation 11, 360
breaking with inheritance 19
breaking with VISITOR 337
preserving boundaries of 286
of algorithms, see STRATEGY
of complex update semantics, 299, see also ChangeManager
of concept that varies 29, 54
of document analysis and traversal 71
of protocol between objects, see MEDIATOR


## стр. 474

of how objects are created, see ABSTRACT FACTORY, BUILDER,
PROTOTYPE
of traversal, see ITERATOR
of requests 59, see also COMMAND
of state-specific behavior, see STATE
EnchantedMazeFactory 93
envelope-letter idiom 313
Equipment 170, 340
EquipmentVisitor 341
error accumulation
avoiding during undo/redo 239
ET++
use of ABSTRACT FACTORY 95
use of ADAPTER 126, 148
use of BRIDGE 160
use of BUILDER 105
use of CHAIN OF RESPONSIBILITY 232
use of COMPOSITE 172
use of COMMAND 242
use of DECORATOR 182, 183
use of FACADE 192
use of FACTORY METHOD 115
use of FLYWEIGHT 206
use of ITERATOR 261
use of MEDIATOR 281
use of OBSERVER 303
use of PROTOTYPE 120, 125
use of PROXY 216
use of STRATEGY 322–323
ET++SwapsManager


## стр. 475

use of STRATEGY 323
ETgdb 125
expansion phase of lifecycle 353, 354
explosion, see class hierarchy, explosion
ExtendedHandler 228
external iterator, see iterator, external
extrinsic state, see state, extrinsic
F
FACADE 185
compared with MEDIATOR 193, 282
in catalog summary 8
use in Choices 192
Facade
participant of FACADE 185c, 187, 187c
facade 185
FACTORY METHOD 107
in catalog summary 8
language-specific variants 112
parameterized with product identifier 110
used to implement ABSTRACT FACTORY 90, 91, 110
used to create an iterator 258
FileStream 183, 183c
FLYWEIGHT 195
combined with COMPOSITE 167, 200
combined with INTERPRETER 247
combined with STATE 308
in catalog summary 9
Lexi’s use of 39
participant of FLYWEIGHT 198, 198co


## стр. 476

flyweight 196, 196o
managing shared 200
FlyweightFactory 204
participant of FLYWEIGHT 198co, 199
FontDialogDirector 274, 274o, 275ci
Foote, Brian 353
forwarding requests 229
framework 26, 360
compared with design patterns 28
documenting with patterns 27
graphical editor 117
see Bedrock
see Choices
see ET++
see HotDraw
see MacApp
see NEXTSTEP
see NeXT AppKit
see RApp
see RTL Smalltalk compiler
see Unidraw
trade-offs associated with 27
Fresco 344
friend class 360
used to grant Iterator privileged access to collection 262
used to support Memento 287
functor 242
future cash flow 323
G


## стр. 477

gdb 126
generics 21
Glyph 38, 38c, 42c, 43o, 45c, 46o, 50c, 54c, 67c
implemented as a flyweight 201–204
interface 39
interface for traversal 66
Glue, see FACADE
GlyphArrayIterator 67, 67c
GNU gdb 126
grammar 243
maintaining complex 247
Graphic 163c, 208c, 213
GraphicTool 117, 118c
guaranteed receipt of request 226
GUIFactory 49, 50c, 51
H
Hamlet 1
Handle/Body, see also BRIDGE
C++idiom 155, 160
Handler
participant of CHAIN OF RESPONSIBILITY 225, 225ci, 348i
hardware platform
isolating application from 24
help
context-sensitive 223
on-line 223
HelpHandler 224, 224c, 227, 229
history list 62–64, 238
copying commands onto 238


## стр. 478

Hollywood principle 327
hook operation 326, 328
in ABSTRACT FACTORY 109
in FACTORY METHOD 109
in PROXY 212
in TEMPLATE METHOD 326, 328
HotDraw
use of STATE 313
hub of communication 274
hyphenation 64
I
IconWindow 53, 54c, 151–152, 151c, 157
Image 207o, 208c, 213
ImageProxy 207o, 208c
Implementor
participant of BRIDGE 153c, 154
implicit receiver, see receiver, implicit
incremental changes 287
inheritance 15, 360
C++, defined in 17
class versus interface 16
combined with polymorphism 18
compared with object composition 18, 178
compared with parameterized types 21
dynamic 309
Eiffel, defined in 17
implementation 17, 360
interface 17, 360
mixin, see mixin class


## стр. 479

notation for 15, 364, 365c
proper use of 18
reuse through 18
Smalltalk, defined in 17
inorder traversal, see traversal, inorder
instance, see also class, instance
ensuring uniqueness, see SINGLETON
variable 15, 360
instantiation 15
abstracting process of 48
notation for 15, 364, 365c
integrated circuit 323
interaction diagram 7, 366
in BUILDER 99i
in CHAIN OF RESPONSIBILITY 224i, 348i
in COMMAND 237i, 347i
in MEDIATOR 274i, 348i
in MEMENTO 286i
in OBSERVER 295i, 347i
in VISITOR 335i
Lexi’s Visitor 74i
interface 13
benefits of programming to 18
bloat 257
conversion, see ADAPTER
for iteration 262
inheritance 13, 17
narrow versus wide in MEMENTO 285
specifying in C++ 17
simplifying subsystems, see FACADE


## стр. 480

internal iterator, see iterator, internal
INTERPRETER 243
combined with COMPOSITE 255
combined with VISITOR 247, 255
in catalog summary 9
InterViews
use of ABSTRACT FACTORY 95
use of ADAPTER 148
use of COMMAND 242
use of COMPOSITE 172
use of DECORATOR 182
use of FLYWEIGHT 205
use of OBSERVER 303
use of SINGLETON 133
use of STRATEGY 320, 322–323
intrinsic state, see state, intrinsic
inversion of control flow 27
invitation 358
Invoker
participant of COMMAND 236, 236c, 237i, 347i
IRIS Inventor
use of VISITOR 344
ITERATOR 257
combined with COMPOSITE 362
combined with VISITOR 339
compared with VISITOR 336
in catalog summary 9
use in Lexi 69
Iterator 67, 67c, 258c, 263, 372
participant of ITERATOR 259, 259c


## стр. 481

iterator 66, 257, 339
access to aggregate 262
active 260
alternative to in Smalltalk 270
controlling 260
cursor 261
ensuring deletion of 266
external 260, 339, 269
interface to 261, 263
internal 260, 267, 339, see also ListTraverser
null 262, see also NullIterator
over recursive structures 262
parameterized with an operation 267
passive 260
polymorphic 258, 261, 265
privileged access to Aggregate 262
robust 261
K
Kit, see also ABSTRACT FACTORY
in InterViews 95
Knuth, Donald 357
L
lazy initialization 112
Leaf
participant of COMPOSITE 164c, 165, 165o, 168
Lempel-Ziv compression 183
Lexi 33
document structure 35


## стр. 482

document traversal and analysis 64
look-and-feel standards 47
multiple window systems 51
user interface 33, 34
user operations 58
libg++
use of BRIDGE 160
lifecycle of software 353, 354
Linton, Mark 344
List 257, 257c, 258c, 263, 369
list box 274
list traversal 257
ListBox 274o, 275ci, 279
ListIterator 67, 257, 257c, 258c, 264, 372
ListTraverser 267
LiteralExpression 244co, 344
implemented in Smalltalk 250
look-and-feel standards 87
support in Lexi 35, 47
M
MacApp
use of CHAIN OF RESPONSIBILITY 232
use of COMMAND 242
use of DECORATOR 179, 180
use of FACTORY METHOD 113, 115
Macbeth 1
MacFactory 50c
Macintosh 48, 52
MacroCommand 235, 235c, 241


## стр. 483

magic token 346
Manipulator 109, 110c
MapSite 82, 82c
Marriage of Convenience 149
Maze 82c, 84
MazeBuider 101
MazeFactory 92
as singleton 133
MazeGame 84, 114
MazePrototypeFactory 122
MEDIATOR 273
combined with OBSERVER 299
compared with CHAIN OF RESPONSIBILITY 348
compared with FACADE 282
compared with OBSERVER 346, 348
in catalog summary 9
use of delegation in 21
Mediator
communicating with Colleague 278, 282
participant of MEDIATOR 276co, 277, 348i
omitting abstract class of 278
mediator 274
member function 361, see also operation
MEMENTO 283
in catalog summary 9
Memento
combined with COMMAND 239, 287
participant of MEMENTO 285, 285c, 286i
memento 284
costs associated with 286


## стр. 484

language support for 287
MemoryStream 183
Menu 50c, 233c
menu 233
configuring 60, 234
pull-down 58
MenuItem 59, 61c, 233, 233c
metaclass 133, 361
method 361, see also operation
Microsoft Windows 52
mixin class 16, 16c, 361
Model/View/Controller 4, 5
use of COMPOSITE 5, 172
use of FACTORY METHOD 115
use of OBSERVER 5, 303
use of STRATEGY 6
MonoGlyph 44, 45c
Motif 35, 47, 48, 49, 51, 87
MotifFactory 49, 50c
multiple dispatch, see dispatch, multiple
multiple inheritance, see also mixin class
used to implement class adapter 141
used to implement BRIDGE 156
MVC, see Model/View/Controller
Meyer, Bertrand 149
N
naming conventions 29, 31
FACTORY METHOD 31, 113
TEMPLATE METHOD 329


## стр. 485

VISITOR 337
NeXT AppKit
use of ADAPTER 149
use of BRIDGE 160
use of CHAIN OF RESPONSIBILITY 232
use of TEMPLATE METHOD 329
NEXTSTEP
use of ADAPTER 145
use of PROXY 208, 212, 216
Node 333c
NodeVisitor 332c
nonterminal symbol 246
NonTerminalExpression
participant of INTERPRETER 245c, 246
notification 294
null iterator, see iterator, null
NullIterator 67c, 67–68, 262
NXProxy 208, 212
O
object 11, 361
adapter, see adapter, object
acquaintance 22
aggregation 22
as argument to request 345
aspect of 298
avoiding dependence on implementation of 24
composition, see object composition
finding 11
granularity of 13, see also FLYWEIGHT


## стр. 486

guts 179
reference 361
shared, see FLYWEIGHT
skin 179
specifying implementation of 14
specifying interface to 13
object composition 18, 361
compared with inheritance 18–20
compared with parameterized types 22
reuse through 19
object diagram 364, 361
Objects for States, see STATE
Object Modeling Technique 7, 14, 363, 364
Objective C 90, 120, 121, 135, 144
Objectory 363
ObjectWindows
use of ITERATOR 270
use of STRATEGY 323
ObjectWorks\Smalltalk, see also Smalltalk
use of ADAPTER 148–149
use of DECORATOR 182
use of FACADE 191
OBSERVER 293
combined with MEDIATOR 278, 282
compared with CHAIN OF RESPONSIBILITY 346, 348
compared with MEDIATOR 346, 348
in Model/View/Controller 5
in catalog summary 8
limiting unexpected updates in 296
Observer 300


## стр. 487

combining with Subject 300
participant of OBSERVER 294c, 295, 295i, 300c, 347i
OMT, see Object Modeling Technique
operation 11, 361
abstract 15, 359
adding to classes 335
avoiding dependence on specific 24
class, see class operation
concrete 327
dispatch, see dispatch
hook, see hook operation
overriding 16
primitive 327, 329
Orbix
use of FACTORY METHOD 116
Originator
participant of MEMENTO 285, 285c, 286i
originator 284
overloading
used to implement PROXY 211
used to implement VISITOR 72, 337
P
parameterized types 21, 361, see also template
compared with inheritance 22
compared with composition 22
parent class, see class, parent
parent references
defined in COMPOSITE 166
parser 247


## стр. 488

part-whole, see recursive composition see also aggregation
Pascal 4
passive iterator, see iterator, passive
PassivityWrapper 182
path
specifying multi-segment shapes 57
pattern language 356
Pattern Languages of Programs 357
pattern matching 243
persistence 209
Picture 163c, 164o
PLoP, see Pattern Languages of Programs
pluggable adapter 142
implementation of 144–145, 144c, 145c, 148, 149c
PMFactory 50c
PMIconWindow 151, 151c
PMWindow 151, 151c
PMWindowImp 152, 152c, 158–159
Point 373
Policy, see STRATEGY
polymorphic iteration 258
implementing in C++ 261
polymorphism 14, 361
used with inheritance 18
postorder traversal, see traversal, postorder
preorder traversal, see traversal, preorder
PreorderIterator 67
member functions 68–69
Presentation Manager 35, 48, 52, 56, 57, 87, 151, 158
PricingVisitor 341


## стр. 489

PrintDialog 223o, 224i
private inheritance 361, see also inheritance, implementation
Product
participant of BUILDER 98c, 99
participant of FACTORY METHOD 108, 108c
product objects 49
changing at run-time 119
creating in ABSTRACT FACTORY 90
exchanging 89
family of 87
varying representation of 100
protection proxy, see proxy, protection
protocol 361
PROTOTYPE 117
compared with ABSTRACT FACTORY 126, 135
combined with COMMAND 238
compared with FACTORY METHOD 116, 120
in catalog summary 9
participant of PROTOTYPE 119, 119c
used to implement ABSTRACT FACTORY 90
prototype 117
prototype manager 121
prototyping phase of lifecycle 353
PROXY 207
combined with ITERATOR 262
compared with DECORATOR 220
in catalog summary 9
Proxy
participant of PROXY 209co, 209
proxy 207


## стр. 490

protection 208, 210
remote 208, 210
virtual 208, 210
pseudocode 16, 16c, 365c
Publish-Subscribe, see OBSERVER
pull model 298
pull-down menu, see menu, pull-down
purpose of design pattern, see design pattern, purpose
push model 298
Q
QOCA
use of ADAPTER 143
use of INTERPRETER 255
use of MEMENTO 291
R
RApp
use of STRATEGY 323
RealSubject
participant of PROXY 209co, 210
Receiver
participant of COMMAND 236, 236c, 237i, 238
receiver 361
decoupling from sender 346
implicit 224
Rect 374
Rectangle 20, 20c
recursive composition 36, see also COMPOSITE
iteration over 262


## стр. 491

of document structure 36
of graphic elements 163
of part-whole structures 164
redesign, causes of 24
redo, see undo/redo
refactoring 326, 353
reference counting 210
RefinedAbstraction
participant of BRIDGE 153c, 154
regular expression 243
representing in Smalltalk 248
RegularExpression 244c
remote proxy, see proxy, remote
RepetitionExpression 244co, 343
implemented in Smalltalk 249
request 11, 361
automatic forwarding of 229
encapsulation of 59, see also COMMAND
guaranteed receipt of 226
representing 227
sequencing 234
Responder 232
reuse
black-box 19, 354, 359
by composition 19
by parameterized types 21
by subclassing 19
code 26
designing for 24–25
frameworks 26


## стр. 492

internal 25
maximizing 23
of implementation 18
toolkits 26
white-box 19, 354, 362
Rich Text Format 97
robust iterator, see iterator, robust
Room 82c, 83
RTF, see Rich Text Format
RTFReader 97, 97c
RTL Smalltalk compiler
use of COMPOSITE 172
use of STRATEGY 323
S
scope of design pattern, see design pattern, scope
Scrollbar 50c
ScrollDecorator 176o, 176c
Scroller 45, 46o
Self 4, 121, 309
sender
decoupling from receiver 346
SequenceExpression 244co, 343
implemented in Smalltalk 249
sequencing requests 234
shallow copy, see copy, shallow
Shape 139, 140c, 146
shrinkability 320
signature 13, 361
SimpleCompositor 42, 42c, 315, 315c, 321


## стр. 493

single static assignment form, SSA 172
single-dispatch, see dispatch, single
SINGLETON 127
C++ implementation 129, 131
in catalog summary 9
registry of 130
subclassing 130
used to implement ABSTRACT FACTORY 90
Singleton
participant of SINGLETON 127c, 128
Sketchpad 125
SkipList 258c, 265
skiplist 258
Smalltalk-80, see also ObjectWorks\Smalltalk, Smalltalk/V
use of BUILDER 105
use of COMPOSITE 172
use of FACTORY METHOD 115
use of INTERPRETER 251
use of ITERATOR 270
use of OBSERVER 303
use of SINGLETON 133
use of VISITOR 344
Smalltalk/V
use of INTERPRETER 251
use of MEDIATOR 278, 281
smart pointers 209
smart references 209
software platform
isolating application from 24
Solitaire, see SINGLETON


## стр. 494

SolverState 283–284
SPECTalk
use of INTERPRETER 255
spelling checking 64
SpellingChecker 71–73
SpellingCheckerVisitor 75
StandardMazeBuilder 103
STATE 305
C++ idiom for, see envelope-letter idiom
in catalog summary 9
use of delegation in 21
State
participant of STATE 306, 306c
state
accumulating during traversal 336
avoiding inconsistent 308
extrinsic 196
incremental changes to 287
intrinsic 196
sharing 308, see also FLYWEIGHT
state transitions
atomic 308
defining 308
table-driven 308
STRATEGY 315
compared with DECORATOR 179
in catalog summary 8
Lexi’s use of 42
use in Choices 193
use in Model/View/Controller 6


## стр. 495

use of delegation in 21
Strategy 180o
making optional 320
participant of STRATEGY 316c, 316
strategy 315
Stream 183, 183c
StreamDecorator 183, 183c
stretchability 320
Stroustrup, Bjarne 160
structural pattern 10, 137
comparison between class and object scope 137
discussion of 219
subclass, see class, subclass
subclassing
extending functionality by 24
Subject 301
avoiding dangling references to 297
combining with Observer 300
participant of OBSERVER 294c, 295, 295i, 300c, 347i
participant of PROXY 209co, 210
subject 294
mapping to observers 297
observing more than one 297
subsystem 361
simplifying interface to, see FACADE
subtype, see type, subtype
successor 224
connecting in chain 227
implementing chain of 225
superclass 361, see also class, parent


## стр. 496

supertype, see type, supertype
Surrogate, see PROXY
Sutherland, Ivan 125
swaps 323
T
Target
participant of ADAPTER 141, 141c
TCP protocol 309
TCPConnection 305, 305c, 309
TCPState 305, 305c, 310
template 21, see also parameterized types
used to implement COMMAND 239
used to implement FACTORY METHOD 113
used to implement STRATEGY 319, 323
TEMPLATE METHOD 325
calling Factory Methods 116
in catalog summary 9
naming conventions for 329
used to implement ITERATOR 270
template method 326
terminal symbol 246
shared using FLYWEIGHT 247
TerminalExpression
participant of INTERPRETER 245c, 246
TEX 42, 97, 316
TeXCompositor 42c, 315, 315c, 322
TextShape 139, 140c, 146, 147
TextView
use in ADAPTER 139, 140c, 146


## стр. 497

use in DECORATOR 176c, 176o
ThingLab 125
THINK
use of COMMAND 242
use of OBSERVER 303
Token, see MEMENTO
Tool 117, 118c, 313, 313c
toolkit 26, 233, 362
see Andrew
see Booch Components
see Fresco
see Interviews
see IRIS Inventor
see Object Windows
see QOCA
see THINK
Transaction, see COMMAND
transaction 236
transparent enclosure 43, see also DECORATOR
traversal of aggregate objects, see also ITERATOR
across class hierarchies 336
assigning responsibility for in VISITOR 339
inorder, preorder, postorder 262
TreeAccessorDelegate 145, 145c
TreeDisplay 142, 144, 144c, 145c
two-way adapter, see adapter, two-way
type 13
compared with class 16
C++, definition in 17
Eiffel, definition in 17


## стр. 498

Smalltalk, definition in 17
subtype 13
supertype 13
type-checking 332
to identify requests at run-time 228 see also dynamic_cast
TypeCheckingVisitor 332c
U
undo/redo 59–60, 62–64, 235, 238, 283, 287
avoiding error accumulation during 239
Unidraw
use of ADAPTER 143
use of CHAIN OF RESPONSIBILITY 232
use of COMMAND 232, 242
use of FACTORY METHOD 111
use of ITERATOR 270
use of MEDIATOR 282
use of MEMENTO 289
use of OBSERVER 303
use of PROTOTYPE 126
use of STATE 313
UnsharedConcreteFlyweight
participant of FLYWEIGHT 199
updates
encapsulating complex 299
limiting unexpected 296
protocol for in OBSERVER 296
triggering 297
V


## стр. 499

Validator 323
VariableExp 252
VariableRefNode 333c
ViewManager 281, 281o
Virtual Constructor, see FACTORY METHOD
virtual memory framework 192
virtual proxy, see proxy, virtual
VISITOR 331
combined with INTERPRETER 247, 255
in catalog summary 9
interaction diagram for Lexi 74
use in Lexi 76
use in compiler example 190, 331
use of delegation in 21
Visitor 75, 337
participant of VISITOR 334, 334c
visitor 74, 332
VisualComponent 176, 176c, 180
vocabulary, defining common 352
W
Wall 82c, 83
white-box reuse, see reuse, white-box
Widget 224c, 230, 275c, 278
widget 48, 87
Glyph hierarchy 50
WidgetFactory 87
Window 20c, 39, 54c, 55c, 152, 156
configuring with WindowImp 57–58
interface 53


## стр. 500

window systems 35
support in Lexi 51
WindowImp 55, 55c, 152, 152c, 157
subclasses 55
Windows, see Microsoft Windows
WindowSystemFactory 57
Wrapper, see ADAPTER, DECORATOR
WYSIWYG 33
X
X Window System 52, 56, 57, 151, 158
XIconWindow 151, 151c
XWindow 151, 151c
XWindowImp 152, 152c, 158


## стр. 501

Class Diagram Notation
Object Diagram Notation
Interaction Diagram Notation


## стр. 502

Design Pattern Relationships

