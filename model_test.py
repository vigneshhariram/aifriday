import urllib.request
import json
import concurrent.futures
import sys

API_KEY = "sk-xUZgoRp6ETkgDrPq9_Bn9Q"
API_BASE = "https://genailab.tcs.in"
TEST_PROMPT = [{"role": "user", "content": "Say hello in one word."}]

SKIP_MODELS = {
    "azure/genailab-maas-text-embedding-3-large",
    "azure/genailab-maas-whisper",
    "azure_ai/genailab-maas-Phi-4-reasoning",
    "azure/genailab-maas-Llama-4-Maverick-17B-128E-Instruct-FP8",
}

def fetch_models():
    url = f"{API_BASE}/v1/models"
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {API_KEY}"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode())
    return [m["id"] for m in data["data"] if m["id"] not in SKIP_MODELS]

def test_model(model_id):
    url = f"{API_BASE}/v1/chat/completions"
    body = json.dumps({
        "model": model_id,
        "messages": TEST_PROMPT,
        "max_tokens": 10,
        "temperature": 0,
    }).encode()
    try:
        req = urllib.request.Request(url, data=body, headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        })
        with urllib.request.urlopen(req, timeout=120) as resp:
            result = json.loads(resp.read().decode())
            content = result["choices"][0]["message"]["content"].strip()
            return (model_id, "OK", content)
    except Exception as e:
        return (model_id, "FAIL", str(e)[:120])

def main():
    print("Fetching models...")
    model_ids = fetch_models()
    print(f"Testing {len(model_ids)} chat models...\n")
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        futures = {ex.submit(test_model, mid): mid for mid in model_ids}
        for f in concurrent.futures.as_completed(futures):
            results.append(f.result())
    ok = [r for r in results if r[1] == "OK"]
    fail = [r for r in results if r[1] == "FAIL"]
    print(f"{'='*80}")
    print(f"RESULTS: {len(ok)} OK, {len(fail)} FAIL (out of {len(model_ids)} tested)")
    print(f"{'='*80}")
    if ok:
        print("\nPASSING MODELS:")
        for mid, _, resp in sorted(ok, key=lambda x: x[0]):
            print(f"  [OK]  {mid:55s} -> {resp}")
    if fail:
        print("\nFAILING MODELS:")
        for mid, _, err in sorted(fail, key=lambda x: x[0]):
            print(f"  [FAIL] {mid:55s} -> {err}")
    sys.exit(0 if not fail else 1)

if __name__ == "__main__":
    main()
