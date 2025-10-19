# -*- coding: utf-8 -*-

# 1. 导入库
# 导入 streamlit 库，并给它起一个更简单的别名 st，这是惯例
import streamlit as st

# --- 2. 页面基本配置 ---
# 这个函数需要在 st 其他命令（如 st.title）之前调用
# page_title: 显示在浏览器标签页上的标题
# page_icon: 浏览器标签页上的图标，可以使用 emoji 或图片链接
st.set_page_config(
    page_title="我的AI助手项目",
    page_icon=":robot_face:"
)

# --- 3. 应用主体内容 ---

# 3.1 显示主标题
# 使用 st.title() 在页面的最顶部创建一个醒目的主标题
st.title("智能问答助手")
st.markdown("---")  # 添加一条分隔线，让页面更美观

# 3.2 显示副标题或描述
# 使用 st.header() 创建一个二级标题
st.header("关于此应用")
# 使用 st.write() 写入一段描述性文字
st.write("这是一个基于 Streamlit 框架构建的原型应用。您可以在这里向我提出任何问题，我将会尽力为您提供答案。")

# 3.3 创建交互式元素
# 使用 st.text_input() 创建一个文本输入框，让用户可以输入内容
# 用户输入的内容会存储在 user_input 这个变量里
user_input = st.text_input(
    "请在此输入您的问题：",  # 输入框上方的提示文字
    placeholder="例如：北京的首都是哪里？"  # 当输入框为空时显示的灰色提示文字
)

# 使用 st.button() 创建一个按钮
# 当用户点击这个按钮时，下面的 if 条件就会成立
if st.button("发送问题"):

    # 3.4.1 判断用户是否输入了内容
    if user_input:  # 如果 user_input 不是空的字符串
        # 使用 st.success() 显示一个绿色的成功框
        st.success("您的问题已收到！")

        # 为了清晰，我们把用户的问题也显示出来
        # 使用 st.subheader() 创建三级标题
        st.subheader("您的问题：")
        st.write(user_input)

        # 3.4.2 模拟 AI 的回答（重要！）
        # --- 在这个 "代码块" 的位置，您将来需要替换成真实的AI模型调用逻辑 ---
        # 例如，调用 OpenAI、本地 LLM 等。
        # 目前我们用一个模拟的字符串来代替。

        # 根据用户问题中的关键词，给出一个简单的模拟回答
        if "北京" in user_input:
            ai_response = "北京的“首都是哪里”这个问题很有趣！实际上，北京本身就是中华人民共和国的首都。它是中国的政治、文化和国际交往中心。"
        elif "天气" in user_input:
            ai_response = "对不起，我目前无法获取实时天气数据。建议您查询天气预报网站或App来获取最新的天气信息。"
        else:
            ai_response = "感谢您的问题！我是一个模拟的AI助手，这是一个预设的、通用回答。在实际应用中，这里的答案将由强大的语言模型生成。"

        # 显示 AI 的回答
        st.subheader("我的回答：")
        st.write(ai_response)

    else:  # if user_input 为空
        # 使用 st.warning() 显示一个黄色的警告框
        st.warning("⚠️ 请先在上方输入框中输入您的问题哦！")

# 在页面底部添加一些说明
st.markdown("---")
st.markdown("*此应用为演示版本，AI回答为模拟生成。*")


