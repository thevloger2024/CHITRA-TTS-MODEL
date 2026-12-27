"""Compose CHITRA's configurable log-mel frontend and masked feature normalization."""

from __future__ import annotations

from typing import NamedTuple

from torch import Tensor, nn

from .acoustic_frontend import (
    AcousticFrontendConfig,
    ConfigurableLogMelFrontend,
)
from .feature_normalization import (
    AcousticFeatureNormalizer,
    AcousticFeatureStats,
)


class LogMelAcousticPipelineOutput(NamedTuple):
    """Padded log-mel features and their valid-frame metadata."""

    features: Tensor
    lengths: Tensor
    valid_mask: Tensor
    normalization_applied: bool


class LogMelAcousticPipeline(nn.Module):
    """One callable waveform-to-log-mel preprocessing boundary.

    The caller supplies an explicit acoustic frontend configuration and may
    optionally provide immutable statistics previously fitted on training-split
    features. This component never fits statistics, reads data, or determines
    which split supplied them.
    """

    architecture_component_id = "chitra.log-mel-acoustic-pipeline"
    architecture_component_version = "0.1.0"

    def __init__(
        self,
        config: AcousticFrontendConfig,
        stats: AcousticFeatureStats | None = None,
    ) -> None:
        super().__init__()
        if not isinstance(config, AcousticFrontendConfig):
            raise TypeError("config must be an AcousticFrontendConfig.")
        if stats is not None and not isinstance(stats, AcousticFeatureStats):
            raise TypeError("stats must be an AcousticFeatureStats instance or None.")
        if stats is not None and stats.channels != config.n_mels:
            raise ValueError(
                "Acoustic feature statistics channel count must match config.n_mels."
            )

        self.config = config
        self.frontend = ConfigurableLogMelFrontend(config)
        self.stats = stats
        self.normalizer = (
            AcousticFeatureNormalizer(stats) if stats is not None else None
        )

    @property
    def normalization_enabled(self) -> bool:
        """Whether caller-supplied feature statistics are active."""
        return self.normalizer is not None

    def forward(
        self,
        waveforms: Tensor,
        sample_lengths: Tensor,
    ) -> LogMelAcousticPipelineOutput:
        """Convert mono waveform batches to optionally normalized log-mel features."""
        frontend_output = self.frontend(waveforms, sample_lengths)

        if self.normalizer is None:
            features = frontend_output.features
        else:
            features = self.normalizer.normalize(
                frontend_output.features,
                frontend_output.lengths,
            )

        return LogMelAcousticPipelineOutput(
            features=features,
            lengths=frontend_output.lengths,
            valid_mask=frontend_output.valid_mask,
            normalization_applied=self.normalization_enabled,
        )


__all__ = [
    "LogMelAcousticPipeline",
    "LogMelAcousticPipelineOutput",
]
