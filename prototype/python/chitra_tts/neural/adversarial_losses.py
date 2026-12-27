"""Masked adversarial objectives for CHITRA waveform discriminator outputs."""
from __future__ import annotations

import torch
from torch import Tensor

from chitra_tts.neural.discriminator import MultiScaleDiscriminatorOutput, ScaleDiscriminatorOutput


def _valid_values(values: Tensor, lengths: Tensor, *, name: str) -> Tensor:
    if not isinstance(values, Tensor) or values.ndim != 3 or not values.is_floating_point():
        raise ValueError(f"{name} must be a floating tensor [batch, channels, time].")
    if not isinstance(lengths, Tensor) or lengths.dtype != torch.long or lengths.ndim != 1:
        raise ValueError(f"{name} lengths must be an int64 tensor [batch].")
    if lengths.shape[0] != values.shape[0] or lengths.device != values.device:
        raise ValueError(f"{name} lengths must match its batch and device.")
    if torch.any(lengths < 1).item() or torch.any(lengths > values.shape[-1]).item():
        raise ValueError(f"{name} lengths are outside the temporal dimension.")
    if not torch.isfinite(values).all().item():
        raise ValueError(f"{name} must contain only finite values.")
    mask = torch.arange(values.shape[-1], device=values.device).unsqueeze(0) < lengths.unsqueeze(1)
    return values.masked_select(mask.unsqueeze(1).expand_as(values))


def _validate_scale_pair(
    real: MultiScaleDiscriminatorOutput,
    fake: MultiScaleDiscriminatorOutput,
) -> tuple[tuple[ScaleDiscriminatorOutput, ScaleDiscriminatorOutput], ...]:
    if not isinstance(real, MultiScaleDiscriminatorOutput) or not isinstance(fake, MultiScaleDiscriminatorOutput):
        raise TypeError("real and fake must be MultiScaleDiscriminatorOutput instances.")
    if len(real.scales) < 1 or len(real.scales) != len(fake.scales):
        raise ValueError("real and fake outputs must contain the same non-empty number of scales.")

    pairs = []
    for index, (real_scale, fake_scale) in enumerate(zip(real.scales, fake.scales)):
        if real_scale.logits.shape != fake_scale.logits.shape:
            raise ValueError(f"Real/fake logits at scale {index} must have matching shapes.")
        if not torch.equal(real_scale.lengths, fake_scale.lengths):
            raise ValueError(f"Real/fake valid lengths at scale {index} must match.")
        if len(real_scale.feature_maps) != len(fake_scale.feature_maps) or len(real_scale.feature_lengths) != len(fake_scale.feature_lengths):
            raise ValueError(f"Real/fake feature-map counts at scale {index} must match.")
        for layer_index, (real_map, fake_map, real_lengths, fake_lengths) in enumerate(
            zip(
                real_scale.feature_maps,
                fake_scale.feature_maps,
                real_scale.feature_lengths,
                fake_scale.feature_lengths,
            )
        ):
            if real_map.shape != fake_map.shape:
                raise ValueError(f"Real/fake feature maps at scale {index}, layer {layer_index} must match shapes.")
            if not torch.equal(real_lengths, fake_lengths):
                raise ValueError(f"Real/fake feature lengths at scale {index}, layer {layer_index} must match.")
        pairs.append((real_scale, fake_scale))
    return tuple(pairs)


def discriminator_hinge_loss(
    real_outputs: MultiScaleDiscriminatorOutput,
    fake_outputs: MultiScaleDiscriminatorOutput,
) -> Tensor:
    """Average masked hinge loss across scales.

    When optimizing the discriminator, callers should compute fake_outputs
    from fake_waveforms.detach(). This preserves gradients into the critic
    from fake logits while preventing the update from reaching the generator.
    """
    scale_pairs = _validate_scale_pair(real_outputs, fake_outputs)
    per_scale = []
    for real_scale, fake_scale in scale_pairs:
        real_valid = _valid_values(real_scale.logits, real_scale.lengths, name="real logits")
        fake_valid = _valid_values(fake_scale.logits, fake_scale.lengths, name="fake logits")
        per_scale.append(torch.relu(1.0 - real_valid).mean() + torch.relu(1.0 + fake_valid).mean())
    return torch.stack(per_scale).mean()


def generator_hinge_loss(fake_outputs: MultiScaleDiscriminatorOutput) -> Tensor:
    """Average negative critic score over valid fake waveform positions."""
    if not isinstance(fake_outputs, MultiScaleDiscriminatorOutput) or not fake_outputs.scales:
        raise TypeError("fake_outputs must contain at least one discriminator scale.")
    per_scale = [
        -_valid_values(scale.logits, scale.lengths, name="fake logits").mean()
        for scale in fake_outputs.scales
    ]
    return torch.stack(per_scale).mean()


def feature_matching_loss(
    real_outputs: MultiScaleDiscriminatorOutput,
    fake_outputs: MultiScaleDiscriminatorOutput,
) -> Tensor:
    """Average L1 distance between real/fake intermediate features on valid frames."""
    scale_pairs = _validate_scale_pair(real_outputs, fake_outputs)
    layer_losses = []
    for real_scale, fake_scale in scale_pairs:
        for real_map, fake_map, real_lengths, fake_lengths in zip(
            real_scale.feature_maps,
            fake_scale.feature_maps,
            real_scale.feature_lengths,
            fake_scale.feature_lengths,
        ):
            # Real feature targets are fixed for the generator feature-matching update.
            real_valid = _valid_values(real_map, real_lengths, name="real feature map").detach()
            fake_valid = _valid_values(fake_map, fake_lengths, name="fake feature map")
            layer_losses.append(torch.abs(real_valid - fake_valid).mean())
    if not layer_losses:
        raise ValueError("feature matching requires at least one intermediate feature map.")
    return torch.stack(layer_losses).mean()
