# pylint: skip-file

from datetime import datetime
from unittest.mock import Mock, patch
from blockbuster_oop import Video, Customer, VideoStore, VendingMachine, Rental,  DVD
import pytest


def test_customer_name():
    john = Customer('John', 'Smith', '1980-01-24')
    assert john.name == 'John Smith'


def test_video_runtime_0():
    with pytest.raises(ValueError):
        Video("Iron Man", 2008, 0)


def test_video_title_length_0():
    with pytest.raises(ValueError):
        Video("", 2008, 126)


@patch("blockbuster_oop.datetime")
def test_customer_get_age_year_before(mock_datetime):
    mock_now = datetime(2025, 7, 10)
    mock_datetime.now.return_value = mock_now

    # Make sure that strptime still functions correctly
    mock_datetime.strptime.side_effect = lambda *args, **kwargs: datetime.strptime(
        *args, **kwargs)

    john = Customer('John', 'Smith', '2003-09-10')
    assert john.get_age() == 21


@patch("blockbuster_oop.datetime")
def test_customer_get_age_year_after(mock_datetime):
    mock_now = datetime(2025, 7, 10)
    mock_datetime.now.return_value = mock_now

    # Make sure that strptime still functions correctly
    mock_datetime.strptime.side_effect = lambda *args, **kwargs: datetime.strptime(
        *args, **kwargs)

    john = Customer('John', 'Smith', '2004-09-10')
    assert john.get_age() == 20


@patch("blockbuster_oop.datetime")
def test_customer_get_age_month_before(mock_datetime):
    mock_now = datetime(2025, 7, 10)
    mock_datetime.now.return_value = mock_now

    # Make sure that strptime still functions correctly
    mock_datetime.strptime.side_effect = lambda *args, **kwargs: datetime.strptime(
        *args, **kwargs)

    john = Customer('John', 'Smith', '2003-06-10')
    assert john.get_age() == 22


@patch("blockbuster_oop.datetime")
def test_customer_get_age_month_after(mock_datetime):
    mock_now = datetime(2025, 7, 10)
    mock_datetime.now.return_value = mock_now

    # Make sure that strptime still functions correctly
    mock_datetime.strptime.side_effect = lambda *args, **kwargs: datetime.strptime(
        *args, **kwargs)

    john = Customer('John', 'Smith', '2003-08-10')
    assert john.get_age() == 21


@patch("blockbuster_oop.datetime")
def test_customer_get_age_day_before(mock_datetime):
    mock_now = datetime(2025, 7, 10)
    mock_datetime.now.return_value = mock_now

    # Make sure that strptime still functions correctly
    mock_datetime.strptime.side_effect = lambda *args, **kwargs: datetime.strptime(
        *args, **kwargs)

    john = Customer('John', 'Smith', '2003-07-09')
    assert john.get_age() == 22


@patch("blockbuster_oop.datetime")
def test_customer_get_age_day_after(mock_datetime):
    mock_now = datetime(2025, 7, 10)
    mock_datetime.now.return_value = mock_now

    # Make sure that strptime still functions correctly
    mock_datetime.strptime.side_effect = lambda *args, **kwargs: datetime.strptime(
        *args, **kwargs)

    john = Customer('John', 'Smith', '2003-07-12')
    assert john.get_age() == 21


@patch("blockbuster_oop.datetime")
def test_customer_check_age_13(mock_datetime):
    mock_now = datetime(2025, 7, 10)
    mock_datetime.now.return_value = mock_now

    # Make sure that strptime still functions correctly
    mock_datetime.strptime.side_effect = lambda *args, **kwargs: datetime.strptime(
        *args, **kwargs)

    with pytest.raises(ValueError):
        Customer('John', 'Smith', '2012-07-09')


@patch("blockbuster_oop.datetime")
def test_customer_check_age_12(mock_datetime):
    mock_now = datetime(2025, 7, 10)
    mock_datetime.now.return_value = mock_now

    # Make sure that strptime still functions correctly
    mock_datetime.strptime.side_effect = lambda *args, **kwargs: datetime.strptime(
        *args, **kwargs)

    with pytest.raises(ValueError):
        Customer('John', 'Smith', '2013-07-09')


@patch("blockbuster_oop.datetime")
def test_customer_check_age_14(mock_datetime):
    mock_now = datetime(2025, 7, 10)
    mock_datetime.now.return_value = mock_now

    # Make sure that strptime still functions correctly
    mock_datetime.strptime.side_effect = lambda *args, **kwargs: datetime.strptime(
        *args, **kwargs)

    assert Customer('John', 'Smith', '2011-07-09')


def test_find_video_by_title_true():
    v1 = Video("Iron Man", 2008, 126)
    v2 = Video("Iron Man 2", 2010, 124)
    video_store = VideoStore([v1, v2])

    assert isinstance(video_store.find_video_by_title("Iron Man"), Video)


def test_find_video_by_title_false():
    v1 = Video("Iron Man", 2008, 126)
    v2 = Video("Iron Man 2", 2010, 124)
    video_store = VideoStore([v1, v2])

    with pytest.raises(ValueError):
        video_store.find_video_by_title("Iron")


def test_is_available_true():
    v1 = Video("Iron Man", 2008, 126)
    v2 = Video("Iron Man 2", 2010, 124)
    video_store = VideoStore([v1, v2])

    assert video_store.is_available(v1.title)


def test_is_available_false():
    v1 = Video("Iron Man", 2008, 126)
    v2 = Video("Iron Man 2", 2010, 124)
    video_store = VideoStore([v1, v2])

    video_store.availability[v1.title] = False

    assert video_store.is_available(v1.title) == False


def test_is_available_false_2():
    v1 = Video("Iron Man", 2008, 126)
    v2 = Video("Iron Man 2", 2010, 124)
    video_store = VideoStore([v1, v2])

    with pytest.raises(ValueError):
        video_store.is_available("Iron Man 3")


def test_rent_video_is_rental():
    v1 = Video("Iron Man", 2008, 126)
    v2 = Video("Iron Man 2", 2010, 124)
    video_store = VideoStore([v1, v2])
    customer = Customer('John', 'Smith', '2000-07-09')

    assert isinstance(video_store.rent_video("Iron Man", customer), Rental)


@patch("blockbuster_oop.datetime")
def test_rent_video_due_date(mock_datetime):
    mock_now = datetime(2025, 6, 10)
    mock_datetime.now.return_value = mock_now

    # Make sure that strptime still functions correctly
    mock_datetime.strptime.side_effect = lambda *args, **kwargs: datetime.strptime(
        *args, **kwargs)

    v1 = Video("Iron Man", 2008, 126)
    v2 = Video("Iron Man 2", 2010, 124)
    video_store = VideoStore([v1, v2])
    customer = Customer('John', 'Smith', '2000-07-09')

    assert video_store.rent_video(
        "Iron Man", customer).due_date == datetime(2025, 6, 24)
