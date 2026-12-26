"""ComfyUI MiniMax H3 native masked AV continuation and streaming suite."""

import logging

try:
    from .nodes import (
        MiniMaxPrefixCacheConfigNode,
        MiniMaxPrefixCacheApplierNode,
        MiniMaxTrimPrefixLatentNode,
        MiniMaxLongVideoStitcherNode,
        MiniMaxClipBinLineageDecodeNode,
        MiniMaxContextAVVAEDecodeNode,
        MiniMaxCacheMonitorNode,
        MiniMaxSaveLatentNode,
        MiniMaxLoadLatentNode,
        MiniMaxClipBinSaverNode,
        MiniMaxClipBinPickerNode,
        MiniMaxClipBinTreePickerNode,
        MiniMaxSafeVAEDecodeNode,
        MiniMaxSafeVAEDecodeAudioNode,
        MiniMaxVideoChunkSlicerNode,
        MiniMaxVideoPatchReassemblerNode,
        NODE_CLASS_MAPPINGS,
        NODE_DISPLAY_NAME_MAPPINGS,
    )
except (ImportError, ValueError):
    from nodes import (
        MiniMaxPrefixCacheConfigNode,
        MiniMaxPrefixCacheApplierNode,
        MiniMaxTrimPrefixLatentNode,
        MiniMaxLongVideoStitcherNode,
        MiniMaxClipBinLineageDecodeNode,
        MiniMaxContextAVVAEDecodeNode,
        MiniMaxCacheMonitorNode,
        MiniMaxSaveLatentNode,
        MiniMaxLoadLatentNode,
        MiniMaxClipBinSaverNode,
        MiniMaxClipBinPickerNode,
        MiniMaxClipBinTreePickerNode,
        MiniMaxSafeVAEDecodeNode,
        MiniMaxSafeVAEDecodeAudioNode,
        MiniMaxVideoChunkSlicerNode,
        MiniMaxVideoPatchReassemblerNode,
        NODE_CLASS_MAPPINGS,
        NODE_DISPLAY_NAME_MAPPINGS,
    )

try:
    if __package__:
        from .engine.clip_bin_api import register_clip_bin_routes
    else:
        from engine.clip_bin_api import register_clip_bin_routes
    register_clip_bin_routes()
except Exception:
    logging.getLogger("minimax_prefix_stream").exception("Clip Bin route registration failed")

from .prompt_schedule import (
    MiniMaxPromptScheduleNode,
    NODE_CLASS_MAPPINGS as _SCHEDULE_CLASS_MAPPINGS,
    NODE_DISPLAY_NAME_MAPPINGS as _SCHEDULE_DISPLAY_MAPPINGS,
)
NODE_CLASS_MAPPINGS = dict(NODE_CLASS_MAPPINGS)
NODE_CLASS_MAPPINGS.update(_SCHEDULE_CLASS_MAPPINGS)
NODE_DISPLAY_NAME_MAPPINGS = dict(NODE_DISPLAY_NAME_MAPPINGS)
NODE_DISPLAY_NAME_MAPPINGS.update(_SCHEDULE_DISPLAY_MAPPINGS)

WEB_DIRECTORY = "./web"

__all__ = [
    "MiniMaxPrefixCacheConfigNode",
    "MiniMaxPrefixCacheApplierNode",
    "MiniMaxTrimPrefixLatentNode",
    "MiniMaxLongVideoStitcherNode",
    "MiniMaxClipBinLineageDecodeNode",
    "MiniMaxContextAVVAEDecodeNode",
    "MiniMaxCacheMonitorNode",
    "MiniMaxSaveLatentNode",
    "MiniMaxLoadLatentNode",
    "MiniMaxClipBinSaverNode",
    "MiniMaxClipBinPickerNode",
    "MiniMaxClipBinTreePickerNode",
    "MiniMaxSafeVAEDecodeNode",
    "MiniMaxSafeVAEDecodeAudioNode",
    "MiniMaxVideoChunkSlicerNode",
    "MiniMaxVideoPatchReassemblerNode",
    "NODE_CLASS_MAPPINGS",
    "NODE_DISPLAY_NAME_MAPPINGS",
    "MiniMaxPromptScheduleNode",
    "WEB_DIRECTORY",
]
