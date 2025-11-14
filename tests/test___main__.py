from io import StringIO
from unittest import TestCase

from src.main import run_check


class Test(TestCase):

    def test_run_check_output(self):
        run_check()
