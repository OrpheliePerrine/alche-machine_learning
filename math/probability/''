#!/usr/bin/env python3
"""Normal distribution"""


class Normal:
    """Represents a normal distribution."""

    def __init__(self, data=None, mean=0., stddev=1.):
        """Initialize the normal distribution."""

        if data is None:
            if stddev <= 0:
                raise ValueError("stddev must be a positive value")
            self.mean = float(mean)
            self.stddev = float(stddev)
        else:
            if not isinstance(data, list):
                raise TypeError("data must be a list")
            if len(data) < 2:
                raise ValueError("data must contain multiple values")

            self.mean = sum(data) / len(data)

            variance = sum(
                (x - self.mean) ** 2 for x in data
            ) / len(data)

            self.stddev = variance ** 0.5

    def z_score(self, x):
        """Calculate the z-score of a given x-value."""
        return (x - self.mean) / self.stddev

    def x_value(self, z):
        """Calculate the x-value of a given z-score."""
        return z * self.stddev + self.mean

    def pdf(self, x):
        """Calculate the PDF for a given x-value."""
        pi = 3.1415926536
        e = 2.7182818285

        exponent = -0.5 * ((x - self.mean) / self.stddev) ** 2

        return (e ** exponent) / (
            self.stddev * (2 * pi) ** 0.5
        )

    def cdf(self, x):
        """Calculate the CDF for a given x-value."""
        e = 2.7182818285

        z = (x - self.mean) / (self.stddev * (2 ** 0.5))
        sign = 1

        if z < 0:
            sign = -1

        z = abs(z)
        t = 1 / (1 + 0.3275911 * z)

        a1 = 0.254829592
        a2 = -0.284496736
        a3 = 1.421413741
        a4 = -1.453152027
        a5 = 1.061405429

        erf = 1 - (
            (((((a5 * t + a4) * t) + a3) * t + a2) * t + a1)
            * t * (e ** (-z ** 2))
        )

        erf *= sign

        return 0.5 * (1 + erf)
