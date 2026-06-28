"""
Utilities for processing leaf reflectance / transmittance spectra.
"""

import numpy as np
import pandas as pd


def reflectance_index(spectra, index_name, wavelengths=None):
    """
    Calculate a named spectral reflectance index from a spectra array or DataFrame.

    Parameters
    ----------
    spectra : array-like or pd.DataFrame
        If DataFrame, columns are assumed to be wavelengths (as numeric or string).
        If array, wavelengths must be provided separately.
    index_name : str
        One of: 'NDVI', 'PRI', 'CHL', 'EVI', 'NDRE', 'WBI'
    wavelengths : array-like, optional
        Wavelength values (nm) corresponding to columns/axis-1 of spectra.

    Returns
    -------
    pd.Series or np.ndarray
    """
    if isinstance(spectra, pd.DataFrame):
        wl = np.array(spectra.columns, dtype=float)
        R = spectra.values
    else:
        if wavelengths is None:
            raise ValueError("wavelengths must be provided when spectra is not a DataFrame")
        wl = np.array(wavelengths, dtype=float)
        R = np.atleast_2d(spectra)

    def band(target, tol=5):
        idx = np.argmin(np.abs(wl - target))
        if abs(wl[idx] - target) > tol:
            raise ValueError(f"No wavelength within {tol} nm of {target} nm found")
        return R[:, idx]

    indices = {
        "NDVI":  lambda: (band(800) - band(670)) / (band(800) + band(670)),
        "PRI":   lambda: (band(531) - band(570)) / (band(531) + band(570)),
        "CHL":   lambda: band(750) / band(705) - 1,
        "EVI":   lambda: 2.5 * (band(800) - band(670)) / (band(800) + 6 * band(670) - 7.5 * band(475) + 1),
        "NDRE":  lambda: (band(750) - band(705)) / (band(750) + band(705)),
        "WBI":   lambda: band(900) / band(970),
    }

    if index_name not in indices:
        raise ValueError(f"Unknown index '{index_name}'. Available: {list(indices)}")

    result = indices[index_name]()
    return pd.Series(result.squeeze()) if isinstance(spectra, pd.DataFrame) else result.squeeze()


def smooth_spectra(spectra, window=5, method="savgol", polyorder=2):
    """
    Smooth spectra with a Savitzky-Golay or rolling-mean filter.

    Parameters
    ----------
    spectra : pd.DataFrame
        Rows = samples, columns = wavelengths.
    window : int
        Window length (must be odd for savgol).
    method : str
        'savgol' or 'mean'

    Returns
    -------
    pd.DataFrame with same shape and column labels.
    """
    from scipy.signal import savgol_filter

    if method == "savgol":
        if window % 2 == 0:
            window += 1
        smoothed = savgol_filter(spectra.values, window_length=window, polyorder=polyorder, axis=1)
    elif method == "mean":
        smoothed = pd.DataFrame(spectra.values).T.rolling(window, center=True, min_periods=1).mean().T.values
    else:
        raise ValueError(f"Unknown method '{method}'")

    return pd.DataFrame(smoothed, index=spectra.index, columns=spectra.columns)


def trim_wavelengths(spectra, wl_min=400, wl_max=2500):
    """
    Return columns of spectra DataFrame within [wl_min, wl_max] nm.
    """
    wl = np.array(spectra.columns, dtype=float)
    mask = (wl >= wl_min) & (wl <= wl_max)
    return spectra.loc[:, mask]
