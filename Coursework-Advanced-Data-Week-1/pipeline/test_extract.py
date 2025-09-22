from extract import is_matching_prefix, is_matching_extension


def test_is_matching_prefix_true():
    assert is_matching_prefix(["Test_"], "Test_Hello") is True


def test_is_matching_prefix_false():
    assert is_matching_prefix(["hello"], "Test_Hello") is False


def test_is_matching_extension_true():
    assert is_matching_extension(["txt"], "Test_Hello.txt") is True


def test_is_matching_extension_false():
    assert is_matching_extension(["json"], "Test_Hello.txt") is False
