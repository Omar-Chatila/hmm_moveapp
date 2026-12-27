"""MoveApps sampling settings for the movement HMM used in the studies."""

from __future__ import annotations

import math

from hmmcma import MovementHMM as _MovementHMM


class MovementHMM(_MovementHMM):
    """Exclude sampling blocks below a minimum cadence while retaining fixes."""

    def __init__(self, *, min_sampling_interval_seconds=0, **kwargs):
        try:
            interval = float(min_sampling_interval_seconds)
        except (TypeError, ValueError) as exc:
            raise ValueError("min_sampling_interval_seconds must be finite and non-negative.") from exc
        if not math.isfinite(interval) or interval < 0:
            raise ValueError("min_sampling_interval_seconds must be finite and non-negative.")
        super().__init__(**kwargs)
        self.min_sampling_interval_seconds = interval

    def prepare(self, trajectory_collection):
        prepared = super().prepare(trajectory_collection)
        prepared.sequences = [
            sequence for sequence in prepared.sequences
            if sequence.sampling_interval_seconds >= self.min_sampling_interval_seconds
        ]
        if not prepared.sequences:
            raise ValueError(
                "No movement sequences remain at the selected minimum sampling interval "
                f"({self.min_sampling_interval_seconds:g} seconds). Lower the minimum or check the input."
            )
        prepared.metadata["min_sampling_interval_seconds"] = self.min_sampling_interval_seconds
        return prepared
