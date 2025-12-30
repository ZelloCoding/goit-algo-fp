# main.py
import task1_linked_list as t1
import task2_pythagoras_tree as t2
import task3_dijkstra as t3
import task4_heap_visual as t4
import task5_tree_traversal_visual as t5
import task6_greedy_dp as t6
import task7_monte_carlo as t7

# Task 1 example
print("Task 1: Linked List")
ll = t1.LinkedList()
for val in [3,1,4,2]:
    ll.append(val)
print("Original list:")
ll.print_list()
ll.reverse()
print("Reversed list:")
ll.print_list()
ll.sort()
print("Sorted list:")
ll.print_list()

# Task 2 example
# t2.main(level=5)  # Uncomment to visualize fractal tree

# Task 3 example
print("\nTask 3: Dijkstra")
g = t3.Graph()
g.add_edge('A','B',1)
g.add_edge('A','C',4)
g.add_edge('B','C',2)
g.add_edge('B','D',5)
g.add_edge('C','D',1)
distances = g.dijkstra('A')
print(distances)

# Task 4 example
root = t4.Node(10)
root.left = t4.Node(5)
root.right = t4.Node(15)
t4.draw_tree(root)

# Task 5 example
root5 = t5.Node(10)
root5.left = t5.Node(5)
root5.right = t5.Node(15)
print("BFS visual:")
t5.bfs_visual(root5)
print("DFS visual:")
# t5.dfs_visual(root5)  # Uncomment to visualize DFS

# Task 6 example
items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}
budget = 100
chosen_greedy, cost_greedy, cal_greedy = t6.greedy_algorithm(items, budget)
print("\nTask 6: Greedy algorithm")
print(chosen_greedy, cost_greedy, cal_greedy)
chosen_dp, cost_dp, cal_dp = t6.dynamic_programming(items, budget)
print("DP algorithm")
print(chosen_dp, cost_dp, cal_dp)

# Task 7 example
print("\nTask 7: Monte Carlo Dice")
probabilities = t7.monte_carlo_dice_simulation(100000)
print(probabilities)
