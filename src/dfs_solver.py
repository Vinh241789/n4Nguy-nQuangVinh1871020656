from src.core_logic import get_start_goal, get_neighbors, print_maze_with_path

def dfs(maze):
    start, goal = get_start_goal(maze)
    stack = [(start, [start])]
    visited = set([start])
    max_stack_size = 1

    while stack:
        current, path = stack.pop()
        max_stack_size = max(max_stack_size, len(stack))

        if current == goal:
            print("Đã tìm thấy đường đi!")
            print_maze_with_path(maze, path, len(visited))
            print(f"📊 Thống kê DFS:")
            print(f"   - Tổng ô duyệt: {len(visited)}")
            print(f"   - Độ sâu tối đa của stack: {max_stack_size}")
            return path

        for neighbor in get_neighbors(maze, current):
            if neighbor not in visited:
                visited.add(neighbor)
                stack.append((neighbor, path + [neighbor]))

    print("Không tìm thấy đường đi!")
    print(f"📊 Thống kê DFS:")
    print(f"   - Tổng ô duyệt: {len(visited)}")
    print(f"   - Độ sâu tối đa của stack: {max_stack_size}")
    return None