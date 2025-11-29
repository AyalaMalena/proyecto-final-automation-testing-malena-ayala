import pytest
from utils.driver_factory import get_driver
from utils.helpers import take_screenshot

@pytest.fixture
def driver(request):
    driver = get_driver()
    yield driver
    if request.node.rep_call.failed:
        take_screenshot(driver, f"{request.node.name}.png")
    driver.quit()

def pytest_runtest_makereport(item, call):
    if "driver" in item.fixturenames:
        outcome = yield
        rep = outcome.get_result()
        setattr(item, "rep_" + rep.when, rep)
