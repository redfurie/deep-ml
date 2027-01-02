import numpy as np

def descriptive_statistics(data: list | np.ndarray) -> dict:
    """
    Calculate various descriptive statistics metrics for a given dataset.
    
    Args:
        data: List or numpy array of numerical values
    
    Returns:
        Dictionary containing mean, median, mode, variance, standard deviation,
        percentiles (25th, 50th, 75th), and interquartile range (IQR)
    """
    
    mean = np.mean(data)
    median = np.median(data)
    mode = max(data, key=data.count)
    variance = np.var(data)
    standard_deviation = np.std(data)
    tfth_percentile = np.percentile(data, 25)
    ftth_percentile = np.percentile(data, 50)
    stth_percentile = np.percentile(data, 75)
    iqr = stth_percentile - tfth_percentile
    return {'mean' : mean, 'median' : median, 'mode' : mode, 'variance' : variance, 'standard_deviation' : standard_deviation, '25th_percentile' : tfth_percentile, '50th_percentile' : ftth_percentile, '75th_percentile' : stth_percentile,'interquartile_range' : iqr}
    
