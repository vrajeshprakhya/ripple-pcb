"""Rejection sampling from a teacher (step 4), with the benchmark's refine-on-feedback loop.

For each spec the teacher writes SKiDL; the verifier checks it against the spec's own tests. A pass
on the first call becomes a "teacher" generation record. A failure gets the verifier's feedback and
up to `refinements` more calls (PCBSchemaGen uses T=4 calls); a later pass becomes a "teacher_repair"
record built from the model's own mistake, which is closer to eval-time errors than synthetic
mutations. Outputs that never pass are dropped.

The teacher is any OpenAI-compatible endpoint: frozen Ripple on the Modal deployment
(self-distillation), or an open-weight model whose license allows training on its outputs. Check
the provider's terms before using a closed API as teacher; several forbid training competing models
on their outputs. Teacher code is untrusted: run with sandbox=True (bwrap) on Linux.
"""
from __future__ import annotations

import json
import os
import re
import time
import urllib.error
import urllib.request

from synthetic.skidl.prompts import SYSTEM

CODE_RE = re.compile(r"```(?:python)?\s*\n(.*?)```", re.S)


def extract_code(text: str) -> str | None:
    blocks = CODE_RE.findall(text or "")
    blocks = [b for b in blocks if "Part(" in b] or blocks
    return max(blocks, key=len) if blocks else None


def openai_chat(base_url: str, model: str, key_env: str | None = None, max_tokens: int = 4096, timeout: int = 600,
                retries: int = 4):
    """chat(messages, temperature) -> str against /v1/chat/completions, retrying transient errors."""
    key = os.environ.get(key_env, "") if key_env else ""

    def chat(messages, temperature):
        body = json.dumps({"model": model, "messages": messages, "temperature": temperature,
                           "max_tokens": max_tokens}).encode()
        req = urllib.request.Request(base_url.rstrip("/") + "/chat/completions", data=body,
                                     headers={"Content-Type": "application/json",
                                              **({"Authorization": f"Bearer {key}"} if key else {})})
        for attempt in range(retries + 1):
            try:
                with urllib.request.urlopen(req, timeout=timeout) as r:
                    return json.load(r)["choices"][0]["message"]["content"] or ""
            except urllib.error.HTTPError as e:
                if e.code not in (429, 500, 502, 503, 504) or attempt == retries:
                    raise
            except (urllib.error.URLError, ConnectionError, TimeoutError):
                if attempt == retries:
                    raise
            time.sleep(min(60, 2 ** attempt))
    return chat


def sample_one(design, prompt, chat, verify, temperature=0.7, refinements=3):
    """Returns a dict describing the outcome; 'code' is set only when a candidate passed."""
    msgs = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": prompt}]
    history = []
    for call in range(refinements + 1):
        try:
            text = chat(msgs, temperature)
        except Exception as e:  # endpoint trouble: give up on this spec, keep the run going
            return {"passed": False, "calls": call, "error": f"{type(e).__name__}: {e}", "history": history}
        code = extract_code(text)
        if code is None:
            feedback = "No ```python code block found. Return the full SKiDL design in one code block."
            rep = {"pass": False, "stage": "no_code", "feedback": feedback}
        else:
            rep = verify(code, design["tests"])
        history.append({"code": code, "raw": None if code else text[:2000], "stage": rep["stage"],
                        "feedback": rep["feedback"]})
        if rep["pass"]:
            return {"passed": True, "calls": call + 1, "code": code, "history": history,
                    "netlist": rep.get("netlist")}
        msgs += [{"role": "assistant", "content": text},
                 {"role": "user", "content": f"{rep['feedback']}\n\nFix the design and return the full corrected code."}]
    return {"passed": False, "calls": refinements + 1, "history": history}


def trajectory_messages(prompt, history, final_code):
    """Full multi-turn trajectory ending in the passing code; train on the last assistant turn."""
    msgs = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": prompt}]
    for h in history[:-1]:
        msgs.append({"role": "assistant", "content": f"```python\n{h['code']}```" if h["code"] else (h["raw"] or "")})
        msgs.append({"role": "user", "content": f"{h['feedback']}\n\nFix the design and return the full corrected code."})
    msgs.append({"role": "assistant", "content": f"```python\n{final_code}```"})
    return msgs
