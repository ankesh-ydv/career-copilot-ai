import streamlit as st
import sys
import os
import time
import json
import pandas as pd
from typing import Optional, List

# Ensure root is in path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from agents.orchestrator import OrchestratorAgent, OrchestratorWorkflowOutput
from security.redactor import PiiRedactor

# ----------------- PAGE CONFIG & THEME -----------------
st.set_page_config(
    page_title="Career Copilot AI | Production Dashboard",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Sleek CSS Injection
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }
    
    h1, h2, h3, h4 {
        font-family: 'Outfit', sans-serif;
        font-weight: 700;
    }
    
    /* Sleek gradient background header */
    .hero-container {
        background: linear-gradient(135deg, #1A0E2E 0%, #4A154B 100%);
        padding: 2rem;
        border-radius: 16px;
        color: white;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.15);
    }
    
    /* Custom Card Style */
    .glass-card {
        background: rgba(255, 255, 255, 0.02);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.2);
    }
    
    .metric-card {
        background: linear-gradient(135deg, #1A0E2E 0%, #120921 100%);
        border: 1px solid #3c325c;
        border-radius: 16px;
        padding: 1.5rem;
        text-align: center;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
    }

    /* Button styling */
    .stButton>button {
        background: linear-gradient(90deg, #6B3FA0 0%, #4A154B 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 0.6rem 2.5rem !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 15px rgba(107, 63, 160, 0.4) !important;
        width: 100%;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(107, 63, 160, 0.6) !important;
    }
</style>
""", unsafe_allow_html=True)

# ----------------- SESSION STATE -----------------
if "pipeline_output" not in st.session_state:
    st.session_state.pipeline_output = None
if "raw_resume_text" not in st.session_state:
    st.session_state.raw_resume_text = ""
if "raw_job_text" not in st.session_state:
    st.session_state.raw_job_text = ""

# ----------------- SIDEBAR -----------------
st.sidebar.markdown("<h2 style='color:#A855F7; margin-top:0;'>🛠️ Control Panel</h2>", unsafe_allow_html=True)

# Model Selection
st.sidebar.subheader("Brain Settings")
model_select = st.sidebar.selectbox("LLM Core", ["gemini-2.5-flash", "gemini-2.5-pro"])

# Load Sample Data triggers
st.sidebar.subheader("💡 Demo Quick Load")
if st.sidebar.button("Load Sample Backend Dev Data"):
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    try:
        with open(os.path.join(base_dir, "data", "sample_resume.txt"), "r", encoding="utf-8") as f:
            st.session_state.raw_resume_text = f.read()
        with open(os.path.join(base_dir, "data", "sample_job.txt"), "r", encoding="utf-8") as f:
            st.session_state.raw_job_text = f.read()
        st.toast("Sample data loaded successfully!", icon="✅")
    except Exception as e:
        st.error(f"Error loading samples: {e}")

st.sidebar.divider()
st.sidebar.caption("Career Copilot AI • Production Build 2026")

# ----------------- MAIN HEADER -----------------
st.markdown("""
<div class="hero-container">
    <h1 style="margin: 0; font-size: 2.5rem; letter-spacing: -0.5px;">Career Copilot AI 🚀</h1>
    <p style="margin: 0.5rem 0 0 0; opacity: 0.8; font-size: 1rem;">
        Secure, Multi-Agent Application tuning. Dissect job metrics, redact PII, build roadmaps, and optimize conversion.
    </p>
</div>
""", unsafe_allow_html=True)

# ----------------- GRID INPUTS -----------------
col_in_1, col_in_2 = st.columns([1, 1], gap="medium")

with col_in_1:
    st.markdown("### 📄 1. Candidate Resume")
    uploaded_file = st.file_uploader("Upload Resume (.txt)", type=["txt"])
    
    if uploaded_file is not None:
        try:
            st.session_state.raw_resume_text = uploaded_file.read().decode("utf-8")
        except Exception as e:
            st.error(f"Error reading uploaded file: {e}")
            
    resume_input = st.text_area(
        "Edit Resume Content:",
        value=st.session_state.raw_resume_text,
        height=200,
        placeholder="Paste academic resume text here..."
    )

with col_in_2:
    st.markdown("### 💼 2. Target Job Description")
    uploaded_job = st.file_uploader("Upload Job Description (.txt)", type=["txt"])
    
    if uploaded_job is not None:
        try:
            st.session_state.raw_job_text = uploaded_job.read().decode("utf-8")
        except Exception as e:
            st.error(f"Error reading job description: {e}")
            
    job_input = st.text_area(
        "Edit Job Description Content:",
        value=st.session_state.raw_job_text,
        height=200,
        placeholder="Paste target job specification details here..."
    )

# ----------------- PIPELINE EXECUTION -----------------
st.markdown("<div style='margin: 1.5rem 0;'>", unsafe_allow_html=True)
run_pipeline = st.button("🚀 Optimize Job Application")
st.markdown("</div>", unsafe_allow_html=True)

if run_pipeline:
    if not resume_input.strip() or not job_input.strip():
        st.warning("⚠️ Both Resume and Job Description inputs are required to run optimization.")
    else:
        # Initialize OrchestratorAgent
        orchestrator = OrchestratorAgent(model_name=model_select)
        
        # Streamlit workflow execution progress indicator
        with st.status("Executing Multi-Agent Optimization Loop...", expanded=True) as status:
            st.write("🔒 1. Sanitizing PII parameters locally...")
            time.sleep(0.3)
            
            st.write("🛡️ 2. Running SecurityGuardAgent prompt scan...")
            time.sleep(0.4)
            
            st.write("📄 3. Executing ResumeAnalysisAgent structures parsing...")
            time.sleep(0.4)
            
            st.write("💼 4. Executing JobAnalysisAgent criteria parsing...")
            time.sleep(0.4)
            
            st.write("📊 5. Calculating ATSScoringAgent compatibility index...")
            time.sleep(0.3)
            
            st.write("🔌 6. Triggering MarketIntelligenceAgent MCP data query...")
            time.sleep(0.4)
            
            st.write("🔍 7. Running CareerGapAgent delta matching...")
            time.sleep(0.3)
            
            st.write("🗺️ 8. Synthesizing CareerRoadmapAgent 4-week milestones...")
            time.sleep(0.3)
            
            st.write("✉️ 9. Compiling CoverLetterAgent draft models...")
            time.sleep(0.3)
            
            st.write("🎓 10. Synthesizing InterviewPrepAgent mock Q&A...")
            time.sleep(0.3)
            
            # Execute Pipeline
            output: OrchestratorWorkflowOutput = orchestrator.run_optimization(resume_input, job_input)
            st.session_state.pipeline_output = output
            
            if output.status == "success":
                status.update(label="Workflow Completed Successfully!", state="complete", expanded=False)
                st.success("✅ Application successfully optimized.")
            elif output.status == "security_halt":
                status.update(label="Workflow Halted due to Security Safeguards!", state="error", expanded=False)
                st.error("🚨 Security Alert: Potential Injection Attack or malicious pattern intercepted.")
            else:
                status.update(label="Workflow Failed!", state="error", expanded=False)
                st.error(f"❌ Error: {output.error_message}")

# ----------------- RENDER OUTPUTS -----------------
output: Optional[OrchestratorWorkflowOutput] = st.session_state.pipeline_output

if output is not None:
    st.divider()
    st.markdown("## 📊 Agentic Insights & Deliverables")
    
    # Check Halt State
    if output.status == "security_halt":
        st.markdown("""
        <div class="metric-card" style="border: 2px solid #EF4444; background: rgba(239, 68, 68, 0.05);">
            <h3 style="color:#EF4444; margin-top:0;">🛡️ Security Safeguard Active</h3>
            <p>The SecurityGuardAgent flagged this input as unsafe. LLM analysis was terminated to prevent jailbreaks.</p>
        </div>
        """, unsafe_allow_html=True)
        st.subheader("Security Details:")
        st.json(output.security_scan.model_dump())
        
    elif output.status == "success":
        # Tabs layout corresponding to all agents
        tabs = st.tabs([
            "🛡️ Security Guard",
            "📊 Profiles Analysis",
            "📈 ATS Score Dashboard",
            "🔌 Market Intelligence",
            "🔍 Career Gap",
            "🗺️ Career Roadmap",
            "✉️ Cover Letter",
            "🎓 Interview Prep",
            "🔍 Execution Trace"
        ])
        
        # 1. Security Scan Results
        with tabs[0]:
            st.markdown("### 🛡️ Security Guard Check")
            col_sec_1, col_sec_2 = st.columns([1, 2])
            with col_sec_1:
                st.metric("Safe Status", "PASS" if output.security_scan.safe else "FAIL")
                st.metric("Scanned Risk Tier", output.security_scan.risk_level)
            with col_sec_2:
                st.markdown("**Detected Risks:**")
                if not output.security_scan.detected_issues:
                    st.write("🟢 No security issues or injection markers detected in inputs.")
                else:
                    for issue in output.security_scan.detected_issues:
                        st.write(f"🔴 {issue}")
            st.divider()
            st.write(f"**Local PII Redaction Mapping Count:** `{output.redaction_mappings_count}` parameters scrubbed.")

        # 2. Profiles Analysis (Resume + Job Analysis Results)
        with tabs[1]:
            col_prof_1, col_prof_2 = st.columns([1, 1])
            with col_prof_1:
                st.markdown("### 📄 Resume Analysis Profile")
                st.markdown("**Education:**")
                for edu in output.resume_analysis.education:
                    st.write(f"- **{edu.degree} in {edu.major}**, *{edu.institution}* (Grad: {edu.graduation_year})")
                
                st.markdown("**Skills Listed:**")
                st.write(", ".join([f"`{s}`" for s in output.resume_analysis.skills]))
                
                st.markdown("**Projects Highlighted:**")
                for proj in output.resume_analysis.projects:
                    st.write(f"- **{proj.title}**: {proj.description} *(Tech: {', '.join(proj.technologies)})*")
                
                st.markdown("**Work Experience:**")
                for exp in output.resume_analysis.experience:
                    st.write(f"- **{exp.role}** at *{exp.company}* ({exp.duration})")
                    for desc in exp.description:
                        st.write(f"  - {desc}")
            with col_prof_2:
                st.markdown("### 💼 Job Analysis Profile")
                st.markdown(f"**Target Role:** `{output.job_analysis.job_title}`")
                st.markdown(f"**Experience Level Target:** `{output.job_analysis.experience_level}`")
                
                st.markdown("**Hard Skills Required:**")
                st.write(", ".join([f"`{s}`" for s in output.job_analysis.hard_skills]))
                
                st.markdown("**Soft Skills Required:**")
                st.write(", ".join([f"`{s}`" for s in output.job_analysis.soft_skills]))
                
                st.markdown("**Main Responsibilities:**")
                for resp in output.job_analysis.responsibilities:
                    st.write(f"- {resp}")

        # 3. ATS Score Dashboard
        with tabs[2]:
            st.markdown("### 📊 ATS Performance Metrics")
            col_ats_1, col_ats_2 = st.columns([1, 1.5])
            
            with col_ats_1:
                st.markdown(f"""
                <div class="metric-card">
                    <span style="font-size: 0.9rem; color: #a19bb8; uppercase; letter-spacing: 1.5px;">ATS COMPATIBILITY RATING</span>
                    <h2 style="font-size: 3.5rem; color: #00FFCC; margin: 0.2rem 0;">{output.ats_scoring.ats_score}%</h2>
                </div>
                """, unsafe_allow_html=True)
                
                st.progress(output.ats_scoring.ats_score / 100.0)
            
            with col_ats_2:
                st.markdown("**Keywords Statistics:**")
                # Pandas bar chart comparing keyword counts
                kw_data = pd.DataFrame({
                    "Count": [len(output.ats_scoring.matched_keywords), len(output.ats_scoring.missing_keywords)]
                }, index=["Matched Keywords", "Missing Keywords"])
                st.bar_chart(kw_data)
                
            st.markdown("### 📋 Recommendations & Actions")
            for rec in output.ats_scoring.recommendations:
                st.write(f"- [ ] {rec}")

        # 4. Market Intelligence Dashboard
        with tabs[3]:
            st.markdown("### 🔌 Market Intelligence")
            col_mkt_1, col_mkt_2 = st.columns([1, 1])
            with col_mkt_1:
                st.metric("Salary Benchmark Range", output.market_intelligence.salary_range)
                st.markdown("**Trending Industry Skills:**")
                st.write(", ".join([f"`{s}`" for s in output.market_intelligence.trending_skills]))
            with col_mkt_2:
                st.markdown("**Recommended Certifications:**")
                for cert in output.market_intelligence.recommended_certifications:
                    st.write(f"🏆 {cert}")

        # 5. Career Gap Dashboard
        with tabs[4]:
            st.markdown("### 🔍 Gap Delta Analysis")
            col_gap_1, col_gap_2 = st.columns([1, 2])
            with col_gap_1:
                st.metric("Gap Severity Tier", output.career_gap.gap_severity)
            with col_gap_2:
                st.markdown(f"**Executive Gap Summary:**\n*{output.career_gap.summary}*")
                
            st.divider()
            col_gap_3, col_gap_4 = st.columns([1, 1])
            with col_gap_3:
                st.markdown("**Missing Required Skills:**")
                for skill in output.career_gap.missing_skills:
                    st.write(f"❌ {skill}")
            with col_gap_4:
                st.markdown("**Deficient Experience/Knowledge Domains:**")
                for exp in output.career_gap.missing_experience_areas:
                    st.write(f"📉 {exp}")

        # 6. Career Roadmap Dashboard
        with tabs[5]:
            st.markdown("### 🗺️ Tailored 4-Week Study Roadmap")
            st.write(f"**Strategy Focus:** *{output.career_roadmap.overall_strategy}*")
            st.divider()
            
            # Interactive week checklist rendering
            for week_plan in output.career_roadmap.roadmap:
                with st.expander(f"📅 Week {week_plan.week}: {week_plan.focus}", expanded=True):
                    col_wk_1, col_wk_2 = st.columns([1.5, 1])
                    with col_wk_1:
                        st.markdown("**Weekly Checklist Items:**")
                        for idx, item in enumerate(week_plan.action_items):
                            st.checkbox(item, key=f"wk_{week_plan.week}_chk_{idx}")
                    with col_wk_2:
                        st.markdown("**Suggested Materials / Projects:**")
                        for res in week_plan.resources_or_projects:
                            st.write(f"📖 {res}")
            
            # Download Roadmap
            roadmap_md = f"# Career Roadmap: {output.job_analysis.job_title}\n\n## Strategy\n{output.career_roadmap.overall_strategy}\n\n"
            for w in output.career_roadmap.roadmap:
                roadmap_md += f"### Week {w.week}: {w.focus}\n"
                for item in w.action_items:
                    roadmap_md += f"- [ ] {item}\n"
                roadmap_md += "\n"
            st.download_button(
                label="📥 Download Study Roadmap (.md)",
                data=roadmap_md,
                file_name=f"roadmap_{output.session_id}.md",
                mime="text/markdown"
            )

        # 7. Cover Letter Generator
        with tabs[6]:
            st.markdown("### ✉️ Cover Letter Draft")
            st.text_area(
                "Tailored Cover Letter Output:",
                value=output.cover_letter.cover_letter_draft,
                height=300
            )
            st.markdown("**Key Qualifications Addressed:**")
            st.write(", ".join([f"`{h}`" for h in output.cover_letter.key_highlights_addressed]))
            
            # Download Cover Letter
            st.download_button(
                label="📥 Download Cover Letter (.txt)",
                data=output.cover_letter.cover_letter_draft,
                file_name=f"cover_letter_{output.session_id}.txt",
                mime="text/plain"
            )

        # 8. Interview Preparation Panel
        with tabs[7]:
            st.markdown("### 🎓 Target Interview Prep Questions & Rubrics")
            
            interview_md = f"# Mock Interview Prep: {output.job_analysis.job_title}\n\n"
            for q in output.interview_prep.questions:
                with st.container(border=True):
                    st.markdown(f"**Q{q.id}. [{q.type}] {q.question}**")
                    st.caption(f"Interviewer Intent: *{q.intent}*")
                    st.write("**Evaluation Rubrics:**")
                    for rubric in q.key_evaluation_rubric:
                        st.write(f"- `{rubric}`")
                    st.write(f"💡 *Answer Tip:* {q.sample_answer_tip}")
                
                # Append markdown
                interview_md += f"### Q{q.id}. [{q.type}] {q.question}\n"
                interview_md += f"- **Intent**: {q.intent}\n"
                interview_md += f"- **Rubrics**: {', '.join(q.key_evaluation_rubric)}\n"
                interview_md += f"- **Tip**: {q.sample_answer_tip}\n\n"
                
            st.divider()
            # Download Interview Q&A
            st.download_button(
                label="📥 Download Interview Prep Guide (.md)",
                data=interview_md,
                file_name=f"interview_prep_{output.session_id}.md",
                mime="text/markdown"
            )

        # 9. Workflow Execution Trace Viewer
        with tabs[8] if len(tabs) > 8 else st.container():
            # Check if execution trace viewer tab is present, otherwise render at bottom
            st.markdown("### 🔍 Workflow Execution Trace Log")
            st.write("This log displays the JSON payload dumped inside `artifacts/traces/` on run completion.")
            
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            trace_path = os.path.join(base_dir, "artifacts", "traces", f"trace_{output.session_id}.json")
            if os.path.exists(trace_path):
                try:
                    with open(trace_path, "r", encoding="utf-8") as f:
                        trace_json = json.load(f)
                    st.json(trace_json)
                except Exception as e:
                    st.error(f"Error reading trace: {e}")
            else:
                st.write("No execution trace logs located for this session.")
        
        # 10. Full Report Downloader
        st.divider()
        st.markdown("### 📥 Download Compilation Report")
        full_report_md = (
            f"# Career Copilot Optimization Report\n"
            f"- Session ID: {output.session_id}\n\n"
            f"## 1. ATS Matching Profile\n"
            f"- **ATS Score**: {output.ats_scoring.ats_score}%\n"
            f"- **Matched Keywords**: {', '.join(output.ats_scoring.matched_keywords)}\n"
            f"- **Missing Keywords**: {', '.join(output.ats_scoring.missing_keywords)}\n\n"
            f"## 2. Gaps Analysis Summary\n"
            f"{output.career_gap.summary}\n\n"
            f"## 3. 4-Week Career Sprint Roadmap\n"
            f"{roadmap_md}\n\n"
            f"## 4. Tailored Cover Letter\n"
            f"```text\n{output.cover_letter.cover_letter_draft}\n```\n\n"
            f"## 5. Mock Interview Rubrics\n"
            f"{interview_md}\n"
        )
        st.download_button(
            label="📥 Download Full Optimization Report (.md)",
            data=full_report_md,
            file_name=f"career_report_{output.session_id}.md",
            mime="text/markdown"
        )
