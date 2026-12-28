# Student: Min Thu Kha | Student ID: 6705140031
from datetime import date
from unittest.mock import patch

from date_utils import current_year


def test_current_year_uses_controlled_date():
    with patch("date_utils.date") as mocked_date:
        mocked_date.today.return_value = date(2026, 12, 27)
        assert current_year() == 2026
