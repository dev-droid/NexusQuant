import backtrader as bt

class Factor(bt.Indicator):
    """
    Base Factor class for generating signals.
    
    Factors should output a 'signal' line in the range [-1.0, 1.0].
    - 1.0: Strong Long
    - -1.0: Strong Short
    - 0.0: Neutral
    """
    lines = ('signal',)
    params = (
        ('lookback', 14),
    )

    def __init__(self):
        """
        Initialize the factor. 
        Subclasses should implement logic to enforce the [-1, 1] range.
        """
        super().__init__()
