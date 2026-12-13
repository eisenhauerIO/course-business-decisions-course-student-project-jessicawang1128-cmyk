"""Smoke tests to verify required packages can be imported."""


def test_import_dependencies():
    """Verify that the project's dependencies are available."""
    import matplotlib.pyplot
    import numpy
    import pandas
    import seaborn
    from sklearn.linear_model import LogisticRegression

    assert numpy is not None
    assert pandas is not None
    assert matplotlib.pyplot is not None
    assert seaborn is not None
    assert callable(LogisticRegression)
