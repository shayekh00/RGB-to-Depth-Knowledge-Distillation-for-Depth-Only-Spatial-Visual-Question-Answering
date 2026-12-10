"""The teacher's input view is part of a cache's identity (depth-input-teacher control)."""
import pytest

from distillation.build_teacher_cache import teacher_view_fields
from distillation.cache import CacheKey

BASE = {"dataset_version": "v", "split": "train", "teacher_model": "t", "precision": "bfloat16",
        "signal_kind": "topk_logits", "top_k": 4096, "temperature": 1.0}


def test_rgb_view_is_the_historical_field_so_existing_digests_are_unchanged():
    assert teacher_view_fields("rgb") == {"rgb_transform": "PIL RGB, processor default resize"}
    legacy = CacheKey({**BASE, "rgb_transform": "PIL RGB, processor default resize"})
    assert CacheKey({**BASE, **teacher_view_fields("rgb")}).digest() == legacy.digest()


def test_depth_view_is_a_different_cache_and_uses_depth_transform():
    fields = teacher_view_fields("depth", "replicated")
    assert set(fields) == {"depth_transform"}
    assert CacheKey({**BASE, **fields}).digest() != CacheKey({**BASE, **teacher_view_fields("rgb")}).digest()


def test_depth_representation_enters_the_digest():
    assert (CacheKey({**BASE, **teacher_view_fields("depth", "replicated")}).digest()
            != CacheKey({**BASE, **teacher_view_fields("depth", "gradient")}).digest())


def test_unknown_view_is_refused():
    with pytest.raises(ValueError):
        teacher_view_fields("thermal")
