import gradio as gr
from openai import OpenAI

# ---------- 配置 ----------
API_KEY = "sk-itthqssatlwtezvfgrnzxuzpjvaszeqspqxvopbhpekajynr"  # 请替换为实际密钥
BASE_URL = "https://api.siliconflow.cn/v1"
MODEL = "Pro/zai-org/GLM-4.7"

client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

# ---------- LLM 调用 ----------
def call_llm(prompt: str) -> str:
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": "你是一个有用的学习助手"},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"调用 LLM 出错: {e}"

# ---------- 文本上传处理（修复核心） ----------
def process_uploaded_file(file) -> tuple[str, str]:
    """
    file: Gradio 上传的文件对象（实际是文件路径字符串）
    返回: (整理后的笔记, 学习计划)
    """
    if file is None:
        return "请上传 TXT 文件", ""

    # 修复：通过文件路径读取文本内容（Gradio新版正确方式）
    try:
        with open(file, "r", encoding="utf-8") as f:  # 直接打开文件路径
            content = f.read()
    except UnicodeDecodeError:
        # 兼容不同编码的TXT文件（如GBK）
        with open(file, "r", encoding="gbk") as f:
            content = f.read()
    except Exception as e:
        return f"读取文件出错: {e}", ""

    # 整理笔记
    summarize_prompt = f"请将以下内容整理成清晰简洁的学习笔记:\n\n{content}"
    summarize_result = call_llm(summarize_prompt)

    # 生成学习计划
    plan_prompt = f"请根据整理后的笔记生成一个7天学习计划，每天任务明确可执行:\n\n{summarize_result}"
    plan_result = call_llm(plan_prompt)

    return summarize_result, plan_result

# ---------- Gradio 界面 ----------
with gr.Blocks(title="多 Agent 校园学习助手 MVP") as demo:
    gr.Markdown("输入问题、笔记或上传笔记文件，助手会自动生成整理后的笔记和学习计划")

    with gr.Tab("聊天问答"):
        chat_input = gr.Textbox(label="请输入你的问题或任务")
        chat_output = gr.Textbox(label="助手回答", interactive=False)
        chat_btn = gr.Button("发送")
        chat_btn.click(lambda x: call_llm(x), chat_input, chat_output)

    with gr.Tab("上传笔记自动整理"):
        file_input = gr.File(label="上传 TXT 笔记文件", file_types=[".txt"])
        summarize_output = gr.Textbox(label="整理后的笔记", interactive=False)
        plan_output = gr.Textbox(label="生成的学习计划", interactive=False)
        upload_btn = gr.Button("处理笔记文件")
        upload_btn.click(process_uploaded_file, file_input, [summarize_output, plan_output])

# 可选：添加 share=True 生成公网链接，server_name="0.0.0.0" 允许局域网访问
demo.launch()