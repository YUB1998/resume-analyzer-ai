#!/usr/bin/env python3
"""
简历分析智能体
基于OpenAI API的简历智能分析助手
"""
import streamlit as st
from openai import OpenAI
import PyPDF2
import io
import traceback

API_BASE_URL = "https://api.siliconflow.cn/v1"
TARGET_POSITIONS = ["前端开发","后端开发","全栈开发","数据分析师","数据科学家","产品经理","项目经理","UI/UX","U3D数字孪生开发工程师","牙科医生"]

def extract_file_content(uploaded_file):
    """
    从上传的文件中提取文本内容
    """
    try:
        if uploaded_file.type == "text/plain":
            # 处理txt文件
            content = str(uploaded_file.read(), "utf-8")
            return content
        elif uploaded_file.type == "application/pdf":
            # 处理PDF文件
            pdf_reader = PyPDF2.PdfReader(io.BytesIO(uploaded_file.read()))
            content = ""
            for page in pdf_reader.pages:
                content += page.extract_text()
            return content
        elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
            # DOCX文件处理提示
            return "DOCX文件解析功能暂未实现，请将简历内容复制到文本框中"
        else:
            return "不支持的文件类型"
    except Exception as e:
        error_msg = f"文件处理错误: {str(e)}"
        return error_msg

def get_resume_content(uploaded_file, resume_text):
    """
    获取简历内容
    """
    if uploaded_file is not None:
        return extract_file_content(uploaded_file)
    elif resume_text:
        return resume_text
    else:
        return "未上传文件或输入文本"

def analyze_resume_with_ai(resume_content, target_position, api_key):
    """
    使用AI分析简历
    """
    if not resume_content or not resume_content.strip():
        return "简历内容为空，请提供有效的简历内容"
    
    try:
        client = OpenAI(api_key=api_key, base_url=API_BASE_URL)
        
        prompt = f"""
        请作为专业的HR和招聘专家，分析以下简历是否适合{target_position}岗位：

        简历内容：
        {resume_content}

        请按照以下格式进行详细分析，并为每个维度打分（满分10分）：

        ## 📊 综合评分
        **总体匹配度：X/10分**

        ## 📋 详细分析

        ### 1. 技能匹配度 (X/10分)
        - 核心技能匹配情况
        - 技术栈符合度
        - 专业技能深度评估

        ### 2. 工作经验相关性 (X/10分)
        - 工作年限适配性
        - 行业经验匹配度
        - 职责经验相关性

        ### 3. 教育背景适配性 (X/10分)
        - 学历要求匹配
        - 专业背景相关性
        - 学习能力体现

        ### 4. 项目经验评估 (X/10分)
        - 项目复杂度和规模
        - 技术应用深度
        - 解决问题能力

        ### 5. 软技能评估 (X/10分)
        - 沟通协作能力
        - 领导力体现
        - 学习成长能力

        ## 💡 改进建议
        1. 具体的技能提升建议
        2. 经验补充方向
        3. 简历优化建议

        ## 🎯 录用建议
        - **推荐程度：** [强烈推荐/推荐/一般/不推荐]
        - **理由：** 详细说明推荐或不推荐的原因
        - **面试重点：** 建议面试时重点关注的方面

        请确保分析客观、专业，评分标准一致。
        """
        
        response = client.chat.completions.create(
            model="deepseek-ai/DeepSeek-V3",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=2000,
            temperature=0.7
        )
        
        return response.choices[0].message.content
    except Exception as e:
        return f"AI分析过程中出现错误: {str(e)}"

def handle_analyze_click(uploaded_file, resume_text, target_position, api_key):
    """
    处理分析按钮点击事件
    """
    if not api_key or not api_key.strip():
        st.warning("请先输入API密钥")
        return False
        
    content = get_resume_content(uploaded_file, resume_text)
    if not content or content == "未上传文件或输入文本":
        st.warning("请上传简历文件或输入简历文本")
        return False
        
    # 检查是否是错误信息
    if content.startswith("文件处理错误") or content.startswith("不支持的文件类型"):
        st.error(content)
        return False
        
    try:
        with st.spinner("正在分析..."):
            analysis_result = analyze_resume_with_ai(content, target_position, api_key)
            if analysis_result and not analysis_result.startswith("AI分析过程中出现错误"):
                st.session_state.analysis_result = analysis_result
                st.session_state.target_position = target_position
                st.success("分析完成")
                return True
            else:
                st.error("分析失败，请检查API密钥或网络连接")
                return False
    except Exception as e:
        st.error(f"处理过程中出现错误: {str(e)}")
        return False

def main():
    """
    主函数
    """
    st.set_page_config(page_title="简历分析智能体", page_icon="📄", layout="wide")
    
    # 初始化session state
    if 'analysis_result' not in st.session_state:
        st.session_state.analysis_result = None
    if 'target_position' not in st.session_state:
        st.session_state.target_position = None

    with st.sidebar:
        st.markdown("这是一个基于OpenAI API的简历智能分析助手")
        api_key = st.text_input("请输入您的OpenAI API密钥", type="password", placeholder="请输入您的API密钥", help="您可以在硅基流动中申请您的API密钥")
        if api_key:
            st.success("API密钥配置成功")
            st.session_state.api_key = api_key
        else:
            st.warning("请输入您的OpenAI API密钥")

        st.markdown("---")
        st.markdown("关于")
        st.markdown("这是一个基于OpenAI API的简历智能分析助手，用于分析和评估简历是否符合特定岗位的要求。")
        st.markdown("---")
        st.markdown("联系我们")
        st.markdown("如果您有任何问题或建议，请随时联系我们。")
        st.markdown("邮箱：[1019193526@qq.com](mailto:1019193526@qq.com)")
        
        # 微信二维码弹窗
        if st.button("📱 微信联系", help="点击查看微信二维码"):
            with st.expander("微信二维码", expanded=True):
                try:
                    # 尝试显示二维码图片，调整为180px宽度以确保完整显示
                    st.image("微信二维码.jpg", width=180, caption="扫描二维码添加微信")
                    
                    # 居中显示微信号
                    st.markdown(
                        "<div style='text-align: center; font-size: 18px; font-weight: bold; margin: 10px 0;'>"
                        "💬 微信号：Q154634423"
                        "</div>", 
                        unsafe_allow_html=True
                    )
                except:
                    # 如果图片不存在，显示文字提示
                    st.info("请扫描以下微信二维码添加联系：")
                    st.markdown(
                        "<div style='text-align: center; font-size: 18px; font-weight: bold; margin: 10px 0;'>"
                        "💬 微信号：Q154634423"
                        "</div>", 
                        unsafe_allow_html=True
                    )
                
                # 使用HTML确保使用说明完整显示
                st.markdown(
                    """
                    <div style='margin-top: 15px;'>
                        <strong>使用说明：</strong>
                        <ul>
                            <li>使用微信扫描上方二维码</li>
                            <li>或搜索微信号添加好友</li>
                            <li>备注：简历分析咨询</li>
                        </ul>
                    </div>
                    """, 
                    unsafe_allow_html=True
                )
    
    st.title("简历分析智能体")
    st.markdown("请上传您的简历文件或输入简历文本，然后选择目标岗位进行分析。")
    col1,col2 = st.columns([1,1])
    with col1:
        st.markdown("### 上传简历文件或输入简历文本")
        
        # 目标岗位选择 - 支持预设选项和自定义输入
        position_option = st.selectbox(
            "选择目标岗位", 
            TARGET_POSITIONS + ["自定义岗位"], 
            help="选择要应聘的岗位类型，或选择'自定义岗位'输入其他职位"
        )
        
        if position_option == "自定义岗位":
            target_position = st.text_input(
                "请输入目标岗位名称", 
                placeholder="例如：AI工程师、区块链开发工程师等",
                help="请输入您要应聘的具体岗位名称"
            )
            if not target_position:
                st.warning("请输入目标岗位名称")
        else:
            target_position = position_option

        uploaded_file = st.file_uploader("上传简历文件", type=["txt", "pdf", "docx"],help = "支持txt、pdf、docx格式的文件")

        st.markdown("### 输入简历内容")
        resume_text = st.text_area("输入简历内容", height=200, help = "请输入您的简历内容")

        if st.button("分析简历", type="primary", use_container_width=True):
            # 检查自定义岗位是否已输入
            if position_option == "自定义岗位" and (not target_position or not target_position.strip()):
                st.warning("请先输入目标岗位名称")
            else:
                handle_analyze_click(uploaded_file, resume_text, target_position, api_key)
    with col2:
        st.markdown("### 分析结果")
        if st.session_state.get('analysis_result'):
            st.markdown(f"**目标岗位：** {st.session_state.get('target_position','未选择')}")
            with st.container():
                st.markdown(f"**分析结果：** {st.session_state.analysis_result}")

            col_a,col_b = st.columns(2)
            with col_a:
                if st.button("复制分析结果",use_container_width = True):
                    st.info("请手动复制")
            with col_b:
                if st.button("重新分析",use_container_width = True):
                    st.session_state.analysis_result = None
                    st.session_state.target_position = None
                    st.rerun()
        else:
            st.info("AI 智能分析")

if __name__ == "__main__":
    main()
