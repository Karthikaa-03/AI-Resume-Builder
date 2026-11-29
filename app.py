import streamlit as st
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, HRFlowable
)


st.set_page_config(
    page_title="AI Resume Builder",
    page_icon="📄",
    layout="wide"
)

st.title("✨ AI Resume Builder")
st.write(
    "Create a clear, professional resume with AI-assisted writing. "
    "Enter accurate information, review all generated text, and download your PDF."
)
st.info(
    "For privacy, use sample details while testing. Do not enter passwords, "
    "government ID numbers, or other sensitive information."
)


def create_pdf(data, summary, project_text):
    """Create a simple A4 resume PDF and return its bytes."""
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=16 * mm,
        bottomMargin=16 * mm,
    )

    styles = getSampleStyleSheet()
    name_style = ParagraphStyle(
        "ResumeName",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=21,
        leading=25,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#17365D"),
        spaceAfter=6,
    )
    contact_style = ParagraphStyle(
        "Contact",
        parent=styles["Normal"],
        alignment=TA_CENTER,
        fontSize=9,
        leading=12,
        spaceAfter=10,
    )
    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=11,
        leading=14,
        textColor=colors.HexColor("#17365D"),
        spaceBefore=10,
        spaceAfter=4,
    )
    body_style = ParagraphStyle(
        "ResumeBody",
        parent=styles["BodyText"],
        fontSize=9,
        leading=13,
        spaceAfter=3,
    )

    story = [
        Paragraph(escape(data["name"]), name_style),
    ]

    contact_parts = [
        value for value in (data["email"], data["phone"], data["location"])
        if value.strip()
    ]
    if contact_parts:
        story.append(Paragraph(escape(" | ".join(contact_parts)), contact_style))

    story.append(HRFlowable(width="100%", thickness=0.8, color=colors.HexColor("#9AAFC5")))

    def add_section(title, content):
        content = (content or "").strip()
        if not content:
            return
        story.append(Paragraph(escape(title.upper()), heading_style))
        for line in content.splitlines():
            line = line.strip()
            if line:
                story.append(Paragraph(escape(line), body_style))

    add_section("Professional Summary", summary)
    add_section("Education", data["education"])
    add_section("Technical Skills", data["skills"])
    add_section("Projects", project_text or data["projects"])
    add_section("Experience", data["experience"])
    add_section("Certifications and Achievements", data["achievements"])

    doc.build(story)
    return buffer.getvalue()


with st.form("resume_details"):
    st.header("1. Personal information")
    name = st.text_input("Full name *", placeholder="Example: Arun Kumar")
    col1, col2 = st.columns(2)
    with col1:
        email = st.text_input("Email", placeholder="arun@example.com")
    with col2:
        phone = st.text_input("Phone (optional)", placeholder="+91 ...")
    location = st.text_input("City / Location (optional)", placeholder="Chennai, India")
    target_role = st.text_input(
        "Target job role *",
        placeholder="Example: Entry-Level Python Developer"
    )

    st.header("2. Education")
    education = st.text_area(
        "Education details",
        placeholder="B.E. Computer Science\nCollege name | Graduation year"
    )

    st.header("3. Skills")
    skills = st.text_area(
        "Technical and other relevant skills",
        placeholder="Python, Java, HTML, CSS, communication"
    )

    st.header("4. Projects")
    projects = st.text_area(
        "Project details",
        placeholder="Project name — tools used — what you actually built"
    )

    st.header("5. Experience")
    experience = st.text_area(
        "Work experience or internship (optional)",
        placeholder="Add genuine experience, or leave blank if you are a fresher."
    )

    st.header("6. Certifications and achievements")
    achievements = st.text_area(
        "Certifications and achievements (optional)",
        placeholder="Course or certificate name — issuing organization — year"
    )

    submitted = st.form_submit_button(
        "Save details and create AI prompt",
        type="primary",
        use_container_width=True
    )


if submitted:
    if not name.strip() or not target_role.strip():
        st.error("Please enter your full name and target job role.")
    else:
        st.session_state["resume_data"] = {
            "name": name.strip(),
            "email": email.strip(),
            "phone": phone.strip(),
            "location": location.strip(),
            "target_role": target_role.strip(),
            "education": education.strip(),
            "skills": skills.strip(),
            "projects": projects.strip(),
            "experience": experience.strip(),
            "achievements": achievements.strip(),
        }
        st.session_state["ai_prompt"] = f"""
Act as a careful, professional resume-writing assistant.

Create ATS-friendly resume wording for this target role:
{target_role}

Candidate information:
Education: {education}
Skills: {skills}
Projects: {projects}
Experience: {experience}
Certifications and achievements: {achievements}

Return exactly these two sections:
1. Professional Summary
2. Improved Project Descriptions

Rules:
- Use only facts supplied above.
- Do not invent employers, dates, marks, qualifications, skills, or achievements.
- If information is missing, do not make it up.
- Use clear, concise, beginner-friendly professional language.
- Keep the content relevant to the target role.
"""
        st.session_state["ai_summary"] = ""
        st.session_state["ai_projects"] = ""


if "resume_data" in st.session_state:
    data = st.session_state["resume_data"]

    st.divider()
    st.header("7. AI writing assistant")
    st.write(
        "Copy this prompt into ChatGPT or Gemini. Review the response, "
        "then paste the relevant text into the boxes below."
    )
    st.text_area(
        "AI prompt (copy this text)",
        value=st.session_state["ai_prompt"],
        height=260,
    )
    st.code(st.session_state["ai_prompt"], language="text")

    st.text_area(
        "Paste your AI-generated professional summary",
        key="ai_summary",
        height=120,
        placeholder="Paste the summary generated by your AI assistant."
    )
    st.text_area(
        "Paste improved project descriptions (optional)",
        key="ai_projects",
        height=140,
        placeholder="Paste improved descriptions of your real projects."
    )
    st.caption(
        "AI content is not automatically verified. Check every statement "
        "and remove anything inaccurate before downloading."
    )

    summary = st.session_state.get("ai_summary", "").strip()
    if not summary:
        summary = (
            f"Entry-level candidate seeking a {data['target_role']} role. "
            "Motivated to apply the education and skills listed in this resume."
        )

    project_text = st.session_state.get("ai_projects", "").strip()

    st.divider()
    st.header("8. Resume preview")

    left, right = st.columns([2, 1])
    with left:
        st.title(data["name"])
        contact = " | ".join(
            item for item in (data["email"], data["phone"], data["location"])
            if item
        )
        if contact:
            st.caption(contact)

        st.subheader("Professional Summary")
        st.write(summary)

        for title, content in [
            ("Education", data["education"]),
            ("Technical Skills", data["skills"]),
            ("Projects", project_text or data["projects"]),
            ("Experience", data["experience"]),
            ("Certifications and Achievements", data["achievements"]),
        ]:
            if content.strip():
                st.subheader(title)
                st.write(content)

    with right:
        st.markdown("### Before downloading")
        st.write("- Check spelling and contact details.")
        st.write("- Confirm all claims are accurate.")
        st.write("- Use a professional email address.")
        st.write("- Keep the resume relevant to the role.")

    pdf_bytes = create_pdf(data, summary, project_text)
    st.download_button(
        "📥 Download resume as PDF",
        data=pdf_bytes,
        file_name="AI_Resume.pdf",
        mime="application/pdf",
        type="primary",
        use_container_width=True,
    )
    st.success("Your resume preview is ready.")
else:
    st.warning("Complete the form above and click 'Save details and create AI prompt' to continue.")
