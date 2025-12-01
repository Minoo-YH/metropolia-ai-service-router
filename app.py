from flask import Flask, render_template_string, request

app = Flask(__name__)

# --- HTML template with improved UI, extra info & suggested links ---
PAGE = """
<!doctype html>
<html>
  <head>
    <meta charset="utf-8">
    <title>Metropolia AI Service Router</title>
    <style>
      body {
        font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        background: linear-gradient(135deg, #0f172a, #020617);
        margin: 0;
        padding: 0;
        color: #e5e7eb;
      }
      .wrapper {
        min-height: 100vh;
        display: flex;
        align-items: center;
        justify-content: center;
        padding: 24px;
      }
      .card {
        background: rgba(15,23,42,0.96);
        border-radius: 18px;
        padding: 24px 28px;
        max-width: 880px;
        width: 100%;
        box-shadow: 0 18px 40px rgba(0,0,0,0.45);
        border: 1px solid rgba(148,163,184,0.35);
      }
      h1 {
        margin-top: 0;
        font-size: 1.9rem;
        margin-bottom: 0.25rem;
      }
      .subtitle {
        font-size: 0.95rem;
        color: #9ca3af;
        margin-bottom: 1.5rem;
        max-width: 640px;
      }
      textarea {
        width: 100%;
        border-radius: 12px;
        border: 1px solid #4b5563;
        padding: 10px 12px;
        font-size: 0.95rem;
        resize: vertical;
        min-height: 120px;
        background: #020617;
        color: #e5e7eb;
        box-sizing: border-box;
      }
      textarea::placeholder {
        color: #6b7280;
      }
      button {
        margin-top: 12px;
        padding: 10px 18px;
        border-radius: 999px;
        border: none;
        font-size: 0.95rem;
        font-weight: 500;
        cursor: pointer;
        background: #22c55e;
        color: #022c22;
        transition: transform 0.08s ease, box-shadow 0.08s ease, background 0.12s ease;
        box-shadow: 0 10px 25px rgba(34,197,94,0.35);
      }
      button:hover {
        transform: translateY(-1px);
        box-shadow: 0 14px 30px rgba(34,197,94,0.4);
      }
      button:active {
        transform: translateY(1px);
        box-shadow: 0 6px 16px rgba(34,197,94,0.3);
      }
      .pill-row {
        display: flex;
        gap: 8px;
        flex-wrap: wrap;
        margin-bottom: 0.35rem;
      }
      .pill {
        display: inline-block;
        padding: 4px 10px;
        border-radius: 999px;
        background: rgba(148,163,184,0.16);
        font-size: 0.75rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: #9ca3af;
      }
      .section-title {
        margin-top: 1.6rem;
        font-size: 1.05rem;
        font-weight: 600;
      }
      .section-grid {
        display: grid;
        grid-template-columns: minmax(0, 1.1fr) minmax(0, 1.1fr);
        gap: 16px;
        margin-top: 0.6rem;
      }
      .box {
        border-radius: 14px;
        padding: 12px 14px;
        background: rgba(15,23,42,0.96);
        border: 1px solid rgba(148,163,184,0.35);
      }
      .service-name {
        font-weight: 600;
        color: #e5e7eb;
      }
      .service-reason {
        font-size: 0.9rem;
        color: #d1d5db;
        margin-top: 4px;
      }
      .label {
        font-size: 0.78rem;
        text-transform: uppercase;
        letter-spacing: 0.12em;
        color: #9ca3af;
        margin-bottom: 4px;
      }
      pre {
        background: #020617;
        border-radius: 12px;
        padding: 12px 14px;
        font-size: 0.9rem;
        overflow-x: auto;
        border: 1px solid #4b5563;
        white-space: pre-wrap;
      }
      .hint {
        font-size: 0.8rem;
        color: #9ca3af;
        margin-top: 6px;
      }
      .examples {
        font-size: 0.85rem;
        color: #9ca3af;
        margin-top: 0.8rem;
      }
      .examples strong {
        color: #e5e7eb;
      }
      .error {
        color: #fecaca;
        font-size: 0.9rem;
        margin-top: 10px;
      }
      ul {
        padding-left: 18px;
        margin: 4px 0 0 0;
        font-size: 0.9rem;
        color: #d1d5db;
      }
      footer {
        font-size: 0.75rem;
        color: #6b7280;
        margin-top: 1.4rem;
        border-top: 1px solid rgba(55,65,81,0.7);
        padding-top: 0.7rem;
      }
      a {
        color: #38bdf8;
        text-decoration: none;
      }
      a:hover {
        text-decoration: underline;
      }
      @media (max-width: 720px) {
        .section-grid {
          grid-template-columns: minmax(0, 1fr);
        }
      }
    </style>
  </head>
  <body>
    <div class="wrapper">
      <div class="card">
        <div class="pill-row">
          <div class="pill">Metropolia · Concept demo</div>
          <div class="pill">No external API</div>
        </div>
        <h1>Metropolia AI Service Router</h1>
        <p class="subtitle">
          Describe your situation in normal language. The mock “AI” will detect
          an intent category, suggest a Metropolia service, propose next steps,
          and generate an example email in English. The logic is rule-based, but
          the design follows an LLM-style assistant.
        </p>

        <form method="post">
          <textarea
            name="input_text"
            placeholder="Example: I want to change my attendance for next semester, but I don't know who to contact in Metropolia."
          >{{ input_text or "" }}</textarea>
          <button type="submit">Get suggestion</button>
        </form>

        <p class="hint">
          This demo uses rule-based logic to simulate an AI assistant.
          In a real R&amp;D version, this function could be replaced
          with an LLM API call without changing the UI.
        </p>

        {% if error %}
          <div class="error">{{ error }}</div>
        {% endif %}

        {% if suggestion %}
          <div class="section-title">AI-style analysis</div>
          <div class="section-grid">
            <div class="box">
              <div class="label">Detected category</div>
              <div class="service-name">{{ suggestion.category }}</div>
              <div class="service-reason">{{ suggestion.category_explanation }}</div>
            </div>
            <div class="box">
              <div class="label">Suggested service / contact</div>
              <div class="service-name">{{ suggestion.service }}</div>
              <div class="service-reason">{{ suggestion.reason }}</div>
            </div>
          </div>

          {% if suggestion.steps %}
            <div class="section-title">Suggested next steps</div>
            <div class="box">
              <ul>
                {% for step in suggestion.steps %}
                  <li>{{ step }}</li>
                {% endfor %}
              </ul>
            </div>
          {% endif %}

          {% if suggestion.links %}
            <div class="section-title">Suggested links (Metropolia)</div>
            <div class="box">
              <ul>
                {% for link in suggestion.links %}
                  <li>
                    <a href="{{ link.url }}" target="_blank" rel="noreferrer">
                      {{ link.label }}
                    </a>
                  </li>
                {% endfor %}
              </ul>
            </div>
          {% endif %}
        {% endif %}

        {% if email_example %}
          <div class="section-title">Example email (English)</div>
          <pre>{{ email_example }}</pre>
        {% endif %}

        {% if not suggestion and not error %}
          <div class="examples">
            <strong>Try, for example:</strong><br>
            • “I feel very stressed about my studies and I don't know who to talk to.”<br>
            • “I need an official study certificate for Kela.”<br>
            • “I want to change my attendance from läsnä to poissa next semester.”<br>
            • “I cannot log in to OMA, my password seems broken.”
          </div>
        {% endif %}

        <footer>
          Frontend: Flask + inline HTML/CSS · Logic: Python rule-based intent routing ·
          Future work: replace <code>fake_ai_router()</code> with a real LLM backend
          and dynamic links fetched from Metropolia services.
        </footer>
      </div>
    </div>
  </body>
</html>
"""

# --- "Fake AI" logic: rule-based router with extra metadata & suggested links ---


def fake_ai_router(text: str) -> dict:
    """
    Simulate an AI that:
      - detects an intent category,
      - routes the student to the right service,
      - suggests next steps,
      - suggests useful Metropolia links,
      - and generates an example email.

    In a real R&D version this function would call an LLM API
    and return a similar JSON-like structure.
    """
    t = text.lower().strip()

    # Default: general question
    category = "General study question"
    category_explanation = (
        "The message does not clearly match a specific technical, health, or "
        "administrative topic, so it is treated as a general question."
    )
    service = "Study coordinator / student services"
    reason = (
        "For general questions about studies, a study coordinator or student "
        "services is usually the best first contact."
    )
    steps = [
        "Write a short summary of your situation.",
        "Check Metropolia's study services page for contact information.",
        "Send an email or book an appointment with a study coordinator.",
    ]
    links = [
        {
            "label": "Metropolia – Student services",
            "url": "https://opiskelijan.metropolia.fi/fi/tilat-ja-tyokalut/opiskelijapalvelut",
        }
    ]
    email_subject = "Question about my studies"
    email_body = (
        "Dear Study Coordinator,\n\n"
        "I have a question about my studies and I am not sure which service to contact.\n"
        "Here is my situation:\n"
        f"{text}\n\n"
        "Could you please tell me who I should contact or what I should do next?\n\n"
        "Best regards,\n[Your Name]"
    )

    # Attendance / registration
    if any(word in t for word in ["attendance", "läsnä", "poissa", "enroll", "registration"]):
        category = "Attendance / registration"
        category_explanation = (
            "You mention attendance, läsnä/poissa or registration, "
            "so the main topic is your study right and enrolment."
        )
        service = "Student services (study administration)"
        reason = (
            "Changes to attendance or registration are handled by student services, "
            "who can check deadlines and technical details."
        )
        steps = [
            "Check the official deadlines for changing your attendance status.",
            "Log in to OMA and see if you can update your information online.",
            "If you are unsure, email student services and describe your situation.",
        ]
        links = [
            {
                "label": "Student services (study administration)",
                "url": "https://opiskelijan.metropolia.fi/fi/tilat-ja-tyokalut/opiskelijapalvelut",
            },
            {
                "label": "Attendance & registration instructions",
                "url": "https://opiskelijan.metropolia.fi/fi/opintojen-suorittaminen/lukuvuoden-aikataulut/lukuvuodelle-ilmoittautuminen",
            },
        ]
        email_subject = "Question about my attendance / registration status"
        email_body = (
            "Dear Student Services,\n\n"
            "I would like to ask about my attendance/registration status for the next semester.\n"
            "I am not sure what I need to do and what the deadlines are.\n"
            "Could you please tell me the correct steps?\n\n"
            "Best regards,\n[Your Name]"
        )

    # Wellbeing / mental health
    elif any(
        word in t
        for word in ["stress", "burnout", "anxious", "anxiety", "depressed", "tired all the time"]
    ):
        category = "Wellbeing / mental health"
        category_explanation = (
            "You mention stress or difficulties with wellbeing, "
            "so the main topic is your mental health and ability to study."
        )
        service = "Student healthcare / study psychologist"
        reason = (
            "Student healthcare and study psychologists support students "
            "with stress, anxiety and other wellbeing issues."
        )
        steps = [
            "Visit the student wellbeing page to see what kind of support is available.",
            "Write down a few concrete examples of how stress affects your studies.",
            "Book a time with a nurse or study psychologist to discuss your situation.",
        ]
        links = [
            {
                "label": "Support for student wellbeing (English)",
                "url": "https://opiskelijan.metropolia.fi/en/guidance-and-support/support-for-student-wellbeing",
            },
            {
                "label": "Health care for students (English)",
                "url": "https://opiskelijan.metropolia.fi/en/guidance-and-support/health-care",
            },
        ]
        email_subject = "Support for study-related stress"
        email_body = (
            "Dear Student Health Service,\n\n"
            "I have been feeling very stressed about my studies and it is difficult to concentrate.\n"
            "I would like to ask if it is possible to book an appointment and discuss my situation.\n"
            "Any guidance or support would be very helpful for me.\n\n"
            "Best regards,\n[Your Name]"
        )

    # Study certificates / Kela / docs
    elif any(word in t for word in ["certificate", "todistus", "proof of studies", "kela"]):
        category = "Study certificate / official documents"
        category_explanation = (
            "You mention a certificate, ‘todistus’ or Kela, "
            "so the main topic is an official study document."
        )
        service = "Student services – study certificates"
        reason = (
            "Official study certificates and documents for Kela or other authorities "
            "are issued by student services."
        )
        steps = [
            "Check if there is an online form for requesting a study certificate.",
            "Make sure you know for which purpose you need the certificate (for example Kela).",
            "Contact student services if you cannot find the right form or page.",
        ]
        links = [
            {
                "label": "Ordering certificates (todistusten tilaaminen)",
                "url": "https://opiskelijan.metropolia.fi/fi/ohjeet-ja-kaytannot/todistusten-tilaaminen",
            }
        ]
        email_subject = "Request for official study certificate"
        email_body = (
            "Dear Student Services,\n\n"
            "I need an official study certificate for Kela / another authority.\n"
            "Could you please tell me how I can request and receive this certificate?\n"
            "If there are any forms or online services I should use, please let me know.\n\n"
            "Best regards,\n[Your Name]"
        )

    # IT / login / OMA issues
    elif any(
        word in t
        for word in [
            "password",
            "login",
            "oma",
            "metropolia account",
            "cant log in",
            "cannot log in",
        ]
    ):
        category = "Technical / IT access"
        category_explanation = (
            "You describe problems with logging in or using online services, "
            "so the main topic is technical access."
        )
        service = "IT helpdesk"
        reason = (
            "The IT helpdesk is responsible for Metropolia accounts, passwords "
            "and access to services like OMA."
        )
        steps = [
            "Try resetting your password using the official Metropolia password tools.",
            "Check if the problem happens on another browser or device.",
            "If the issue continues, contact the IT helpdesk with a short description and screenshots.",
        ]
        links = [
            {
                "label": "Metropolia – User ID and login FAQ",
                "url": "https://wiki.metropolia.fi/pages/viewpage.action?pageId=262081717",
            }
        ]
        email_subject = "Problem with my Metropolia login / account"
        email_body = (
            "Dear IT Helpdesk,\n\n"
            "I am having problems logging in to Metropolia services (for example OMA).\n"
            "I have tried to reset my password, but it still does not work.\n"
            "Could you please help me solve this issue?\n\n"
            "Best regards,\n[Your Name]"
        )

    return {
        "category": category,
        "category_explanation": category_explanation,
        "service": service,
        "reason": reason,
        "steps": steps,
        "links": links,
        "email_subject": email_subject,
        "email_body": email_body,
    }


@app.route("/", methods=["GET", "POST"])
def index():
    suggestion = None
    email_example = None
    input_text = None
    error = None

    if request.method == "POST":
        input_text = request.form.get("input_text", "").strip()
        if not input_text:
            error = "Please describe your situation before submitting."
        else:
            data = fake_ai_router(input_text)
            suggestion = {
                "category": data["category"],
                "category_explanation": data["category_explanation"],
                "service": data["service"],
                "reason": data["reason"],
                "steps": data["steps"],
                "links": data["links"],
            }
            email_example = f"Subject: {data['email_subject']}\n\n{data['email_body']}"

    return render_template_string(
        PAGE,
        suggestion=suggestion,
        email_example=email_example,
        input_text=input_text,
        error=error,
    )


if __name__ == "__main__":
    app.run(debug=True)

