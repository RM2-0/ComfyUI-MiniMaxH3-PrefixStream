"""Single-prompt LLM scheduling for PrefixStream.

The stock PrefixStream nodes take one prompt *per clip*.  A 30-second film is
often written as one prompt with time-coded beats, so feeding that text to two
segments replays the whole route.  ``MiniMaxPromptSchedule`` keeps the user
input to one prompt: it calls the optional ``comfyui-h3-llm-plan`` segmenter
(``segment_prompt``) and returns only the window for the current segment.

The node is deliberately small: the clip chain, prefix carry and VAE decode
remain the stock PrefixStream implementation.
"""

from __future__ import annotations

import importlib
import os
import sys
from pathlib import Path

_CACHE = {}


def _load_segmenter():
    try:
        return importlib.import_module("llm_plan_core")
    except ImportError:
        pass
    # comfyui-h3-llm-plan is installed next to this pack in the long-workflow
    # deployment.  Keep the lookup optional so the stock PrefixStream install
    # still imports without the companion node pack.
    here = Path(__file__).resolve().parent
    candidates = [here.parent / "comfyui-h3-llm-plan", here.parent.parent]
    for cand in candidates:
        if (cand / "llm_plan_core.py").is_file():
            if str(cand) not in sys.path:
                sys.path.insert(0, str(cand))
            return importlib.import_module("llm_plan_core")
    raise RuntimeError(
        "MiniMaxPromptSchedule needs comfyui-h3-llm-plan (llm_plan_core.py); "
        "install it next to ComfyUI-MiniMaxH3-PrefixStream or disable the node."
    )


class MiniMaxPromptScheduleNode:
    """Select the LLM-planned prompt window for one PrefixStream segment."""

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "prompt": ("STRING", {"multiline": True, "default": ""}),
                "segment": ("INT", {"default": 1, "min": 1, "max": 2}),
                "segments": ("INT", {"default": 2, "min": 2, "max": 2}),
                "model": ("STRING", {"default": "s1gnature/qwen3.5-uncensored:9b-q4_k_m"}),
                "host": ("STRING", {"default": "http://127.0.0.1:11435"}),
            },
            "optional": {
                "keep_alive": ("STRING", {"default": "0"}),
                "enabled": ("BOOLEAN", {"default": True}),
            },
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("segment_prompt",)
    FUNCTION = "schedule"
    CATEGORY = "MiniMax H3/Prompt"

    def schedule(self, prompt, segment=1, segments=2, model="", host="",
                 keep_alive="0", enabled=True):
        if not enabled or not prompt:
            return (prompt,)
        if int(segments) != 2:
            raise ValueError("MiniMaxPromptSchedule currently plans exactly 2 segments")
        os.environ["LLM_KEEP_ALIVE"] = str(keep_alive)
        key = (prompt, str(model), str(host))
        if key not in _CACHE:
            core = _load_segmenter()
            part1, part2, plan = core.segment_prompt(prompt, model=model, host=host)
            _CACHE[key] = (part1, part2, plan)
        part1, part2, _plan = _CACHE[key]
        # Match the stock PrefixStream callers, which strip prompt text before
        # conditioning.  A trailing space changes H3 conditioning/clip records.
        return ((part1 if int(segment) == 1 else part2).strip(),)


NODE_CLASS_MAPPINGS = {"MiniMaxPromptSchedule": MiniMaxPromptScheduleNode}
NODE_DISPLAY_NAME_MAPPINGS = {"MiniMaxPromptSchedule": "MiniMax Prompt Schedule (LLM)"}
