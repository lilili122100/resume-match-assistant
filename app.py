import streamlit as st

from llm_client import DEFAULT_MODEL, chat_completion
from prompts import (
    SYSTEM_PROMPT,
    interview_prompt,
    match_prompt,
    optimization_prompt,
    requirements_prompt,
    rewrite_prompt,
)


TEMPERATURES = {
    "requirements": 0.2,
    "match": 0.2,
    "optimization": 0.4,
    "rewrite": 0.4,
    "interview": 0.5,
}


st.set_page_config(
    page_title="AI Resume Match Assistant",
    page_icon="AI",
    layout="wide",
)


def run_llm(task_name: str, prompt: str) -> str:
    with st.spinner(f"正在生成：{task_name}"):
        return chat_completion(
            SYSTEM_PROMPT,
            prompt,
            temperature=TEMPERATURES[task_name],
        )


def require_inputs(resume_text: str, jd_text: str) -> bool:
    if not resume_text.strip() or not jd_text.strip():
        st.warning("请先输入简历文本和岗位 JD。")
        return False
    return True


st.title("AI Resume Match Assistant")
st.caption("简历文本 + 岗位 JD → 匹配分析、优化建议、经历改写、面试准备")

with st.sidebar:
    st.header("模型设置")
    st.write(f"当前模型：`{DEFAULT_MODEL}`")
    st.info("在 `.env` 中设置 `OPENAI_API_KEY`，可选设置 `OPENAI_MODEL` 和 `OPENAI_BASE_URL`。")
    st.divider()
    st.subheader("参数策略")
    st.write("`top_p = 1`，按任务只调整 `temperature`。")
    st.json(TEMPERATURES)

col_resume, col_jd = st.columns(2)

with col_resume:
    resume_text = st.text_area(
        "简历文本",
        height=320,
        placeholder="粘贴你的简历文本，建议去除姓名、手机号、邮箱等隐私信息。",
    )

with col_jd:
    jd_text = st.text_area(
        "岗位 JD",
        height=320,
        placeholder="粘贴目标岗位 JD，包括职责、要求、加分项等。",
    )

tab_analysis, tab_rewrite, tab_interview = st.tabs(
    ["匹配报告", "经历改写", "面试准备"]
)

with tab_analysis:
    st.subheader("一键生成匹配报告")
    generate_report = st.button("生成完整分析", type="primary", use_container_width=True)

    if generate_report and require_inputs(resume_text, jd_text):
        try:
            requirements = run_llm("requirements", requirements_prompt(jd_text))
            match = run_llm("match", match_prompt(resume_text, jd_text))
            optimization = run_llm(
                "optimization", optimization_prompt(resume_text, jd_text)
            )

            st.session_state["requirements"] = requirements
            st.session_state["match"] = match
            st.session_state["optimization"] = optimization
        except Exception as exc:
            st.error(f"生成失败：{exc}")

    if "requirements" in st.session_state:
        st.markdown(st.session_state["requirements"])
    if "match" in st.session_state:
        st.markdown(st.session_state["match"])
    if "optimization" in st.session_state:
        st.markdown(st.session_state["optimization"])

with tab_rewrite:
    st.subheader("按目标岗位改写一段简历经历")
    experience_text = st.text_area(
        "原始经历",
        height=220,
        placeholder="粘贴一段项目经历、实习经历或工作经历。",
    )
    if st.button("生成改写版本", use_container_width=True):
        if not jd_text.strip():
            st.warning("请先输入岗位 JD。")
        elif not experience_text.strip():
            st.warning("请先输入需要改写的经历。")
        else:
            try:
                rewritten = run_llm("rewrite", rewrite_prompt(experience_text, jd_text))
                st.session_state["rewritten"] = rewritten
            except Exception as exc:
                st.error(f"生成失败：{exc}")

    if "rewritten" in st.session_state:
        st.markdown(st.session_state["rewritten"])

with tab_interview:
    st.subheader("生成面试准备清单")
    if st.button("生成面试问题", use_container_width=True):
        if require_inputs(resume_text, jd_text):
            try:
                interview = run_llm("interview", interview_prompt(resume_text, jd_text))
                st.session_state["interview"] = interview
            except Exception as exc:
                st.error(f"生成失败：{exc}")

    if "interview" in st.session_state:
        st.markdown(st.session_state["interview"])
