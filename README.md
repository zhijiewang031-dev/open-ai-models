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
