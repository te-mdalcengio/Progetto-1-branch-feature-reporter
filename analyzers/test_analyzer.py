import pytest

from analyzers.naming_analyzer import NamingAnalyzer
from analyzers.quality_analyzer import QualityAnalyzer
from analyzers.type_analyzer import TypeAnalyzer

from models.tag import Tag
from models.tag_group import TagGroup


# -----------------------
# NamingAnalyzer
# -----------------------

def test_get_non_compliant_tags():
    tags = [
        Tag("folder/validName", "Int", 10, "Good", "2024-01-01"),   # camelCase ✓
        Tag("folder/Nome Strano!", "String", "x", "Bad", "2024-01-01"),  # non valido ✗
    ]


    analyzer = NamingAnalyzer(tags)
    result = analyzer.get_non_compliant_tags()

    assert len(result) == 1
    assert result[0]["path"] == "folder/Nome Strano!"
    
def test_debug():
    tags = [
        Tag("folder/validName", "Int", 10, "Good", "2024-01-01"),
        Tag("folder/Nome Strano!", "String", "x", "Bad", "2024-01-01"),
    ]
    analyzer = NamingAnalyzer(tags)
    result = analyzer.get_non_compliant_tags()
    print("result:", result)

def test_compliance_percentage():
    tags = [
        Tag("folder/validName", "Int", 10, "Good", "2024-01-01"),
        Tag("folder/Nome Strano!", "String", "x", "Bad", "2024-01-01")
    ]

    analyzer = NamingAnalyzer(tags)

    assert analyzer.compliance_percentage() == 50


# -----------------------
# QualityAnalyzer
# -----------------------

def test_global_stats():
    tags1 = [
        Tag("folder/validName", "Int", 1, "Good", "2024-01-01"),
        Tag("folder/Nome Strano!", "Int", 2, "Bad", "2024-01-01"),
    ]

    tags2 = [
        Tag("folder/bho", "Int", 3, "Unknown", "2024-01-01"),
    ]

    groups = [
        TagGroup("folder1", tags1),
        TagGroup("folder2", tags2),
    ]

    analyzer = QualityAnalyzer(groups)
    stats = analyzer.global_stats()

    assert stats["total"] == 3
    assert stats["good_pct"] == 33
    assert stats["bad_pct"] == 33
    assert stats["uncertain_pct"] == 33


def test_stats_by_folder():
    tags = [
        Tag("folder/validName", "Int", 1, "Good", "2024-01-01"),
        Tag("folder/Nome Strano!", "Int", 2, "Bad", "2024-01-01"),
    ]

    groups = [TagGroup("folder1", tags)]

    analyzer = QualityAnalyzer(groups)
    result = analyzer.stats_by_folder()

    assert result[0]["folder"] == "folder1"
    assert result[0]["total"] == 2


# -----------------------
# TypeAnalyzer
# -----------------------

def test_distribution():
    tags = [
        Tag("folder/validName", "Float", 1.0, "Good", "2024-01-01"),
        Tag("folder/Nome Strano!", "Int", 2, "Bad", "2024-01-01"),
        Tag("folder/bho", "Bool", True, "Good", "2024-01-01"),
    ]

    analyzer = TypeAnalyzer(tags)
    dist = analyzer.distribution()

    assert dist["Float"] == 1
    assert dist["Int"] == 1
    assert dist["Bool"] == 1


def test_distribution_pct():
    tags = [
        Tag("folder/validName", "Float", 1.0, "Good", "2024-01-01"),
        Tag("folder/Nome Strano!", "Float", 2.0, "Bad", "2024-01-01"),
    ]

    analyzer = TypeAnalyzer(tags)
    pct = analyzer.distribution_pct()

    assert pct["Float"] == "100 %"
    
    