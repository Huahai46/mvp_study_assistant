# 多Agent 校园学习助手 项目
基于大模型 + 多Agent调度 + Gradio WebUI 的一站式校园学习助手，实现**智能答疑、笔记自动整理、七日学习计划生成、学习资源推荐**，支持TXT笔记上传解析，开箱即用。

## 一、项目痛点 & 解决价值
### 现存痛点
1. 课堂/自学笔记零散杂乱，手动整理耗时费力；
2. 无个性化学习规划，不会合理分配学习时间；
3. 遇到知识点疑问只能手动搜资料，答疑效率低；
4. 学习工具分散，问答/整理/做计划需要切换多个平台。

### 项目亮点
- 多Agent分工协作：答疑Agent、笔记整理Agent、学习计划Agent、资源推荐Agent；
- 支持TXT文件上传，自动梳理笔记 + 生成专属7天学习计划；
- 基于Gradio搭建网页交互界面，无需前端基础，浏览器直接使用；
- 统一封装大模型调用接口，兼容SiliconFlow/OpenAI类接口，调用稳定易配置。

## 二、整体架构流程图
```
用户输入 / 上传TXT笔记
        ↓
 关键词意图识别调度
        ↓
┌─────┬─────┬─────┬─────┐
│答疑Agent│笔记整理Agent│学习计划Agent│资源推荐Agent│
└─────┴─────┴─────┴─────┘
        ↓
    CustomLLM 统一调用
        ↓
   大模型API云端服务
        ↓
    返回结构化结果
        ↓
  Gradio Web界面展示输出
```

## 三、环境部署 & 运行教程
### 1. 前置依赖
- Python 3.10 / 3.12
- Anaconda / Miniconda

### 2. 创建并激活虚拟环境
打开CMD，切换到项目根目录：
```bash
# 进入项目文件夹
cd /d E:\IT\RAG\writing_by_myself\mvp_study_assistant

# 创建虚拟环境
conda create -n mvp_study_assistant python=3.12

# 激活虚拟环境
conda activate mvp_study_assistant
```

### 3. 安装依赖
```bash
pip install gradio
# 如有requirements.txt可执行
pip install -r requirements.txt
```

### 4. 运行项目
**Windows 务必用 python，不要用 python3**
```bash
python app.py
```
运行成功后终端会输出本地访问链接，浏览器打开即可使用。

## 四、核心功能模块
1. **智能问答Tab**
   输入学科知识点、作业疑问，自动匹配答疑Agent，大模型精准解答。

2. **笔记整理&学习计划Tab**
   - 上传课堂/自学TXT笔记；
   - 自动梳理精简结构化笔记；
   - 基于笔记知识点，自动生成7天循序渐进学习计划。

3. **多Agent调度核心**
   通过关键词规则自动分发任务给对应子Agent，模拟智能分工协作，无需手动选择功能。

4. **LLM统一封装层**
   封装CustomLLM类，统一管理API请求、接口兼容、异常处理，避免网络及接口调用冗余代码。

## 五、目录结构参考
```
mvp_study_assistant/
├── app.py               # 项目入口 + Gradio前端界面
├── llm_providers.py     # LLM封装调用模块
├── agent_task.py        # 多Agent调度逻辑
├── requirements.txt     # 依赖清单
└── README.md            # 项目说明文档
```

## 六、常见问题
1. 报 `ModuleNotFoundError: No module named 'gradio'`
   - 必须先 `conda activate mvp_study_assistant` 进入环境再运行；
   - Windows 用 `python app.py`，**禁止用 python3**。

2. 大模型调用失败
   - 检查接口密钥、接口地址是否配置正确；
   - 检查网络是否可访问大模型接口服务。
