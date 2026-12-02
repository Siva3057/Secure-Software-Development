Evil Regex and security

1. What is Evil Regex?
Evil Regex refers to a poorly designed regular expression that can cause a program to take an excessive amount of time to process certain inputs.
It is closely associated with an attack known as Regular Expression Denial of Service (ReDoS).
This vulnerability occurs when an attacker submits specially crafted input that forces the regex engine to perform repeated calculations and backtracking while attempting to find a match.
For example:

import re
pattern = re.compile(r"^(a+)+$")
test_input = "aaaaaaaaaaaaaaaaaaaaaaaa!"
result = pattern.match(test_input)

The expression contains nested repetition. When the input does not match, the regex engine may explore numerous possible combinations before rejecting it.
According to Weidman (n.d.), an Evil Regex commonly contains:

•	Groups with repetition.

•	Repeated expressions inside other repeated groups.

•	Overlapping alternatives that create multiple matching possibilities.

The result can be excessive CPU consumption, slow application performance or even an application becoming unresponsive.
An attacker could exploit this vulnerability to prevent legitimate users from accessing an online service. 

2. What are the common problems associated with regex? How can these be mitigated?

Regular expressions are useful for validating information, but they can introduce several problems when implemented incorrectly.


| Common problem | Explanation | Mitigation |
| :--- | :--- | :--- |
| Catastrophic backtracking | The regex engine repeatedly tries different matching combinations, potentially consuming excessive CPU resources. | Avoid nested repetition and overlapping alternatives. |
| ReDoS attacks | Attackers submit specially crafted inputs to slow down or disable an application. | Use simple patterns, limit input length and apply execution time limits where supported. |
| Incorrect validation | Poorly written regex may accept invalid information or reject valid information. | Test patterns against valid, invalid and boundary-case inputs. |
| Complex expressions | Long and complicated regex patterns are difficult to understand, maintain and debug. | Use readable expressions, comments and modular validation. |
| Excessive input | Very long or unexpected user input can increase processing time and resource consumption. | Apply input-length restrictions and validate data on the server. |
| Regex injection | Allowing users to supply regex patterns can expose applications to malicious expressions. | Avoid compiling untrusted user-supplied regex patterns. Escape dynamic input where appropriate. |

3. How and why could regex be used as part of a security solution?

Regular expressions can contribute to application security by helping developers identify, validate and filter information entered into a system.
Some practical examples include:

1. Input validation
Regex can check that user input follows an expected format before it is processed.
For example, a system can validate:
•	Email addresses.
•	UK postcodes.
•	Telephone numbers.
•	Usernames and passwords.
This helps prevent unexpected or incorrectly formatted data from entering an application.

2. Detecting suspicious input
Regex can identify potentially dangerous patterns in user-submitted information, including certain script tags or suspicious input strings.
For example, a developer could search for HTML script elements:

import re
user_input = "<script>alert('test')</script>"
if re.search(r"<script\b", user_input, re.IGNORECASE):    
print("Potentially suspicious script detected")
else:    print("No script pattern detected")

This is a basic detection example, not a complete defence against Cross-Site Scripting (XSS). Proper HTML output encoding and appropriate sanitisation are also required.

3. Password policy enforcement
Regex can help enforce password requirements, such as:
•	Minimum password length.
•	At least one uppercase letter.
•	At least one lowercase letter.
•	At least one number.
•	At least one special character.
However, regex should not be used as a replacement for secure password storage, password hashing or multi-factor authentication.

4. Identifying sensitive information

Regex can help detect patterns that resemble credit card numbers, telephone numbers or other sensitive information in application logs and documents. This can support data protection and prevent accidental exposure of personal information.
Why is this important?
Using regex as part of a security solution helps organisations maintain data quality, reduce certain input-related vulnerabilities and identify potentially suspicious information before it is processed.
However, regex should be combined with other security controls, including encryption, access controls, secure coding practices and regular security testing.

4. How can we ensure the postcode solution is not subject to an Evil Regex attack?

The postcode program reduces the risk of Evil Regex attacks through several measures:
1.	Keep the regex simple: Avoid unnecessary nested groups and repeated expressions.
2.	Limit input length: The program rejects inputs longer than eight characters.
3.	Use full matching: fullmatch() ensures the entire input is checked.
4.	Avoid user-defined patterns: Users should not be allowed to supply their own regex expressions.
5.	Test unusual inputs: Test long strings, unexpected characters and invalid postcode combinations.
6.	Use additional security controls: Apply server-side validation and resource limits.
The postcode pattern is relatively simple and does not contain nested repetition, reducing the risk of catastrophic backtracking.
One correction to the code above: to exclude all six prohibited letters accurately, replace the final character class with [ABDEFGHJLNPQRSTUWXYZ]:

postcode_pattern = re.compile(    
r"^(?:GIR 0AA|[A-Z]{1,2}[0-9][A-Z0-9]?[ ]?[0-9][ABDEFGHJLNPQRSTUWXYZ]{2})$",    
re.IGNORECASE
)

This is a more accurate character restriction for the final two positions.
Conclusion
Regular expressions are valuable tools in software development because they allow programmers to identify patterns, validate information and improve data security. The UK postcode exercise demonstrates how Python can use regex to check whether information follows a specified format.
However, developers must understand the security risks associated with regex, particularly Evil Regex and ReDoS attacks. By using simple expressions, limiting input length and testing against malicious inputs, developers can reduce these risks.
Overall, regex should be treated as one component of a wider security strategy rather than a complete security solution.

References
The following references can be included in your e-portfolio:
1.	Ideal Postcodes (2020) Postcode validation. Available at: Ideal Postcodes – Postcode Validation.
2.	Jaiswal (2020) Regular expressions tutorial. Use the specific tutorial link provided in your module materials for the complete reference.
3.	Python Software Foundation (n.d.) Regular Expression HOWTO. Available at: Python Documentation.
4.	Weidman, A. (n.d.) Regular Expression Denial of Service – ReDoS. OWASP. Available at: OWASP – ReDoS.
