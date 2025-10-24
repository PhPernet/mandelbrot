mandelbrot
===========

A Python package for generating binary images of the Mandelbrot and Julia sets, with a command-line interface (CLI) for easy usage.

## Features

- Generate Mandelbrot and Julia set images.
- Specify custom regions, resolutions, and iteration limits.
- Save images as PNG files.
- Simple CLI for quick usage.

## Installation

Install the package using `pip`:

```bash
pip install .
```

## Usage

### Mandelbrot Set

Generate a default Mandelbrot image:

```bash
MandelbrotPlot -o mandelbrot.png
```

Specify a detailed region, pixel size, and iteration limit:

```bash
MandelbrotPlot --zmin=-0.7440+0.1305j \
    --zmax=-0.7425+0.1320j \
    --pixel_size=5e-7 \
    --max-iter=50 \
    -o "Mandelbrot_tentacle_lowiter.png"
```

### Julia Set

Generate a default Julia image:

```bash
JuliaPlot -o julia.png
```

Specify the Julia parameter, region, pixel size, and iteration limit:

```bash
JuliaPlot --c=-0.8+0.156j \
    --zmin=-2-1j \
    --zmax=2+1j \
    --pixel_size=1e-4 \
    --max-iter=100 \
    -o "Julia_example.png"
```

## License

This project is licensed under the MIT License. See the [LICENSE](../../LICENSE) file for details.
