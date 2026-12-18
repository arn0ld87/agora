"""Run the three baseline calls for the #765 comparison.

Reads the frozen prompt from single-prompt.md, fills the placeholders from
eingaben/<szenario>/ and sends exactly one user message per scenario.
The API key is read from the environment variable SUBQ_API_KEY.
"""

from __future__ import annotations

import concurrent.futures
import datetime as dt
import hashlib
import json
import os
import pathlib
import sys
import time
import urllib.error
import urllib.request

BASE = pathlib.Path(__file__).resolve().parent
API_URL = "https://api.subq.ai/v1/chat/completions"
MODEL = "subq-savant-1.4"
SCENARIOS = ["aurora", "ki-azubi-match", "domainmigration"]
TIMEOUT_S = 1500


def build_prompt(scenario: str) -> str:
    template = (BASE / "single-prompt.md").read_text(encoding="utf-8")
    body = template.split("\n---\n", 1)[1].lstrip("\n")
    src = BASE / "eingaben" / scenario
    meta = json.loads((src / "meta.json").read_text(encoding="utf-8"))
    titles = [s["title"] for s in meta["outline"]["sections"]]
    outline = "\n".join(f"{i}. {t}" for i, t in enumerate(titles, 1))
    document = (src / "quelldokument.md").read_text(encoding="utf-8")
    for key, value in (
        ("{FRAGESTELLUNG}", meta["simulation_requirement"]),
        ("{GLIEDERUNG}", outline),
        ("{QUELLDOKUMENT}", document),
    ):
        if body.count(key) != 1:
            raise SystemExit(f"placeholder {key} not found exactly once")
        body = body.replace(key, value)
    return body


def run(scenario: str) -> dict:
    prompt = build_prompt(scenario)
    payload = json.dumps(
        {"model": MODEL, "messages": [{"role": "user", "content": prompt}]}
    ).encode("utf-8")
    request = urllib.request.Request(
        API_URL,
        data=payload,
        headers={
            "Authorization": "Bearer " + os.environ["SUBQ_API_KEY"],
            "Content-Type": "application/json",
        },
    )
    started = dt.datetime.now(dt.timezone.utc)
    t0 = time.monotonic()
    info: dict = {
        "scenario": scenario,
        "model_requested": MODEL,
        "started_utc": started.isoformat(timespec="seconds"),
        "prompt_sha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
        "prompt_chars": len(prompt),
    }
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT_S) as response:
            data = json.loads(response.read())
    except urllib.error.HTTPError as exc:
        info.update(ok=False, error=f"HTTP {exc.code}: {exc.read()[:500]!r}")
        return info
    except Exception as exc:  # noqa: BLE001 - recorded, not swallowed
        info.update(ok=False, error=f"{type(exc).__name__}: {exc}")
        return info
    info["duration_s"] = round(time.monotonic() - t0, 1)
    choice = data["choices"][0]
    text = choice["message"].get("content") or ""
    out_dir = BASE / "baseline"
    out_dir.mkdir(exist_ok=True)
    (out_dir / f"{scenario}.md").write_text(text, encoding="utf-8")
    info.update(
        ok=True,
        model_returned=data.get("model"),
        finish_reason=choice.get("finish_reason"),
        usage=data.get("usage"),
        response_chars=len(text),
        response_words=len(text.split()),
    )
    return info


def main() -> int:
    wanted = sys.argv[1:] or SCENARIOS
    with concurrent.futures.ThreadPoolExecutor(len(wanted)) as pool:
        results = list(pool.map(run, wanted))
    log = BASE / "baseline" / "laufdaten.json"
    log.parent.mkdir(exist_ok=True)
    previous = json.loads(log.read_text(encoding="utf-8")) if log.exists() else []
    log.write_text(
        json.dumps(previous + results, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    sys.stdout.write(json.dumps(results, ensure_ascii=False, indent=1) + "\n")
    return 0 if all(r["ok"] for r in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
