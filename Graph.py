class Graph:
    """
    Abstract base class for Graphs.
    """

    def __init__(self, V=(), E=()):
        """
        Raise an error because you should not be able to call this class directly.
        """
        raise NotImplementedError("This is an abstract class")
     
    def is_connected(self, v1, v2):
        """
        Check if there is a path between v1 and v2 using BFS.
        """
        # BFS algorithm to check connectivity
        visited = set()
        queue = [v1]

        while queue:
        # 1. Pop the first vertex from the queue
            current = queue.pop(0)
            # 2. If it is the target vertex, return True
            if current == v2:
                return True
            visited.add(current)
            # 3. If it has already been visited, skip it
            for neighbor in list(self.nbrs(current)):
                # 4. If it has not been visited, add it to the queue
                if neighbor not in visited:
                    queue.append(neighbor)
        # 5. If the queue is empty and we haven't found the target, return False
        return False

    def bfs(self, v):
        """
        Perform a breadth-first search starting from vertex v.
        Returns a tree where each vertex points to its parent.
        """
        from queue import Queue
        # BFS algorithm to find the shortest path tree
        tree = {v: None}
        q = Queue()
        q.put(v)
        while not q.empty():
            current = q.get()
            for neighbor in list(self.nbrs(current)):
                if neighbor not in tree:
                    tree[neighbor] = current
                    q.put(neighbor)
        return tree

    def shortest_path(self, v1, v2):
        """
        Find the Shortest path using the BFS algorithm
        between two vertices v1 and v2.
        """
        #using BFS algorithm to find the shortest path
        tree = self.bfs(v1) 
        #if what we are looking for is not there
        if v2 not in tree: 
            raise ValueError
        
        else:
            path = [v2] 
            while tree[v2] != None: 
                connection = tree[v2] 
                path.append(connection) 
                v2 = connection 

        # Reverse the path to get the correct order
        path = path[::-1]
        return path

    def count_trees(self):
        """
        Count the number of connected components in the graph.
        Returns a list of trees and the number of trees.
        """
        visited = set()
        trees = []

        for v in self:
            if v not in visited:
                tree = self.bfs(v)
                trees.append(tree)
                visited.update(tree.keys())

        return trees, len(trees)

class AdjacencySetGraph(Graph):
    """
    A graph represented as an adjacency set.
    Each vertex has a set of neighbors.
    """

    def __init__(self, V=[], E=[]):
        """
        Initialize the graph with vertices V and edges E.
        V is a list of vertices and E is a list of edges (tuples).
        """
        self._neighbors = {}
        for v in V:
            self.add_vertex(v)
        for edge in E:
            self.add_edge(edge)

    def __iter__(self):
        """
        Return an iterator over the vertices of the graph.
        """
        return iter(self._neighbors)

    def add_vertex(self, v):
        """
        Add a vertex to the graph.
        If the vertex already exists, do nothing.
        """
        if v not in self._neighbors:
            self._neighbors[v] = set()

    def add_edge(self, e):
        """
        Add an edge to the graph.
        The edge is a tuple (u, v) where u and v are vertices.
        """
        u, v = e
        self._neighbors[u].add(v)
        self._neighbors[v].add(u)

    def nbrs(self, v):
        """
        Return the neighbors of vertex v.
        """
        return iter(self._neighbors[v])

class EdgeSetGraph(Graph):
    """
    A graph represented as an edge set.
    Each edge is a tuple (u, v) where u and v are vertices.
    """

    def __init__(self, V=[], E=[]):
        """
        Initialize the graph with vertices V and edges E.
        V is a list of vertices and E is a list of edges (tuples).
        """

        self._V = set()
        self._E = set()
        for v in V:
            self.add_vertex(v)
        for e in E:
            self.add_edge(e)

    def __iter__(self):
        """
        Return an iterator over the vertices of the graph.
        """

        return iter(self._V)

    def add_vertex(self, v):
        """
        Add a vertex to the graph.
        """

        self._V.add(v)

    def add_edge(self, e):
        """
        Add an edge to the graph.
        The edge is a tuple (u, v) where u and v are vertices.
        """

        u, v = e
        self._E.add((u, v))
        self._E.add((v, u))
        self._V.add(u)
        self._V.add(v)

    def nbrs(self, v):
        """
        Return the neighbors of vertex v.
        """
        
        return {w for (u, w) in self._E if u == v}
