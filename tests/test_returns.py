import pytest

from sphinxify import process_doc


@pytest.mark.parametrize(
    "source, expected",
    [
        ("@return -1 if missing.", "-1 if missing."),
        (r"\returns +1 on success.", "+1 on success."),
        ("@return {@code -1} if missing.", "``-1`` if missing."),
        (r"\return (x, y)", "(x, y)"),
        ("@return\n-1 if missing.", "-1 if missing."),
        # Zstandard's lib/zdict.h uses @return: in ZDICT_trainFromBuffer.
        ("@return: size of dictionary", "size of dictionary"),
    ],
)
def test_return_description(source, expected):
    rendered = process_doc(f"Find an item.\n{source}")
    assert rendered == f"Find an item.\n\n:returns: {expected}"


def test_return_prefix_is_not_a_directive():
    assert process_doc("@returnValue is a name.") == "@returnValue is a name."
