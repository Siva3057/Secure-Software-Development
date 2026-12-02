Programming Language Security – Critical Evaluation

Key reading: Cifuentes, C. and Bierman, G. (2019), What is a Secure Programming Language?

Introduction

Programming language security is an important aspect of software development because the language used to develop an application can influence how easily security vulnerabilities are introduced. Some programming languages provide built-in features that help developers prevent security problems, while others require developers to manage security risks themselves.

Cifuentes and Bierman (2019) argue that no mainstream programming language can be considered completely secure. Their research identifies three major categories of software vulnerabilities: buffer errors, injection errors and information leaks. These findings provide a useful basis for evaluating the security of Python and comparing it with C.

1. What factors determine whether a programming language is secure or not?

A programming language's security depends largely on the protection mechanisms and built-in features it provides to prevent common software vulnerabilities.

According to Cifuentes and Bierman (2019), three important factors determine whether a programming language can be considered secure:

1. Memory safety and buffer error prevention

A secure language should protect memory from unauthorised access and prevent buffer overflow errors. Buffer overflows occur when a program writes more data into a memory location than it can accommodate, potentially corrupting other memory or allowing attackers to execute malicious code. Languages with automatic memory management reduce the risk of these errors.

2. Protection against injection attacks

A secure language should provide mechanisms to prevent malicious input from being interpreted as executable commands or code. Examples include SQL injection, cross-site scripting (XSS) and command injection. Features such as parameterised queries, input validation and safe handling of user-supplied data help reduce these risks.

3. Information confidentiality and protection against data leaks

A secure language should help developers protect sensitive information from being unintentionally exposed. Information leaks can occur through application logs, error messages, databases or unauthorised data access. Appropriate information-flow controls can help ensure that confidential information is only accessible to authorised users.

The authors also highlight the importance of balancing security with performance and ease of development. Security features should be practical to implement without introducing excessive complexity or performance overhead.

Therefore, a programming language should not be judged as secure simply because it is modern or widely used. Its ability to prevent common vulnerabilities through built-in security mechanisms is much more important. 

2. Could Python be classed as a secure language? Justify your answer.

Python can be considered a relatively safe programming language, but it cannot be classified as completely secure.

One of Python's main security advantages is automatic memory management. Unlike C, Python manages memory allocation and deallocation automatically, reducing the likelihood of buffer overflow vulnerabilities caused by incorrect manual memory management. Python also provides built-in data structures and libraries that help developers write applications without directly manipulating memory addresses.

However, Python does not automatically prevent all security vulnerabilities. For example, applications can still experience SQL injection if developers construct database queries using unsafe string concatenation. Similarly, sensitive information may be exposed through application logs, poorly configured access controls or inappropriate handling of confidential data.

Another important consideration is that Python allows developers to execute external commands and interact with system resources. If user input is not properly validated, attackers may exploit these capabilities to execute malicious commands.

Cifuentes and Bierman (2019) identify Python as one of the mainstream languages that addresses buffer errors through managed memory. However, their research concludes that Python, like other mainstream languages examined, does not provide built-in protection against all three major vulnerability categories.

My assessment: Python offers useful security advantages, particularly through automatic memory management, but its security ultimately depends on how developers implement applications and use appropriate security practices. Therefore, I would describe Python as a relatively safe language rather than a fully secure programming language. 

3. Python would be a better language to create operating systems than C. Discuss.

I disagree with the statement that Python would be a better language for creating operating systems than C. Although Python offers several security and development advantages, C remains more suitable for developing operating systems because of its performance, hardware access and low-level programming capabilities.

Advantages of Python

Python is relatively easy to learn, read and maintain. Its automatic memory management reduces the risk of memory-related programming errors, including buffer overflows. This can make software development more straightforward and reduce some security risks.

Python also provides extensive libraries that can simplify programming tasks. It is particularly useful for developing automation tools, system administration scripts and applications that interact with operating systems.

Advantages of C

C is widely used in operating system development because it provides direct access to memory and hardware resources. Operating systems need to manage essential components such as processors, memory, device drivers and hardware communication.

C also offers high execution speed and efficient resource utilisation. These characteristics are particularly important in operating systems, where performance and precise control over hardware are essential.

However, C has security disadvantages. Developers must manage memory manually, which increases the risk of buffer overflows, memory corruption and other vulnerabilities. Cifuentes and Bierman (2019) identify C as lacking managed memory protection against buffer errors.

Critical comparison

| Factor | Python | C |

| :--- | :--- | :--- |

| Memory management | Automatic | Manual |

| Buffer overflow protection | Stronger by default | Requires careful management |

| Performance | Generally slower | Generally faster |

| Hardware access | Limited and usually indirect | Direct and extensive |

| Development complexity | Relatively easy | More complex |

| Operating system development | Limited suitability | Highly suitable 

Although Python offers advantages in readability and memory safety, its runtime requirements and performance overhead make it less suitable for developing operating system kernels. C provides the low-level control and efficiency required for this purpose.

An important alternative is Rust, which combines low-level systems programming capabilities with stronger memory safety mechanisms through its ownership and borrowing system. Cifuentes and Bierman (2019) discuss Rust as a promising approach to reducing memory-related vulnerabilities without sacrificing performance.

My conclusion: C remains a more appropriate choice than Python for developing operating system kernels. However, Python can complement C by supporting system administration, automation and other operating system-related tasks. Rust also represents a promising alternative because it offers a better balance between performance and memory safety.

Overall conclusion

Cifuentes and Bierman (2019) demonstrate that programming language security depends on the ability to prevent common vulnerabilities rather than simply on the popularity or age of a language.

Python provides important security benefits through automatic memory management, but it does not eliminate injection attacks or information leaks. C offers greater control and performance, making it more appropriate for operating system development, although it introduces additional memory-management risks.

Ultimately, no programming language guarantees complete security. Secure software development requires appropriate language selection, good programming practices, testing and continuous security improvements.

References

Cifuentes, C. and Bierman, G. (2019) 'What is a Secure Programming Language?', 3rd Summit on Advances in Programming Languages (SNAPL 2019), Leibniz International Proceedings in Informatics, 136, pp. 3:1–3:15. https://doi.org/10.4230/LIPIcs.SNAPL.2019.3.

Additional reading

•	Hritcu, C., Chisnall, D., Garg, D. and Payer, M. (2019) 'Secure Compilation'. SIGPLAN Blog. Read the article.

•	Cifuentes, C. and Bierman, G. (2019) Read the full research paper (PDF)
