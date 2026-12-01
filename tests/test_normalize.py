import sys

sys.path.insert(0, "src")
from normalize import remove_diacritics, normalize_letters, normalize

def test_tatweel_removed():
    text = "ا" + chr(1600) + "ل"
    assert remove_diacritics(text) == "ال"


def test_alef_variants():
    assert normalize_letters("أحمد") == "احمد"
    assert normalize_letters("إلى") == "الي"
    assert normalize_letters("آمن") == "امن"


def test_alef_maqsura():
    assert normalize_letters("مستشفى") == "مستشفي"


def test_extra_spaces():
    assert normalize("  العمل   في   السعودية ") == "العمل في السعودية"


def test_empty_string():
    assert normalize("") == ""
def test_remove_diacritics_basic():
    assert len(remove_diacritics("الْعَمَلُ")) == 5


def test_normalize_full_pipeline():
    assert normalize("أَحْمَدُ إِلَى المُسْتَشْفَى") == "احمد الي المستشفي"


def test_idempotent():
    once = normalize("الْعَمَلُ فِي السُّعُودِيَّةِ")
    assert normalize(once) == once


def test_plain_text_unchanged():
    assert normalize("المادة 5") == "المادة 5"


def test_teh_marbuta_kept():
    assert normalize("المَادَّةُ") == "المادة"