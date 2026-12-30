"""Shared domain constants and enums (single source of truth across src/)."""

from enum import StrEnum

# PostgreSQL full-text search configuration for the English MVP corpus.
FTS_LANGUAGE = "english"

# Vector dimension for OpenAI text-embedding-3-small.
EMBEDDING_DIMENSIONS = 1536


class ContentType(StrEnum):
    """Kind of content stored in a chunk."""

    TEXT = "text"
    TABLE = "table"


class DocType(StrEnum):
    """Supported B2B contract types in the MVP corpus."""

    NDA = "nda"
    SLA = "sla"
    DPA = "dpa"
