\# Metropolia AI Service Router (Concept Demo, No External API)



This is a small Flask web app that \*\*simulates an AI assistant for Metropolia students\*\*.



Many students (especially new and international students) find Metropolia’s online services a bit confusing.  

They are not always sure:



\- where to click on the website,

\- which service or person to contact,

\- or what kind of email they should send.



This project is a \*\*concept demo\*\* that shows how an AI-style assistant could help students navigate Metropolia’s services.



---



\## 🔍 What the app does



The user writes a short description of their situation in natural language, for example:



\- “I want to change my attendance for next semester.”  

\- “I feel very stressed about my studies.”  

\- “I need a study certificate for Kela.”  

\- “I cannot log in to OMA, my password is not working.”



The app then:



1\. \*\*Detects an intent category\*\*  

&nbsp;  Examples:

&nbsp;  - \*Attendance / registration\*  

&nbsp;  - \*Wellbeing / mental health\*  

&nbsp;  - \*Study certificate / official documents\*  

&nbsp;  - \*Technical / IT access\*  

&nbsp;  - \*General study question\*



2\. \*\*Suggests the most relevant Metropolia service\*\*, such as:

&nbsp;  - Student services (opiskelijapalvelut)  

&nbsp;  - Student healthcare / study psychologist  

&nbsp;  - IT helpdesk  

&nbsp;  - Study coordinator



3\. \*\*Proposes concrete next steps\*\*  

&nbsp;  For example:

&nbsp;  - check a certain instruction page  

&nbsp;  - prepare specific information  

&nbsp;  - book an appointment  

&nbsp;  - send an email



4\. \*\*Shows useful Metropolia links\*\*  

&nbsp;  The app suggests real Metropolia pages, for example:

&nbsp;  - Student services  

&nbsp;  - Attendance \& registration instructions  

&nbsp;  - Support for student wellbeing  

&nbsp;  - Health care for students  

&nbsp;  - Ordering study certificates  

&nbsp;  - User ID and login FAQ



5\. \*\*Generates a polite example email in English\*\*  

&nbsp;  The app creates:

&nbsp;  - a subject line  

&nbsp;  - a short, polite message body  

&nbsp;  - a closing line  



&nbsp;  The student can copy the email, replace `\[Your Name]`, and send it to the correct service.



---



\## 🧠 How the “AI” works (no external API)



There is \*\*no real LLM or OpenAI API\*\* in this project.



Instead, the core logic is implemented in a Python function:



```python

fake\_ai\_router(text: str) -> dict

This function:



reads the user’s text,



uses simple keyword-based rules to:



pick an intent category,



select a service,



build a list of suggested steps,



choose relevant Metropolia links,



generate an example email.



The function returns a JSON-like dictionary with fields such as:



category



category\_explanation



service



reason



steps



links



email\_subject



email\_body



The user interface is designed like an LLM assistant, so in a future R\&D version this function could be replaced with an actual LLM API call without changing the UI.



🧩 Tech stack

Backend / Web framework: Flask (Python)



Frontend: HTML + CSS (inline template in app.py)



Logic: Pure Python, rule-based AI simulation



No external AI services, no databases



▶️ How to run the app locally

Clone the repository:



bash

Copy code

git clone https://github.com/Minoo-YH/metropolia-ai-service-router.git

cd metropolia-ai-service-router

(Optional) Create and activate a virtual environment:



bash

Copy code

python -m venv .venv

\# On Windows:

.venv\\Scripts\\activate

\# On macOS/Linux:

source .venv/bin/activate

Install dependencies:



bash

Copy code

pip install flask

\# or, if you add more later:

\# pip install -r requirements.txt

Run the app:



bash

Copy code

python app.py

Open the app in your browser:



text

Copy code

http://127.0.0.1:5000

💡 Example use cases

Some example inputs you can try:



“I want to change my attendance from läsnä to poissa next semester.”



“I feel very stressed and I can’t focus on my studies.”



“I need an official study certificate for Kela.”



“I cannot log in to OMA, my password seems broken.”



For each one, the app will:



detect a category (e.g. Attendance / registration),



suggest a service (e.g. Student services),



show relevant Metropolia links,



and generate an example email.



🚀 Future ideas

This is a concept demo, but it is designed so that it can grow:



Replace fake\_ai\_router() with a real LLM backend (e.g. OpenAI, local model, etc.).



Support Finnish input and generate simple Finnish explanations.



Integrate with Metropolia’s actual systems (OMA / internal APIs) to suggest personalised actions.



Log anonymised queries (according to privacy rules) to learn which topics are most common for students.



Add “copy email” and “language switch” buttons in the UI.



👤 About the developer

The project was created as part of an application to an AI development project at Metropolia.



Background in full-stack web development (Ammattiopisto Varia).



Interest in software engineering and applied AI.



Focus on making tools that solve real everyday problems for students.

::contentReference[oaicite:0]{index=0}



