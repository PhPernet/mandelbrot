import os
import matplotlib
matplotlib.use("Agg")  # avoid opening GUI windows during tests
import pytest
import sys

tests_dir = os.path.dirname(__file__)
project_root = os.path.abspath(os.path.join(tests_dir, os.pardir))
os.environ["PYTHONPATH"] = project_root + os.pathsep + os.environ.get("PYTHONPATH", "")
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from mandelbrot.fractal import is_in_mandelbrot, is_in_julia, compute_mandelbrot, compute_julia

def test_mandelbrot_basic_points():
    # 0 is in the Mandelbrot set
    assert is_in_mandelbrot(0 + 0j, max_iter=50) is True
    # 2 escapes quickly
    assert is_in_mandelbrot(2 + 0j, max_iter=50) is False
    # -1 is in the Mandelbrot set (cycle)
    assert is_in_mandelbrot(-1 + 0j, max_iter=50) is True
    # 0.251 is in the Mandelbrot set (close to boundary)
    assert is_in_mandelbrot(0.251 + 0j, max_iter=90) is True
    assert is_in_mandelbrot(0.251 + 0j, max_iter=100) is False


def test_julia_basic_points():
    assert is_in_julia(0.5 + 0j, 0 + 0j, max_iter=50) is True
    assert is_in_julia(2 + 0j, 0 + 0j, max_iter=50) is False
    assert is_in_julia(0.25+0.25j, 0.25) is True


def test_compute_shapes():
    M = compute_mandelbrot(xmin=-2, xmax=0, ymin=-1, ymax=1, width=10, height=20, max_iter=10)
    assert M.shape == (20, 10)
    J = compute_julia(0 + 0j, xmin=-1, xmax=1, ymin=-1, ymax=1, width=5, height=6, max_iter=10)
    assert J.shape == (6, 5)
