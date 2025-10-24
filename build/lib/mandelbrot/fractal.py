import numpy as np
import matplotlib.pyplot as plt
import argparse
import sys


def sequence(z: complex, c: complex):
    """
    Generator for the quadratic iteration :math:`z_{n+1} = z_n^2 + c`.

    Parameters
    ----------
    z : complex
        Initial value z0.
    c : complex
        Complex parameter.

    Yields
    ------
    complex
        Successive values of the sequence.
    """
    while True:
        yield z
        z = z ** 2 + c


def is_in_mandelbrot(c: complex, max_iter: int = 200, escape_radius: float = 2.0) -> bool:
    """
    Test membership of point ``c`` in the Mandelbrot set.

    Parameters
    ----------
    c : complex
        Point to test.
    max_iter : int, optional
        Maximum number of iterations (default 200).
    escape_radius : float, optional
        Escape radius (default 2.0).

    Returns
    -------
    bool
        True if orbit remains bounded for ``max_iter`` iterations, False otherwise.
    """
    escape_radius = 2.0 if escape_radius > 2.0 else escape_radius
    z_gen = sequence(0 + 0j, c)
    for _ in range(max_iter):
        z = next(z_gen)
        if abs(z) > escape_radius:
            return False
    return True


def is_in_julia(z0: complex, c: complex, max_iter: int = 200, escape_radius: float = 2.0) -> bool:
    """
    Test membership of initial point ``z0`` in the filled Julia set for parameter ``c``.

    Parameters
    ----------
    z0 : complex
        Initial point to test.
    c : complex
        Julia parameter.
    max_iter : int, optional
        Maximum iterations (default 200).
    escape_radius : float, optional
        Escape radius (default 2.0).

    Returns
    -------
    bool
        True if orbit remains bounded for ``max_iter`` iterations.
    """
    escape_radius = 2.0 if escape_radius > 2.0 else escape_radius
    z_gen = sequence(z0, c)
    for _ in range(max_iter):
        z = next(z_gen)
        if abs(z) > escape_radius:
            return False
    return True


def compute_mandelbrot(xmin, xmax, ymin, ymax, width, height, max_iter=200):
    """
    Compute a boolean image of the Mandelbrot set.

    Parameters
    ----------
    xmin, xmax, ymin, ymax : float
        Domain bounds (real and imaginary).
    width, height : int
        Image dimensions (pixels).
    max_iter : int, optional
        Iteration limit for membership test.

    Returns
    -------
    numpy.ndarray
        2D boolean array of shape (height, width). True = in set.
    """
    x = np.linspace(xmin, xmax, width)
    y = np.linspace(ymin, ymax, height)
    M = np.empty((height, width), dtype=bool)
    for i, imag in enumerate(y):
        for j, real in enumerate(x):
            c = complex(real, imag)
            M[i, j] = is_in_mandelbrot(c, max_iter)
    return M


def compute_julia(c: complex, xmin, xmax, ymin, ymax, width, height, max_iter=200):
    """
    Compute a boolean image of the filled Julia set for parameter ``c``.

    Parameters
    ----------
    c : complex
        Julia parameter.
    xmin, xmax, ymin, ymax : float
        Domain bounds.
    width, height : int
        Image dimensions.
    max_iter : int, optional
        Iteration limit.

    Returns
    -------
    numpy.ndarray
        2D boolean array of shape (height, width). True = in set.
    """
    x = np.linspace(xmin, xmax, width)
    y = np.linspace(ymin, ymax, height)
    J = np.empty((height, width), dtype=bool)
    for i, imag in enumerate(y):
        for j, real in enumerate(x):
            z0 = complex(real, imag)
            J[i, j] = is_in_julia(z0, c, max_iter)
    return J


def plot_mandelbrot(zmin=-2-1j, zmax=1+1j, pixel_size=1e-3, max_iter=50, figname=None):
    """
    Render and optionally save a binary Mandelbrot image.

    Parameters
    ----------
    zmin, zmax : complex, optional
        Domain corners (default -2-1j, 1+1j).
    pixel_size : float, optional
        Pixel spacing in complex units (default 1e-3).
    max_iter : int, optional
        Iteration limit for membership (default 50).
    figname : str or None, optional
        If provided, save image as PNG.

    Returns
    -------
    None
    """
    xmin, xmax = zmin.real, zmax.real
    ymin, ymax = zmin.imag, zmax.imag
    width = max(1, int(np.ceil((xmax - xmin) / pixel_size)))
    height = max(1, int(np.ceil((ymax - ymin) / pixel_size)))
    M = compute_mandelbrot(xmin, xmax, ymin, ymax, width, height, max_iter)
    img = np.where(M, 0, 1)
    plt.figure(figsize=(8, 8))
    plt.imshow(img, extent=(xmin, xmax, ymin, ymax), cmap='gray', origin='lower', vmin=0, vmax=1)
    plt.axis('off')
    if figname:
        plt.savefig(figname, dpi=300, bbox_inches='tight')
    plt.show()


def plot_julia(c=-0.8 + 0.156j, zmin=-2-1j, zmax=2+1j, pixel_size=5e-4, max_iter=50, figname=None):
    """
    Render and optionally save a binary Julia image for parameter ``c``.

    Parameters
    ----------
    c : complex, optional
        Julia parameter (default -0.8+0.156j).
    zmin, zmax : complex, optional
        Domain corners.
    pixel_size : float, optional
        Pixel spacing.
    max_iter : int, optional
        Iteration limit.
    figname : str or None, optional
        If provided, save image as PNG.

    Returns
    -------
    None
    """
    xmin, xmax = zmin.real, zmax.real
    ymin, ymax = zmin.imag, zmax.imag
    width = max(1, int(np.ceil((xmax - xmin) / pixel_size)))
    height = max(1, int(np.ceil((ymax - ymin) / pixel_size)))
    J = compute_julia(c, xmin, xmax, ymin, ymax, width, height, max_iter)
    img = np.where(J, 0, 1)
    plt.figure(figsize=(8, 8))
    plt.imshow(img, extent=(xmin, xmax, ymin, ymax), cmap='gray', origin='lower', vmin=0, vmax=1)
    plt.axis('off')
    if figname:
        plt.savefig(figname, dpi=300, bbox_inches='tight')
    plt.show()


def _parse_complex(s: str) -> complex:
    """
    Parse a complex number from a string.

    Parameters
    ----------
    s : str
        String like '-0.7440+0.1305j'.

    Returns
    -------
    complex
        Parsed complex value.

    Raises
    ------
    argparse.ArgumentTypeError
        If parsing fails.
    """
    try:
        return complex(s)
    except Exception as exc:
        raise argparse.ArgumentTypeError(f"invalid complex value: {s}") from exc


def cli_mandelbrot(argv=None):
    """
    CLI entry point for MandelbrotPlot.

    Parameters
    ----------
    argv : list or None, optional
        Argument list to parse (defaults to sys.argv[1:]).

    Returns
    -------
    None
    """
    parser = argparse.ArgumentParser(prog="MandelbrotPlot", description="Generate Mandelbrot binary image.")
    parser.add_argument("--zmin", type=_parse_complex, default=-2 - 1j, help="lower-left corner (complex)")
    parser.add_argument("--zmax", type=_parse_complex, default=1 + 1j, help="upper-right corner (complex)")
    parser.add_argument("--pixel_size", type=float, default=1e-3, help="pixel size in complex plane units")
    parser.add_argument("--max-iter", type=int, dest="max_iter", default=50, help="max iterations")
    parser.add_argument("-o", "--output", dest="output", help="output filename (PNG)")
    args = parser.parse_args(argv)

    plot_mandelbrot(zmin=args.zmin, zmax=args.zmax, pixel_size=args.pixel_size, max_iter=args.max_iter, figname=args.output)


def cli_julia(argv=None):
    """
    CLI entry point for JuliaPlot.

    Parameters
    ----------
    argv : list or None, optional
        Argument list to parse (defaults to sys.argv[1:]).

    Returns
    -------
    None
    """
    parser = argparse.ArgumentParser(prog="JuliaPlot", description="Generate Julia binary image.")
    parser.add_argument("--c", type=_parse_complex, default=-0.8 + 0.156j, help="Julia parameter c (complex)")
    parser.add_argument("--zmin", type=_parse_complex, default=-2 - 1j, help="lower-left corner (complex)")
    parser.add_argument("--zmax", type=_parse_complex, default=2 + 1j, help="upper-right corner (complex)")
    parser.add_argument("--pixel_size", type=float, default=5e-4, help="pixel size in complex plane units")
    parser.add_argument("--max-iter", type=int, dest="max_iter", default=50, help="max iterations")
    parser.add_argument("-o", "--output", dest="output", help="output filename (PNG)")
    args = parser.parse_args(argv)

    plot_julia(c=args.c, zmin=args.zmin, zmax=args.zmax, pixel_size=args.pixel_size, max_iter=args.max_iter, figname=args.output)


if __name__ == "__main__":
    # direct call: use the mandelbrot parser by default.
    cli_mandelbrot(sys.argv[1:])
