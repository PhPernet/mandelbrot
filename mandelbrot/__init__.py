__version__ = "1.0.0"

from .fractal import (
    sequence,
    is_in_mandelbrot,
    is_in_julia,
    compute_mandelbrot,
    compute_julia,
    plot_mandelbrot,
    plot_julia,
    cli_mandelbrot,
    cli_julia,
)

__all__ = [
    "sequence",
    "is_in_mandelbrot",
    "is_in_julia",
    "compute_mandelbrot",
    "compute_julia",
    "plot_mandelbrot",
    "plot_julia",
    "cli_mandelbrot",
    "cli_julia",
    "__version__",
]
