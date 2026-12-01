import sys

sys.path.insert(0, "src")
from chunk import chunk_text


def test_short_text_one_chunk():
    assert chunk_text("نص قصير") == ["نص قصير"]


def test_long_text_chunk_count():
    assert len(chunk_text("a" * 2000)) == 3


def test_max_length_respected():
    chunks = chunk_text("a" * 5000)
    assert all(len(c) <= 800 for c in chunks)


def test_overlap():
    text = "".join(str(i % 10) for i in range(2000))
    chunks = chunk_text(text)
    assert chunks[0][-100:] == chunks[1][:100]