import pytest

from app.graph.builder import build_graph
from app.graph.checkpointer import make_checkpointer


@pytest.mark.asyncio
async def test_build_graph_compiles_with_eight_nodes():
    async with make_checkpointer(":memory:") as checkpointer:
        graph = build_graph(checkpointer)
        nodes = [n for n in graph.nodes if n != "__start__"]
        assert len(nodes) == 8
        for name in (
            "router",
            "converse",
            "feedback",
            "outline",
            "document",
            "finalize",
            "chinese_prevent",
            "persist_version",
        ):
            assert name in nodes
