# Student: Min Thu Kha | Student ID: 6705140031
import pytest


@pytest.fixture(params=["mobile", "tablet", "desktop"], ids=["phone", "tab", "pc"])
def device(request):
    return {"kind": request.param, "width": {"mobile": 390, "tablet": 768, "desktop": 1440}[request.param]}


def test_device_configuration_has_positive_width(device):
    assert device["width"] > 0
    assert device["kind"] in {"mobile", "tablet", "desktop"}
