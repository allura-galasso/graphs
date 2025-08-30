import unittest
from Graph import AdjacencySetGraph, EdgeSetGraph, Graph

class GraphTestFactory:
    """
    A factory for creating graph test cases.
    This class provides a template for testing graph implementations.
    Subclasses should implement the setUp method to create a specific graph instance.
    """

    def setUp(self):
        """
        Set up the graph instance for testing.
        This method should be overridden by subclasses to create a specific graph instance.
        """
        # This will be overridden by subclasses
        self.graph = None

    def test_add_vertex_and_edge(self):
        """
        Test adding a vertex and an edge to the graph.
        This test checks if the vertex and edge are added correctly.
        """

        self.graph.add_vertex('A')
        self.graph.add_vertex('B')
        self.graph.add_edge(('A', 'B'))
        self.assertIn('B', list(self.graph.nbrs('A')))
        self.assertIn('A', list(self.graph.nbrs('B')))

    def test_is_connected_simple(self):
        """
        Test if the graph is connected between two vertices.
        This test checks if the graph correctly identifies connected vertices.
        """

        V = {'A', 'B', 'C'}
        E = {('A', 'B')}
        g = self.graph_ds(V, E)
        self.assertTrue(g.is_connected('A', 'B'))
        self.assertFalse(g.is_connected('A', 'C'))

    def test_is_connected_cycle(self):
        """
        Test if the graph is connected in a cycle.
        This test checks if the graph correctly identifies connected vertices in a cycle.
        """

        V = {'A', 'B', 'C'}
        E = {('A', 'B'), ('B', 'C'), ('C', 'A')}
        g = self.graph_ds(V, E)
        self.assertTrue(g.is_connected('A', 'C'))

    def test_bfs(self):
        """
        Test the breadth-first search (BFS) algorithm.
        This test checks if the BFS algorithm correctly finds the shortest path tree.
        """

        V = {'A', 'B', 'C', 'D', 'E'}
        E = {('A', 'B'), ('A', 'C'), ('C', 'D'), ('D', 'E')}
        g = self.graph_ds(V, E)
        tree = g.bfs('A')
        dist_from_A_expected = {'A': 0, 'B': 1, 'C': 1, 'D': 2, 'E': 3}
        dist_from_A_actual = {}

        # Calculate the distance from A to each node in the tree
        # and compare with the expected distances

        for node in tree:
            distance = 0
            current = node
            while tree[current] is not None:
                current = tree[current]
                distance += 1
            dist_from_A_actual[node] = distance
        self.assertEqual(dist_from_A_actual, dist_from_A_expected)

    def test_count_trees(self):
        """
        Test counting the number of trees in the graph.
        This test checks if the graph correctly counts the number of connected components.
        """

        V = {'A', 'B', 'C', 'D', 'E'}
        E = {('A', 'B'), ('B', 'C'), ('D', 'E')}
        g = self.graph_ds(V, E)
        trees, count = g.count_trees()
        self.assertEqual(count, 2)
        tree_nodes = [set(tree.keys()) for tree in trees]
        all_nodes = [set(['A', 'B', 'C']), set(['D', 'E'])]
        for nodes in all_nodes:
            self.assertIn(nodes, tree_nodes)

    def test_shortest_path(self):
        """
        Test finding the shortest path between two vertices.
        This test checks if the graph correctly finds the shortest path.
        """

        V = {'A', 'B', 'C', 'D', 'E'}
        E = {('A', 'B'), ('A', 'C'), ('C', 'D'), ('D', 'E')}
        g = self.graph_ds(V, E)
        path = g.shortest_path('A', 'E')
        self.assertEqual(path[0], 'A')
        self.assertEqual(path[-1], 'E')
        self.assertEqual(len(path) - 1, 3)  # 3 edges

        # Check if the path is valid
        for i in range(len(path)-1):
            self.assertTrue(
                (path[i], path[i+1]) in E or (path[i+1], path[i]) in E
            )

class TestAdjacencySetGraph(GraphTestFactory, unittest.TestCase):
    """
    Test case for the AdjacencySetGraph class.
    This class inherits from GraphTestFactory and implements the setUp method
    to create an instance of AdjacencySetGraph.
    """

    def setUp(self):
        self.graph = AdjacencySetGraph()
        self.graph_ds = AdjacencySetGraph

class TestEdgeSetGraph(GraphTestFactory, unittest.TestCase):
    """
    Test case for the EdgeSetGraph class.
    This class inherits from GraphTestFactory and implements the setUp method
    to create an instance of EdgeSetGraph.
    """

    def setUp(self):
        self.graph = EdgeSetGraph()
        self.graph_ds = EdgeSetGraph

class TestGraph(unittest.TestCase):
    """
    Test case for the Graph class.
    This class tests the abstract base class Graph.
    It checks if the Graph class raises a NotImplementedError when instantiated.
    """
    
    def test_graph_init_raises(self):
        with self.assertRaises(NotImplementedError):
            Graph()  # Should raise

if __name__ == "__main__":
    unittest.main()
