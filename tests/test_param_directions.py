import pytest

from sphinxify import Doc, process_doc


def test_doxygen_param_directions():
    comment = """/**
     * Read a value.
     * @param[in] port Port to read.
     * @param[out] status -1 on error.
     * @return The value.
     */"""
    doc = Doc.from_comment(comment)

    assert [param.name for param in doc.params] == ["port", "status"]
    assert doc.get_param("status") is doc.params[1]
    assert str(doc) == (
        "Read a value.\n\n"
        ":param port:   Port to read.\n"
        ":param status: -1 on error.\n\n"
        ":returns: The value."
    )


@pytest.mark.parametrize(
    "direction", ["[in,out]", "[out, in]", "[in out]", "[inout]", "[outin]"]
)
def test_bidirectional_param(direction):
    comment = rf"\param {direction} data Buffer."
    assert process_doc(comment) == "\n\n:param data: Buffer."


def test_unnamed_directed_param():
    assert process_doc("@param[in] - Reserved.") == "\n\n:param -: Reserved."


@pytest.mark.parametrize("name", ["in", "out"])
def test_unbracketed_param_name(name):
    assert process_doc(f"@param {name} Value.") == f"\n\n:param {name}: Value."
