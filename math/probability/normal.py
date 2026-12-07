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
        z = (x - self.mean) / self.stddev

        if z < -8:
            return 0.0
        if z > 8:
            return 1.0

        steps = 1000
        lower = 0.0
        upper = z
        h = (upper - lower) / steps

        total = self._standard_pdf(lower)
        total += self._standard_pdf(upper)

        for i in range(1, steps):
            value = lower + i * h

            if i % 2 == 0:
                total += 2 * self._standard_pdf(value)
            else:
                total += 4 * self._standard_pdf(value)

        integral = total * h / 3

        return 0.5 + integral

    def _standard_pdf(self, z):
        """Calculate the standard normal PDF."""
        e = 2.7182818285
        pi = 3.1415926536

        return (e ** (-0.5 * z ** 2)) / (2 * pi) ** 0.5
