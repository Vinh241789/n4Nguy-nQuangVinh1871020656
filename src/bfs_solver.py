from collections import deque
from src.core_logic import get_start_goal, get_neighbors, print_maze_with_path

def bfs(maze):
    start, goal = get_start_goal(maze)
    queue = deque([(start, [start])])
    visited = set([start])
    max_queue_size = 1

    while queue:
        current, path = queue.popleft()
        max_queue_size = max(max_queue_size, len(queue))

        if current == goal:
            print("Đã tìm thấy đường đi!")
            print_maze_with_path(maze, path, len(visited))
            print(f"📊 Thống kê BFS:")
            print(f"   - Tổng ô duyệt: {len(visited)}")
            print(f"   - Kích thước tối đa của queue: {max_queue_size}")
            return path

        for neighbor in get_neighbors(maze, current):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    print("Không tìm thấy đường đi!")
    print(f"📊 Thống kê BFS:")
    print(f"   - Tổng ô duyệt: {len(visited)}")
    print(f"   - Kích thước tối đa của queue: {max_queue_size}")
    return None