import random
import  pytest


@pytest.mark.ut
def test_rerun():
    x = random.randint(0,9)

    assert x >= 5