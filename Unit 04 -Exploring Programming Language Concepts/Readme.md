Recursion

The Towers of Hanoi puzzle moves a stack of disks of increasing size from a source peg to a target peg using a spare peg, moving one disk at a time without placing a larger disk onto a smaller one. Following Cormen and Balkcom's recursive approach, solving for $n$ disks breaks into three steps:
1.	Move the top $n - 1$ disks from source to spare.
2.	Move the largest bottom disk ($n$) from source to target.
3.	Move the $n - 1$ disks from spare to target.


Python Implementation (with Asterisk Disks)

This script prompts for the number of disks, represents disk size $k$ as "*" * k, tracks the pegs (A, B, C), prints each move along with the current peg stacks, and reports the total move count at the end.


Theoretical Maximum Disks Without Error

•	Practical / default CPython limit: Around $n \approx 995\text{–}1,000$ disks before raising RecursionError: maximum recursion depth exceeded. Even though the recursion tree has $2^n - 1$ total calls, the maximum active call stack depth along any single branch is $n$ (plus a small frame overhead from main()).

•	Purely theoretical limit: Python integers have arbitrary precision, so the move counter ($2^n - 1$) does not overflow a fixed 32-bit or 64-bit integer. If you raise sys.setrecursionlimit(...) and ignore time/memory, there is no hard integer cap on moves—though $n = 64$ already requires $2^{64} - 1 \approx 1.84 \times 10^{19}$ moves, which is practically impossible to finish.

What Limits the Number of Iterations / Executions?

1.	Call Stack Depth (RecursionError): Each recursive call pushes a stack frame onto Python's call stack. Exceeding sys.getrecursionlimit() (default 1000) immediately aborts execution.
2.	Exponential Time Complexity ($O(2^n)$): Every extra disk doubles the number of moves ($2^n - 1$). Doubling or incrementing $n$ rapidly multiplies runtime.
3.	Console I/O & Memory: Printing every step to the terminal is slow compared to CPU computation, and large disk sizes/strings or call frames consume memory.

Implications for Application and System Security

•	Denial of Service (DoS) via Algorithmic Complexity & Recursion: If an application exposes an endpoint, parser, or workflow where untrusted input controls recursive depth or exponential work ($O(2^n)$), an attacker can send a crafted input to spike CPU usage, exhaust memory, or trigger RecursionError / stack exhaustion—degrading or crashing the service for other users.

•	Defensive Controls Required: Validate and bound input sizes early (e.g., cap num_disks), enforce execution timeouts or resource quotas, and prefer iterative designs or bounded state machines where deep recursion is unnecessary.

