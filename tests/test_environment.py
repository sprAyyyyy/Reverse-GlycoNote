"""Smoke tests for the research environment using small synthetic inputs."""

import importlib
import sys
from io import BytesIO, StringIO

import matplotlib
import numpy as np
import pandas as pd
import pytest


@pytest.mark.parametrize(
    "module",
    [
        "numpy",
        "pandas",
        "scipy",
        "matplotlib",
        "seaborn",
        "sklearn",
        "pyteomics.mass",
        "glypy",
        "networkx",
        "openpyxl",
        "statsmodels",
        "Bio",
        "requests",
        "yaml",
        "jupyterlab",
        "pytest",
        "pytest_cov",
        "ruff",
    ],
)
def test_import(module):
    assert importlib.import_module(module)


def test_statistics_and_model_fit():
    import statsmodels.api as sm
    from scipy.linalg import solve
    from sklearn.linear_model import LinearRegression

    np.testing.assert_allclose(solve([[2, 0], [0, 4]], [6, 8]), [3, 2])
    x = np.arange(5).reshape(-1, 1)
    y = 2 * x.ravel() + 1
    np.testing.assert_allclose(LinearRegression().fit(x, y).predict([[5]]), [11])
    np.testing.assert_allclose(sm.OLS(y, sm.add_constant(x)).fit().params, [1, 2])


def test_excel_round_trip():
    frame = pd.DataFrame({"mz": [100.0, 150.5], "intensity": [8, 12]})
    with BytesIO() as workbook:
        frame.to_excel(workbook, engine="openpyxl", index=False)
        workbook.seek(0)
        pd.testing.assert_frame_equal(pd.read_excel(workbook, engine="openpyxl"), frame)


def test_headless_plot():
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import seaborn as sns

    fig, ax = plt.subplots()
    try:
        sns.scatterplot(x=[100, 150], y=[8, 12], ax=ax)
        with BytesIO() as output:
            fig.savefig(output, format="png")
            assert output.getvalue().startswith(b"\x89PNG\r\n\x1a\n")
    finally:
        plt.close(fig)


def test_glycan_mass_and_mgf():
    from glypy import monosaccharides
    from pyteomics import mass, mgf

    glucose = mass.calculate_mass(formula="C6H12O6")
    assert monosaccharides["Glc"].mass() == pytest.approx(glucose, abs=1e-5)
    spectrum = StringIO("BEGIN IONS\nPEPMASS=200.0\n100.0 8\n150.5 12\nEND IONS\n")
    with mgf.MGF(spectrum) as reader:
        peaks = next(iter(reader))
    np.testing.assert_allclose(peaks["m/z array"], [100.0, 150.5])
    np.testing.assert_allclose(peaks["intensity array"], [8, 12])


def test_mzml_reader():
    from pyteomics import mzml

    data = BytesIO(
        b'<mzML xmlns="http://psi.hupo.org/ms/mzml" version="1.1.0">'
        b'<run id="smoke"><spectrumList count="1">'
        b'<spectrum id="scan=1" index="0" defaultArrayLength="0">'
        b'<cvParam cvRef="MS" accession="MS:1000511" name="ms level" value="2"/>'
        b'</spectrum></spectrumList></run></mzML>'
    )
    with mzml.MzML(data, use_index=False, retrieve_refs=False) as reader:
        spectrum = next(iter(reader))
    assert spectrum["id"] == "scan=1"
    assert spectrum["ms level"] == 2


def test_notebook_kernel(monkeypatch, tmp_path):
    import nbformat
    from nbclient import NotebookClient

    monkeypatch.setenv("IPYTHONDIR", str(tmp_path / "ipython"))
    notebook = nbformat.v4.new_notebook(
        cells=[
            nbformat.v4.new_code_cell(
                "import sys\nimport numpy as np\n"
                "print(sys.prefix)\nprint(float(np.mean([1, 3])))"
            )
        ]
    )
    client = NotebookClient(notebook, timeout=30, kernel_name="python3")
    client.execute()
    assert notebook.cells[0].outputs[0].text.splitlines() == [sys.prefix, "2.0"]
