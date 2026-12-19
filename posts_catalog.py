"""Unified ordered catalog importing newest-first engineering & data showcases."""

from catalog_batch_new import NEW_POSTS
from catalog_batch_data import DATA_POSTS

POSTS: list[dict] = NEW_POSTS + DATA_POSTS
