#!/usr/bin/env python3
"""Defines a Normal distribution class."""


class Normal:
    """Represents a normal distribution."""

    def __init__(self, data=None, mean=0., stddev=1.):
        """Initializes the normal distribution."""
        if data is not None:
            if not isinstance(data, list) or len(data) < 2:
                raise ValueError("data must contain multiple values")

            self.mean = sum(data) / len(data)
            variance = sum((x - self.mean) ** 2 for x in data) / len(data)
            self.stddev = variance ** 0.5

        else:
            if stddev <= 0:
                raise ValueError("stddev must be a positive value")

            self.mean = mean
            self.stddev = stddev

    def z_score(self, x):
        """Calculates the z-score of a given x-value."""
        return (x - self.mean) / self.stddev

    def x_value(self, z):
        """Calculates the x-value of a given z-score."""
        return self.mean + z * self.stddev

    def pdf(self, x):
        """Calculates the PDF for a given x-value."""
        exponent = -0.5 * ((x - self.mean) / self.stddev) ** 2
        return (2.718281828459045 ** exponent) / (
            self.stddev * (2 * 3.141592653589793) ** 0.5
        )

    def cdf(self, x):
        """Calculates the CDF for a given x-value."""
        z = (x - self.mean) / (self.stddev * (2 ** 0.5))

        sign = 1
        if z < 0:
            sign = -1

        z = abs(z)
        t = 1 / (1 + 0.3275911 * z)

        erf = 1 - (
            (((((1.061405429 * t - 1.453152027) * t)
               + 1.421413741) * t - 0.284496736) * t
             + 0.254829592) * t
            * (2.718281828459045 ** (-z * z))
        )

        erf *= sign

        return 0.5 * (1 + erf)
