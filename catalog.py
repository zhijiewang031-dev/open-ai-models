"""Build a metadata-only model directory from public Hugging Face records."""
import json
import re
import time
from datetime import datetime, timezone, timedelta
from pathlib import Path
from urllib.request import urlopen

SEEDS = '''Qwen/Qwen3-0.6B Qwen/Qwen3-1.7B Qwen/Qwen3-4B
Qwen/Qwen2.5-Coder-1.5B-Instruct Qwen/Qwen2.5-Math-1.5B-Instruct
Qwen/Qwen3-Embedding-0.6B Qwen/Qwen2.5-VL-3B-Instruct
BAAI/bge-m3 BAAI/bge-reranker-v2-m3 BAAI/bge-small-en-v1.5
sentence-transformers/all-MiniLM-L6-v2 sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
openai/whisper-base openai/whisper-small openai/whisper-large-v3-turbo
openai/clip-vit-base-patch32 microsoft/Phi-3-mini-4k-instruct
mistralai/Mistral-7B-Instruct-v0.3 google/vit-base-patch16-224
facebook/detr-resnet-50 deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
HuggingFaceTB/SmolLM2-360M-Instruct HuggingFaceTB/SmolLM2-1.7B-Instruct'''.split()
AUTHORS = sorted({m.split('/')[0] for m in SEEDS} | set('allenai ibm-granite nvidia zai-org moonshotai MiniMaxAI ai21labs LiquidAI Lightricks stabilityai black-forest-labs tencent Tencent-Hunyuan Alibaba-NLP jinaai CohereLabs HuggingFaceM4 facebookresearch PaddlePaddle FunAudioLLM'.split()))
LICENSES = {'apache-2.0', 'mit', 'bsd-2-clause', 'bsd-3-clause', 'isc'}
TASKS = dict(zip('text-generation feature-extraction sentence-similarity text-ranking text-classification automatic-speech-recognition image-to-text image-text-to-text text-to-image image-classification object-detection zero-shot-image-classification text-to-speech image-to-image text-to-video audio-classification image-segmentation token-classification translation any-to-any visual-question-answering'.split(), '文本生成 向量提取 语义匹配 文本排序 文本分类 语音转写 图片描述 图文问答 文生图 图像分类 目标检测 图文匹配 语音合成 图像处理 视频生成 音频分类 图像分割 词元分类 翻译 多模态 视觉问答'.split()))
NOW = datetime.now(timezone.utc)
DB = Path('catalog.json')
records = json.loads(DB.read_text()) if DB.exists() else {}
known = set(records) | set(json.loads(Path('revisions.json').read_text()))


def fetch(path):
    for attempt in range(2):
        try:
            with urlopen('https://huggingface.co/api/models' + path, timeout=12) as r:
                return json.load(r)
        except (OSError, ValueError) as ex:
            if attempt:
                print('Unavailable', path, type(ex).__name__)
                return None
            time.sleep(1)


def recent(d):
    try:
        created = datetime.fromisoformat(d['createdAt'].replace('Z', '+00:00'))
        return timedelta(0) <= NOW - created <= timedelta(days=14)
    except (KeyError, ValueError, TypeError, AttributeError):
        return False


def add(repo, seed=False):
    if repo in known or not re.fullmatch(r'[A-Za-z0-9_-]+/[A-Za-z0-9][A-Za-z0-9._-]{0,95}', repo):
        return False
    d = fetch('/' + repo)
    if not d or d.get('id') != repo or d.get('private') or d.get('gated') or d.get('disabled'):
        return False
    lic = (d.get('cardData') or {}).get('license')
    sha = d.get('sha', '')
    task = d.get('pipeline_tag')
    if not isinstance(lic, str) or lic not in LICENSES or task not in TASKS:
        return False
    if not re.fullmatch('[0-9a-f]{40}', sha) or not any(f['rfilename'].endswith('.safetensors') for f in d.get('siblings', [])):
        return False
    if not seed and not recent(d):
        return False
    created = d.get('createdAt', '')[:10]
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', created):
        return False
    records[repo] = dict(task=task, license=lic, revision=sha, created=created, added=NOW.date().isoformat(), source='seed' if seed else 'weekly')
    known.add(repo)
    print('Added', repo, task, lic)
    return True


for repo in SEEDS:
    add(repo, True)

pool = []
responded = 0
for author in AUTHORS:
    batch = fetch(f'?author={author}&sort=createdAt&direction=-1&limit=50')
    if not isinstance(batch, list):
        continue
    responded += 1
    for item in batch:
        repo = item.get('id', '')
        if repo.startswith(author + '/') and repo not in known and recent(item) and not item.get('gated'):
            if any('license:' + lic in item.get('tags', []) for lic in LICENSES):
                pool.append((item.get('likes', 0), item.get('downloads', 0), repo))
if responded < len(AUTHORS) // 2 or not records:
    raise RuntimeError('Too few upstream responses. Keeping the previous catalog.')
week = NOW.strftime('%G-%V')
count = sum(v['source'] == 'weekly' and datetime.fromisoformat(v['added']).strftime('%G-%V') == week for v in records.values())
per_author = {}
for _, _, repo in sorted(pool, reverse=True)[:60]:
    author = repo.split('/')[0]
    if count >= 5:
        break
    if per_author.get(author, 0) < 2 and add(repo):
        count += 1
        per_author[author] = per_author.get(author, 0) + 1
print('Sources:', responded, 'Candidates:', len(pool), 'Weekly additions:', count, 'Catalog:', len(records))
DB.write_text(json.dumps(records, indent=2, sort_keys=True) + '\n')
readme = Path('README.md')
marker = '<!-- auto-catalog -->'
intro = readme.read_text().split(marker)[0].rstrip()
rows = [intro, '', marker, '## 扩展模型目录 · %d 款' % len(records), '',
        '每周一从指定发布者中筛选近 14 天在 Hugging Face 建库的模型，按点赞数和下载量排序，每周最多新增 5 款，缺少合格模型时跳过。建库日期可能早于实际发布日期。', '',
        '仅收录公开、无需申请、含 Safetensors 且标注 MIT、Apache 2.0、BSD 2/3 条款或 ISC 的模型。许可取自模型卡，请核对原始条款及基础模型限制。此目录记录收录时的版本，不执行上游代码，也不代表已测试。点击模型名查看官方用法，前三个命令仅用于上方示例。', '',
        '[版本与元数据](catalog.json) · [筛选规则和发布者](catalog.py) · [每周运行记录](https://github.com/zhijiewang031-dev/open-ai-models/actions/workflows/discover.yml)', '']
for source, title in [('weekly', '每周新收录'), ('seed', '精选模型')]:
    rows.extend(['### ' + title, ''])
    items = [(k,v) for k,v in records.items() if v['source'] == source]
    if not items:
        rows.extend(['本轮尚无符合条件的模型。', ''])
        continue
    rows.extend(['| 模型 | 用途 | 许可 | 建库日期 | 收录日期 |', '|---|---|---|---|---|'])
    for repo, v in sorted(items, key=lambda p:(p[1]['added'], p[1]['created'], p[0]), reverse=True):
        rows.append('| [{0}](https://huggingface.co/{0}) | {1} | {license} | {created} | {added} |'.format(repo, TASKS[v['task']], **v))
    rows.append('')
readme.write_text('\n'.join(rows) + '\n')
