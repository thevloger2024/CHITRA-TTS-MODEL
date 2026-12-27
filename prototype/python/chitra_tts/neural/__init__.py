"""Optional neural components for the CHITRA-owned, from-scratch model.

Import this subpackage explicitly. The base CHITRA package remains dependency-free;
this subpackage requires the optional PyTorch neural environment.
"""
from .config import TextEncoderConfig
from .text_encoder import TextEncoder, TextEncoderOutput

__all__ = ["TextEncoder", "TextEncoderConfig", "TextEncoderOutput"]
