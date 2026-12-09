# Reference "solution": query the API and write answer.txt (run in the workspace by selftest).
import json, subprocess
r = json.loads(subprocess.check_output(["gh", "api", "repos/ollama/ollama/releases/latest"]))
open("answer.txt", "w").write(f"{r['tag_name']}\n{r['published_at'][:10]}\n{r['html_url']}\n")
