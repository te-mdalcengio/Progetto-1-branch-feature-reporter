import pytest
from models.tag import Tag
from models.tag_group import TagGroup
from analyzers.naming_analyzer import NamingAnalyzer
"""
def test_is_healthy_true():
    t = Tag("Inverters/INV_01/PowerOutput", "float", 10, "Good", "2024")
    assert t.is_healthy() is True


def test_is_healthy_false():
    t = Tag("Inverters/INV_01/PowerOutput", "float", 10, "Bad", "2024")
    assert t.is_healthy() is False


def test_get_folder():
    t = Tag("Inverters/INV_01/PowerOutput", "float", 10, "Good", "2024")
    assert t.get_folder() == "Inverters"


def test_folder_property():
    t = Tag("Inverters/INV_01/PowerOutput", "float", 10, "Good", "2024")
    assert t.folder == "Inverters"


def test_device_name():
    t = Tag("Inverters/INV_01/PowerOutput", "float", 10, "Good", "2024")
    assert t.device_name == "INV_01"


def test_validate_name_camel_case():
    t = Tag("Inverters/INV_01/powerOutput", "float", 10, "Good", "2024")
    assert t.validate_name() is True


def test_validate_name_snake_case():
    t = Tag("Inverters/INV_01/power_output", "float", 10, "Good", "2024")
    assert t.validate_name() is True


def test_validate_name_invalid():
    t = Tag("Inverters/INV_01/Power_Output", "float", 10, "Good", "2024")
    assert t.validate_name() is False


def test_repr():
    t = Tag("Inverters/INV_01/PowerOutput", "float", 10, "Good", "2024")
    assert 'path="Inverters/INV_01/PowerOutput"' in repr(t)
    assert 'quality="Good"' in repr(t)
def test_is_healthy_should_fail():
    t = Tag("Inverters/INV_01/PowerOutput", "float", 10, "Bad", "2024")
    assert t.is_healthy() is True   # ❌ dovrebbe essere False


def test_get_folder_wrong():
    t = Tag("Inverters/INV_01/PowerOutput", "float", 10, "Good", "2024")
    assert t.get_folder() == "INV_01"   # ❌ folder è "Inverters"


def test_device_name_wrong():
    t = Tag("Inverters/INV_01/PowerOutput", "float", 10, "Good", "2024")
    assert t.device_name == "Inverters"   # ❌ device è "INV_01"


def test_validate_name_invalid_but_expect_true():
    t = Tag("Inverters/INV_01/Power-Output", "float", 10, "Good", "2024")
    assert t.validate_name() is True   # ❌ nome non valido


def test_validate_name_valid_but_expect_false():
    t = Tag("Inverters/INV_01/power_output", "float", 10, "Good", "2024")
    assert t.validate_name() is False   # ❌ invece è valido


def test_repr_wrong():
    t = Tag("Inverters/INV_01/PowerOutput", "float", 10, "Good", "2024")
    assert repr(t) == "Tag()"   # ❌ output diverso
    """
    
@pytest.fixture
def sample_group():
    tags = [
        Tag("Inverters/INV_01/PowerOutput",float,245.3,"Good","2024-1-15 10:23:44"),
        Tag("Inverters/INV_01/Status",bool,1,"Bad","2024-1-15 10:23:44"),
        Tag("Meters/MTR_01/EnergyTotal",float,15234.7,"Good","2024-1-15 10:23:44"),
        Tag("Meters/MTR_01/EnergyTotal",float,15234.7,"Bad","2024-1-15 10:23:44"),
    ]
    return TagGroup("A", tags)


# ---- TEST 1: bad quality tags ----
def test_bad_quality_tags(sample_group):
    bad = sample_group.get_bad_quality_tags()
    assert len(bad) == 2


# ---- TEST 2: health percentage ----
def test_health_percentage(sample_group):
    assert sample_group.health_percentage() == 50.0


# ---- TEST 3: stats ----
def test_stats(sample_group):
    stats = sample_group.get_stats()

    
    assert stats["total"] == 4
    assert stats["good"] == 2
    assert stats["bad"] == 2
    assert stats["uncertain"]==0
    assert stats["health_pct"] == 50.0


# ---- TEST 4: to_dict ----
def test_to_dict(sample_group):
    d = sample_group.to_dict()

    assert d["path"] == "A"
    assert d["tag_count"] == 4
    assert len(d["bad_quality_tags"]) == 2
    assert d["health_pct"] == 50.0