import pytest

from sphinxify import Doc, process_doc


@pytest.mark.parametrize("directive", ["@param", r"\param"])
@pytest.mark.parametrize("direction", ["[in]", "[out]", "[in,out]", " [in, out]"])
def test_param_direction(directive, direction):
    text = f"{directive}{direction} status Error status."
    assert process_doc(text) == "\n\n:param status: Error status."


def test_mixed_params_with_continuation():
    doc = Doc.from_comment(
        "@param[in] handle Port to use.\n"
        "@param[out] status Error status.\n"
        "Zero on success.\n"
        "@param input Regular parameter."
    )
    assert [param.name for param in doc.params] == ["handle", "status", "input"]
    assert doc.params[1].lines == ["Error status.", "Zero on success."]
