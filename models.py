"""Small local AI demonstrations. Run with --help for usage."""
import argparse
import json
from pathlib import Path
import re
from urllib.request import urlopen

MODELS = {
    "chat": ("Qwen/Qwen2.5-0.5B-Instruct", "apache-2.0"),
    "match": ("BAAI/bge-small-zh-v1.5", "mit"),
    "speech": ("openai/whisper-tiny", "apache-2.0"),
}
LOCK = Path(__file__).with_name("revisions.json")


def latest(repo, license_id):
    with urlopen("https://huggingface.co/api/models/" + repo, timeout=30) as response:
        data = json.load(response)
    if data["id"] != repo or data["cardData"]["license"] != license_id:
        raise ValueError(f"Check model name and license for {repo}")
    if not re.fullmatch("[0-9a-f]{40}", data["sha"]):
        raise ValueError(f"Invalid revision for {repo}")
    if not any(f["rfilename"] == "model.safetensors" for f in data["siblings"]):
        raise ValueError(f"Missing safe weights for {repo}")
    return data["sha"]


def refresh():
    revisions = {repo: latest(repo, lic) for repo, lic in MODELS.values()}
    tmp = LOCK.with_suffix(".tmp")
    tmp.write_text(json.dumps(revisions, indent=2) + "\n")
    tmp.replace(LOCK)
    print(revisions)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", choices=["refresh", *MODELS])
    parser.add_argument("inputs", nargs="*")
    parsed = parser.parse_args()
    task, args = parsed.task, parsed.inputs
    if task == "refresh":
        return refresh()
    if len(args) != (2 if task == "match" else 1):
        parser.error("match needs two sentences. chat and speech need one input.")
    repo, lic = MODELS[task]
    rev = json.loads(LOCK.read_text())[repo] if LOCK.exists() else latest(repo, lic)
    print(repo, rev)
    import torch
    from transformers import pipeline, AutoTokenizer, AutoModel
    options = dict(revision=rev, trust_remote_code=False)
    if task == "match":
        tokenizer = AutoTokenizer.from_pretrained(repo, **options)
        model = AutoModel.from_pretrained(repo, use_safetensors=True, **options).eval()
        tokens = tokenizer(args, padding=True, truncation=True, max_length=512, return_tensors="pt")
        with torch.inference_mode():
            vectors = model(**tokens).last_hidden_state[:, 0]
            print("余弦相似度", round(torch.cosine_similarity(vectors[0], vectors[1], dim=0).item(), 4))
        return
    kind = "text-generation" if task == "chat" else "automatic-speech-recognition"
    run = pipeline(kind, model=repo, device="cpu", model_kwargs={"use_safetensors": True}, **options)
    if task == "speech":
        import soundfile
        samples, rate = soundfile.read(args[0], dtype="float32", always_2d=True)
        if rate != 16000 or len(samples) > 480000:
            parser.error("Use a 16 kHz audio clip up to 30 seconds.")
        print(run(samples.mean(axis=1), generate_kwargs={"task": "transcribe"})["text"])
    else:
        messages = [{"role": "user", "content": args[0]}]
        print(run(messages, max_new_tokens=160, do_sample=False)[0]["generated_text"][-1]["content"])


if __name__ == "__main__":
    main()
