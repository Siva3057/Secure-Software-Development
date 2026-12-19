Developing an API for a Distributed Environment

This is an exercise to create a RESTful API using Python Flask. Click [here](https://codeburst.io/this-is-how-easy-it-is-to-create-a-rest-api-8a25122ab1f3) to find the Source code.

**Question 1**

Run the API.py code. Take a screenshot of the terminal output. What command did you use to compile and run the code?

Python is interpreted, so there's no separate compile step. It compiles to bytecode automatically when run. 

Screenshot above Code Result.png

**Question 2**

Run the following command at the terminal prompt: w3m http://127.0.0.1:5000/user/Ann

What happens when this command is run, and why?

This command has the final positional argument for the get function, so it returns a dictionary with Ann's information:

{

    "name": "Ann",

    "age": 32,

    "occupation": "Doctor"

}

**Question 3**

Run the following command at the terminal prompt: w3m http://127.0.0.1:5000/user/Adam

What happens when this command is run, and why?

Adam does not exist in the list or users, so the command result "user not found"

**Question 4**

What capability is achieved by the flask library?

Flask is a lightweight web framework that lets a Python program act as a web server and expose an API over HTTP. It handles URL routing, request parsing, responses and templating, and includes a development server. Database access and authentication come from your own code or extensions.

**Architecture Evolution Activity**

Based on your reading this week, could you write a section that might be appended to this paper, Salah et al, 2016, which would present the next phase of evolution history, from microservices to the technologies which are commonly in use today?

# Architecture Evolution: proposed new section

Beyond Microservices: The Cloud-Native Phase

Microservices allow services to be developed, deployed and scaled independently, but they move complexity into the network and operations. The next phase of evolution can be understood as a series of responses to that problem.

Containers and orchestration. Containers package a service with its dependencies, giving consistency across environments. Kubernetes automates their deployment, scaling and recovery. By 2025, 82% of container users ran it in production (CNCF, 2026). cncf

Service meshes. Tools such as Istio and Linkerd move encryption, retries and traffic control out of application code into a shared infrastructure layer.

Serverless computing. Platforms such as AWS Lambda run individual functions on demand, so developers no longer manage servers. This suits intermittent workloads, but brings start-up delays and a risk of vendor lock-in.

Event-driven architecture. Services increasingly communicate asynchronously through platforms such as Apache Kafka, which reduces direct dependencies but makes data consistency harder to reason about.

Platform engineering and observability. GitOps manages infrastructure from version control, internal developer platforms hide operational detail, and OpenTelemetry helps trace requests across services.

AI workloads. The same platforms now host machine learning services. Among organisations hosting generative AI models, 66% use Kubernetes for at least some inference (CNCF, 2026). cncf

These technologies mostly extend microservices rather than replace them. The trade-off remains complexity, and for small teams a well-structured monolith may still be the better choice.

References:

CNCF (2026) Annual Cloud Native Survey.

Salah, T. et al. (2016) The evolution of distributed systems towards microservices architecture. ICITST 2016
