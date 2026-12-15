Curia Health | Research prototype V4
Install Python 3.10+ and Ollama from python.org and ollama.com.
Start Ollama. In PowerShell run once (requires internet and several GB of space)
ollama pull llama3.2:3b

Extract the ZIP. Open PowerShell in the extracted folder and run
python start.py
Keep the window open. If necessary visit http://127.0.0.1:8765
Choose Try offline example, then Generate AI summary.
For real abstracts use Search Europe PMC. Only keywords go to Europe PMC.
The question and abstract excerpts go to local Ollama. Do not use patient information.
Check citations and limitations manually. This is not a validated clinical tool.
Print before leaving the page to keep notes. Ctrl+C stops the server.
Opening Curia.html directly supports the example without AI.
