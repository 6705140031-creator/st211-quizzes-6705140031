# Student: Min Thu Kha | Student ID: 6705140031
import os
import pytest


@pytest.mark.skip(reason="Demonstration: feature is not implemented in this exercise")
def test_future_export_feature():
    assert False


@pytest.mark.skipif(os.name == "nt", reason="This demonstration expects a POSIX environment")
def test_posix_path_separator():
    assert os.sep == "/"
