"""Clean up star brightness curves so that planet dips are easier to see."""
import numpy as np
from scipy.ndimage import median_filter

WINDOW = 49  # readings used to estimate the slow wobble around each point
SPIKE_LIMIT = 3.0  # upward jumps are cut off here, in units of typical scatter


def typical_scatter(curves):
    """How much each star's readings normally jump around, ignoring extreme ones."""
    middle = np.median(curves, axis=1, keepdims=True)
    return 1.4826 * np.median(np.abs(curves - middle), axis=1, keepdims=True)


def slow_wobble(curves, window=WINDOW):
    """Running median: follows slow changes but skips over short dips."""
    return median_filter(curves, size=(1, window), mode="nearest")


def clean(curves, window=WINDOW):
    """Remove the slow wobble, rescale by typical scatter and cut off upward spikes."""
    flat = curves - slow_wobble(curves, window)
    scatter = typical_scatter(flat)
    scaled = flat / np.where(scatter == 0, 1, scatter)
    return np.minimum(scaled, SPIKE_LIMIT)


def shared_glitches(cleaned, limit=0.10):
    """Mark readings where more than `limit` of all stars jump at the same moment.

    Stars are far apart, so a jump they share comes from the telescope, not a planet.
    """
    return (np.abs(cleaned) >= SPIKE_LIMIT).mean(axis=0) > limit
