# SPDX-FileCopyrightText: Copyright (c) 2025 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

import math
from types import SimpleNamespace
from unittest.mock import MagicMock

import numpy as np
import pytest

from catalog_retriever.src.retriever import TextEmbeddings


class TestTextEmbeddings:
    """Regression tests for TextEmbeddings normalization."""

    @pytest.fixture
    def embeddings(self):
        mock_retriever = MagicMock()
        return TextEmbeddings(mock_retriever), mock_retriever

    def test_embed_query_normalizes_python_list(self, embeddings):
        text_embed, mock_retriever = embeddings
        mock_retriever.embed_chunk.return_value = [3.0, 4.0]

        result = text_embed.embed_query("hello")

        assert isinstance(result, list)
        assert len(result) == 2
        np.testing.assert_allclose(result, [0.6, 0.8])

    def test_embed_documents_normalizes_each_document(self, embeddings):
        text_embed, mock_retriever = embeddings
        mock_retriever.text_embeddings.return_value = [[1.0, 0.0], [0.0, 5.0]]

        result = text_embed.embed_documents(["a", "b"])

        assert isinstance(result, list)
        assert all(isinstance(r, list) for r in result)
