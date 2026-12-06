import pytest

from disk_graph import Graph

@pytest.mark.e2e
def test_dfs_direct_graph(case: tuple[dict[str, list[tuple[int, int]]], list[int]], metadata: dict[str, str], default_teardown: None):
    data, output = case
    name = metadata['scenario']
    _ = default_teardown

    test_graph = Graph(name)

    for edge in data["edges"]:
        _ = test_graph.createNode({"id": edge[0]}).connect({"id": edge[1]})
    
    dfs_traversal: list[int] = []
    root = test_graph.getNode(pk=0)
    assert root is not None
    for node in test_graph.dfsGenerator(root=root):
        pk = node.value().get("id")
        assert isinstance(pk, int)
        dfs_traversal.append(pk)

    assert dfs_traversal == output, "undirected graph should be traversed in dfs order"