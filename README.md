# Open AI Models · 本地 AI 工具箱

在 Mac 或 Linux 上使用 CPU 跑三个小模型。首次运行只下载选中的模型到 Hugging Face 缓存。输入在本机处理。

| 命令 | 官方模型 | 用途 | 模型卡许可 |
| --- | --- | --- | --- |
| chat | [Qwen2.5 0.5B Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) | 中英文问答 | Apache 2.0 |
| match | [BGE Small ZH v1.5](https://huggingface.co/BAAI/bge-small-zh-v1.5) | 比较两句话的语义相似度 | MIT |
| speech | [Whisper Tiny](https://huggingface.co/openai/whisper-tiny) | 多语言语音转写 | Apache 2.0 |

## 快速运行

使用 Python 3.11，在项目目录执行。语音示例需要自备 16 kHz、最长 30 秒的 WAV 文件。

```sh
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python models.py chat "用一句话解释光合作用"
python models.py match "今天下雨了" "外面正在下雨"
python models.py speech sample.wav
```

相似度越接近 1，模型认为两句话越相近。该数值不能当作正确率。

## 维护

首次推送脚本到 main 及每周一 14:23 UTC，GitHub Actions 检查官方模型 ID、许可标签和 safetensors 文件名。全部通过后，有变化才更新 revisions.json。检查失败时在 Actions 中查看日志，旧版本保留。可在 Actions 手动运行或在本地执行 `python3 models.py refresh`。

运行示例优先读取 revisions.json。尚未生成时，在线检查所选模型并使用本次查询到的版本。每周检查仅验证元数据，不评估模型效果。若要回退版本，可恢复此前的 revisions.json 并暂停自动更新。权重由原作者托管，使用和再分发请遵守各模型的许可。

<!-- auto-catalog -->
## 扩展模型目录 · 29 款

每周一从指定发布者中筛选近 14 天在 Hugging Face 建库的模型，按点赞数和下载量排序，每周最多新增 5 款，缺少合格模型时跳过。建库日期可能早于实际发布日期。

仅收录公开、无需申请、含 Safetensors 且标注 MIT、Apache 2.0、BSD 2/3 条款或 ISC 的模型。许可取自模型卡，请核对原始条款及基础模型限制。此目录记录收录时的版本，不执行上游代码，也不代表已测试。点击模型名查看官方用法，前三个命令仅用于上方示例。

[版本与元数据](catalog.json) · [筛选规则和发布者](catalog.py) · [每周运行记录](https://github.com/zhijiewang031-dev/open-ai-models/actions/workflows/discover.yml)

### 每周新收录

| 模型 | 用途 | 许可 | 建库日期 | 收录日期 |
|---|---|---|---|---|
| [tencent/Qwen4-35B-A3B-DSpine2-b8](https://huggingface.co/tencent/Qwen4-35B-A3B-DSpine2-b8) | 文本生成 | apache-2.0 | 2026-12-17 | 2026-12-21 |
| [nvidia/Qwen4-35B-A3B-NVFP4](https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4) | 文本生成 | apache-2.0 | 2026-12-14 | 2026-12-21 |
| [ibm-granite/granite-switch-4.2-preview](https://huggingface.co/ibm-granite/granite-switch-4.2-preview) | 文本生成 | apache-2.0 | 2026-12-14 | 2026-12-21 |
| [allenai/molmoweb2_2B](https://huggingface.co/allenai/molmoweb2_2B) | 图文问答 | apache-2.0 | 2026-12-12 | 2026-12-21 |
| [tencent/WePocketModel1.0-2B-MLX-4bit](https://huggingface.co/tencent/WePocketModel1.0-2B-MLX-4bit) | 图文问答 | apache-2.0 | 2026-12-09 | 2026-12-21 |
| [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | 图文问答 | mit | 2026-12-12 | 2026-12-17 |
| [CohereLabs/cohere-transcribe-2.0-nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) | 语音转写 | apache-2.0 | 2026-12-04 | 2026-12-17 |
| [CohereLabs/cohere-transcribe-2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0) | 语音转写 | apache-2.0 | 2026-12-04 | 2026-12-17 |
| [Qwen/Qwen4-35B-A3B-FP8](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8) | 图文问答 | apache-2.0 | 2026-12-03 | 2026-12-17 |
| [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | 图文问答 | apache-2.0 | 2026-12-03 | 2026-12-17 |

### 精选模型

| 模型 | 用途 | 许可 | 建库日期 | 收录日期 |
|---|---|---|---|---|
| [Qwen/Qwen3-Embedding-0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) | 向量提取 | apache-2.0 | 2025-06-03 | 2026-12-17 |
| [Qwen/Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B) | 文本生成 | apache-2.0 | 2025-04-27 | 2026-12-17 |
| [Qwen/Qwen3-1.7B](https://huggingface.co/Qwen/Qwen3-1.7B) | 文本生成 | apache-2.0 | 2025-04-27 | 2026-12-17 |
| [Qwen/Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B) | 文本生成 | apache-2.0 | 2025-04-27 | 2026-12-17 |
| [deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B) | 文本生成 | mit | 2025-01-20 | 2026-12-17 |
| [HuggingFaceTB/SmolLM2-360M-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct) | 文本生成 | apache-2.0 | 2024-10-31 | 2026-12-17 |
| [HuggingFaceTB/SmolLM2-1.7B-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct) | 文本生成 | apache-2.0 | 2024-10-31 | 2026-12-17 |
| [openai/whisper-large-v3-turbo](https://huggingface.co/openai/whisper-large-v3-turbo) | 语音转写 | mit | 2024-10-01 | 2026-12-17 |
| [Qwen/Qwen2.5-Coder-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct) | 文本生成 | apache-2.0 | 2024-09-18 | 2026-12-17 |
| [Qwen/Qwen2.5-Math-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct) | 文本生成 | apache-2.0 | 2024-09-16 | 2026-12-17 |
| [microsoft/Phi-3-mini-4k-instruct](https://huggingface.co/microsoft/Phi-3-mini-4k-instruct) | 文本生成 | mit | 2024-04-22 | 2026-12-17 |
| [BAAI/bge-reranker-v2-m3](https://huggingface.co/BAAI/bge-reranker-v2-m3) | 文本分类 | apache-2.0 | 2024-03-15 | 2026-12-17 |
| [BAAI/bge-small-en-v1.5](https://huggingface.co/BAAI/bge-small-en-v1.5) | 向量提取 | mit | 2023-09-12 | 2026-12-17 |
| [openai/whisper-small](https://huggingface.co/openai/whisper-small) | 语音转写 | apache-2.0 | 2022-09-26 | 2026-12-17 |
| [openai/whisper-base](https://huggingface.co/openai/whisper-base) | 语音转写 | apache-2.0 | 2022-09-26 | 2026-12-17 |
| [sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2](https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2) | 语义匹配 | apache-2.0 | 2022-03-02 | 2026-12-17 |
| [sentence-transformers/all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) | 语义匹配 | apache-2.0 | 2022-03-02 | 2026-12-17 |
| [google/vit-base-patch16-224](https://huggingface.co/google/vit-base-patch16-224) | 图像分类 | apache-2.0 | 2022-03-02 | 2026-12-17 |
| [facebook/detr-resnet-50](https://huggingface.co/facebook/detr-resnet-50) | 目标检测 | apache-2.0 | 2022-03-02 | 2026-12-17 |

