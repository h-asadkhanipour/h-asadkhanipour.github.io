# The language matters less than the feedback loop

*How does software development change when AI writes most of the code? My view, based on my own projects.*

## 1. Why programming languages kept changing

Every new programming language solved the problem that hurt most at the time. C grew out of B, which came from BCPL, and gave programmers speed and control. As programs grew, C++ added classes so that large code could be organized. Java then offered garbage collection and a portable virtual machine: one program for many machines, and no manual memory bugs. Its selling points were safety and portability. Java applets were a bold idea for running code in the browser, but they did not last, because of security problems and because browsers removed plugin support, and JavaScript took over the browser instead.

After that, the biggest problem in programming changed. For most applications the machine was fast enough, but coordinating the people on a team was hard. So the industry produced frameworks (Spring, Django, FastAPI) and working methods (domain-driven design or DDD, test-driven development or TDD, spec-driven development or SDD). Better programming languages kept appearing, but choosing a language alone was no longer the biggest factor in improving the work.

## 2. What AI changes

Typing code became cheap. Checking code became the expensive part. That changes what I expect from a programming language:

- Easy to write matters less, because an AI does not mind verbose syntax.
- Easy to read and review matters more, because I still read the code that matters: money, security, core rules.
- Strict matters most. Strong types, explicit errors and no hidden nulls turn many AI mistakes into build failures, at no cost in tokens or attention.

I think this is one reason Rust is attractive in AI-assisted work: its strictness is painful for a human, but not for an AI that iterates against compiler messages. That does not mean everyone should pick it. The right language still depends on the application, and in my experience AI works better with languages that have a lot of public code, which protects the established ones. My prediction: fewer new general-purpose languages, more strict languages becoming popular, and more small domain-specific ones.

## 3. Not everything should be a skill

Put each rule in the cheapest layer that can enforce it:

1. A script, alias, hook or CI job: deterministic and free.
2. An always-loaded rules file: short rules needed every time.
3. A skill: a situational procedure that needs judgment. It is an instruction file the model loads only when needed, ideally called by me by name.
4. A one-off prompt.

Example: a quick "save" commit is a shell alias, not AI. A milestone commit with a good message is a skill I call when a checklist item is done. The full test suite runs in CI, not in every AI round.

A skill is a procedure plus domain knowledge. A line like "act as a senior developer" adds little on its own; a 2024 study found that personas in system prompts did not improve accuracy on factual questions. What decides whether a skill gets used is its short description, because that is what the model reads to decide whether to load the rest of the file.

## 4. The ocean of Markdown (md) files

Markdown became memory (notes and handoff files between sessions), instructions (rules files and skills) and requirements (specs and checklists). It works because it is plain text: it can be diffed, versioned, and read by humans and models.

But markdown is not a programming language. It has no semantics, and a model may read the same file slightly differently each time. It is not a database either: no queries, no constraints, and no guarantee that two files agree. The real risks are stale files, contradictions and context bloat.

My rule: each fact lives in exactly one place, and everything else points to it. When code and md disagree, the code wins for what exists, and the md wins for what should exist.

## 5. Methodologies are feedback loops

| Practice | What it checks | Use it where |
|---|---|---|
| Spec / checklist | Are we building the right thing? | Any work that spans several files or sessions |
| DDD | Does the code model the business correctly? | Complex, rule-heavy domains: money, installments, commissions, settlements |
| TDD | Does this unit behave as specified? | Pure logic with exact rules: fee calculation, installment schedules |
| CI/CD | Does everything still work together? | Always, as the automatic gate |
| Manual inspection | Does it look and feel right? | Frontend and UX |

Mixing them is not a compromise. Each one fits the kind of error I fear in that layer.

## 6. My workflow

I write the md first, then the code, then I ask the AI to explore the code and save the result back into md. The final check is a diagram of the code, to see that its logic is what I wanted. I never leave the frontend to the AI alone: I inspect it myself and send screenshots to the AI with a UI/UX audit prompt.

Everything is tracked in a checklist, which is the single source of truth. Each item is done in a fresh session: I give the project structure, a fixed reply format and the checklist, so the work survives lost context. I call this checklist driven design. It says nothing about code structure (that is left to DDD or whatever fits); it controls how work is tracked and finished.

## 7. The thesis

The value of a programming language is now the quality of the feedback it gives. The human job moves from writing code to writing the independent check: acceptance criteria written before generation, by someone other than whoever wrote the code.

Without that, the loop can be gamed. An AI told to make the tests pass can weaken the tests, and if one model writes both the code and the tests, a misunderstood requirement passes everywhere. No loop catches a wrong requirement. That part stays human.

## Sources

- C++ began as "C with Classes": [C++ History Collection (Computer History Museum)](https://softwarepreservation.computerhistory.org/c_plus_plus)
- Why Java applets ended: [InfoQ, the end of Java applets](https://www.infoq.com/news/2021/03/end-of-applets/)
- Rust and memory safety without a garbage collector: [Cornell CS 3410 notes on Rust](https://www.cs.cornell.edu/courses/cs3410/2026sp/notes/rust.html)
- How skills are loaded: [Agent Skills overview](https://agentskills.io/)
- Personas in prompts: [Zheng et al., EMNLP Findings 2024](https://aclanthology.org/2024.findings-emnlp.888/)

*Drafted with AI assistance and edited by me.*
