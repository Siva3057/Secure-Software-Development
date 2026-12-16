AI Challenges in Secure Software Design

AI affects secure design in two ways: it helps write software, and it increasingly forms part of the software itself.

First, generated code is often unsafe. Veracode (2026) found that nearly half of AI-generated code contained known vulnerabilities when no security guidance was given. Because models learn from public code of mixed quality, their functional output can still contain insecure patterns (Glas et al., 2026).

Second, developers may over-trust AI. In one user study, participants using an assistant wrote less secure code but were more likely to believe it was secure (Perry et al., 2023). The volume and speed of the generated code can also overwhelm manual review (Glas et al., 2026).

Third, AI introduces supply-chain risks. Models may invent non-existent packages, which attackers can register with malicious code. Average hallucination rates were at least 5.2% for commercial models and 21.7% for open-source models (Spracklen et al., 2025).

Fourth, AI features expand the attack surface. Prompt injection remains the leading risk, while excessive agency has risen to third, reflecting models' growing influence over external systems (OWASP, 2026).

Finally, assurance is harder because identical prompts can produce different outputs, complicating reproduction and testing (Glas et al., 2026).

Designers should therefore treat AI output as untrusted, apply threat modelling and least-privilege access, verify dependencies, and retain human review and security testing throughout the development life cycle.


1. AI-generated response

Prompt: "Why is the successful development of secure software particularly difficult today?" (Claude, Anthropic, 11 December 2026)

Developing secure software is difficult today for several reasons. Modern systems are highly complex and interconnected, which increases the attack surface. Developers rely heavily on third-party libraries that may contain vulnerabilities. Cyber threats are constantly evolving, and attackers are becoming more sophisticated. Tight deadlines often lead teams to prioritise functionality over security. Many developers also lack security training, so human error is common. Finally, AI tools introduce new risks, although they can also help detect vulnerabilities. Organisations should therefore adopt a security-by-design approach, train staff and test regularly.

2. Critique

The response is clear, relevant and covers the main themes, but it has several weaknesses:

•	No evidence: it makes broad claims without sources or data.

•	Descriptive rather than analytical: it lists factors without showing how they interact or which matter most.

•	The statement is weak regarding "today" because it fails to address the long-standing problems of complexity, deadlines, and skills gaps, and it does not clarify what has changed.

•	Oversimplifying human factors: blaming training and human error overlooks organisational causes.

•	Vague on AI and solutions: it names no specific AI risk and doesn't consider why "security by design" is challenging to achieve.

3. My paragraph

Secure software development is particularly difficult today because long-standing problems are being intensified by the way software is now built. McGraw (2006) identifies connectivity, extensibility and complexity as drivers of software risk and argues that security must be built in throughout the lifecycle. Modern dependency on open-source components extends this problem beyond an organisation's own code; complex supply chains give attackers many opportunities to inject malicious code (Ladisa et al., 2023). The difficulty is also organisational. In a survey of 123 software developers, Assal and Chiasson (2019) found that problems often stemmed from inadequate organisational or process support rather than developers simply dismissing security. AI adds further pressure. Users of an AI assistant in one study wrote less secure code while being more confident in its security (Perry et al., 2023), and models can recommend non-existent packages that attackers could exploit (Spracklen et al., 2025). The central challenge is therefore not just a lack of technical knowledge but maintaining assurance over systems that developers do not wholly write, control or understand. 

References

Assal, H. and Chiasson, S. (2019) '"Think secure from the beginning": a survey with software developers', Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems. https://doi.org/10.1145/3290605.3300519

Glas, M., Nirschl, C., Lanyado, B. and van Niekerk, J. (2026) 'Insecure by design? A human-centric security perspective on AI-assisted software development', Computers & Security, 164, 104842. https://doi.org/10.1016/j.cose.2026.104842

Ladisa, P., Plate, H., Martinez, M. and Barais, O. (2023) 'SoK: taxonomy of attacks on open-source software supply chains', 2023 IEEE Symposium on Security and Privacy, pp. 1509–1526.

McGraw, G. (2006) Software security: building security in. Boston: Addison-Wesley.

OWASP GenAI Security Project (2026) OWASP GenAI LLM Top 10 2026. Available at: https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/ (Accessed: 10 December 2026).

Perry, N., Srivastava, M., Kumar, D. and Boneh, D. (2023) 'Do users write more insecure code with AI assistants?', Proceedings of the 2023 ACM SIGSAC Conference on Computer and Communications Security. https://doi.org/10.1145/3576915.3623157

Spracklen, J. et al. (2025) 'We have a package for you! A comprehensive analysis of package hallucinations by code-generating LLMs', 34th USENIX Security Symposium, pp. 3687–3706. A comprehensive analysis of package hallucinations by code generating LLMs', 34th USENIX Security Symposium, pp. 3687–3706.

Veracode (2026) Spring 2026 GenAI Code Security Update. Available at: https://veracode.com/blog/spring-2026-genai-code-security (Accessed: 10 December 2026).
