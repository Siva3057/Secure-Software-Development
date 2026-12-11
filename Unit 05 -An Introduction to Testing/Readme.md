Assessing the Complexity of Code

1. Perspectives on Guo et al. (2024) – Exploring the Potential of ChatGPT in Automated Code Refinement

In Guo et al. (2024), the authors investigate how effectively ChatGPT can handle code refinement tasks (such as fixing bugs, optimizing code, or refactoring based on code review comments).

Key findings and principles from this study that are widely agreed upon include:

Viability of LLMs in Code Review Pipelines: General-purpose LLMs like ChatGPT demonstrate a strong capacity to comprehend software engineering review comments and apply targeted code corrections, frequently outperforming early baseline deep-learning models dedicated to code review.

Sensitivity to Configuration and Prompts: The study emphasizes that the success of automated code refinement is heavily contingent on prompt engineering and model parameters. Notably, lower temperatures (e.g., setting temperature to 0) yield more deterministic and reliable outputs for structural refinement tasks compared to high-temperature settings, which introduce erratic syntax or logical regressions.

Remaining Bottlenecks: While automated refinement reduces manual overhead, LLMs can still suffer from context misapplication—misinterpreting complex code dependencies or applying localized fixes that break broader program architecture.

2. Understanding the Complexity of Artificially Generated Code

Drawing from comprehensive empirical evaluations like Liu et al. (2024) ("No Need to Lift a Finger Anymore? Assessing the Quality of Code Generation by ChatGPT", IEEE Transactions on Software Engineering), our understanding of the complexity of AI-generated code involves several key dimensions:

Functional Correctness vs. Structural Complexity: ChatGPT and similar LLMs excel at generating code snippets for routine, well-defined algorithmic problems (e.g., standard LeetCode-style logic) where the problem space is self-contained. However, as the algorithmic or structural complexity increases (e.g., deep nested logic, multi-component state management, or intricate data flows), the rate of logical errors and syntax faults increases.

Cyclomatic and Cognitive Complexity: Artificially generated code tends to rely on monolithic, linear approaches to problem-solving. It frequently misses opportunities for clean object-oriented abstraction or modular design unless explicitly guided by detailed prompts. This can lead to code that is functionally operational yet structurally tangled (high cyclomatic complexity), making it harder for human developers to maintain.

Security and Vulnerability Complexities: Studies evaluating code generation across various common weakness enumerations (CWEs) highlight that LLMs often overlook critical edge cases, input sanitization, and memory-safety boundaries. When handling complex security requirements, AI models can produce code that looks syntactically sophisticated but harbors subtle, high-risk vulnerabilities.

The "Illusion of Competence": AI-generated code often looks clean, idiomatic, and well-commented because LLMs are optimized to generate human-like text patterns. This stylistic fluency can mask underlying logical flaws or architectural mismatches, requiring rigorous human-in-the-loop review to ensure the code is production-ready.
