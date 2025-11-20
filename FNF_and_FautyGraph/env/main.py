import sys
from app.process_data import read_file
from app.solve import *
from app.graph_graph import graph

def main():
    if len(sys.argv)==2:
        eq, A, w = read_file(sys.argv[1])
    else:
        eq, A, w = read_file("data.csv")
    D, I, FNF, G = calculate_solution(eq, w)
    graph(G, w)

if __name__ == '__main__':
    main()