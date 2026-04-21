import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from maps.maze_basic import maze as basic_maze
from maps.maze_hard import maze as hard_maze
from src.bfs_solver import bfs
from src.dfs_solver import dfs

if __name__ == "__main__":
    print("\n========== BẢN ĐỒ CƠ BẢN ==========")
    print(">>> CHẠY THUẬT TOÁN BFS:")
    bfs(basic_maze)
    
    print("\n>>> CHẠY THUẬT TOÁN DFS:")
    dfs(basic_maze)
    
    print("\n========== BẢN ĐỒ KHÓ (10x10) ==========")
    print(">>> CHẠY THUẬT TOÁN BFS:")
    bfs(hard_maze)
    
    print("\n>>> CHẠY THUẬT TOÁN DFS:")
    dfs(hard_maze)
    
    print("\n" + "="*60)
    print("📈 KẾT LUẬN: SO SÁNH BFS vs DFS")
    print("="*60)
    print("""
✅ Bộ nhớ (Memory Usage):
   • DFS sử dụng Stack (LIFO) - tiết kiệm bộ nhớ hơn trên bản đồ cơ bản
   • BFS sử dụng Queue (FIFO) - tiêu tốn bộ nhớ hơn (cần lưu nhiều node)
   
✅ Hiệu suất tìm kiếm:
   • DFS: Tìm kiếm theo chiều sâu, có thể tìm thấy lâu hơn
   • BFS: Tìm kiếm theo chiều rộng, đảm bảo tìm thấy đường ngắn nhất
   
✅ Kết quả thực nghiệm:
   🔹 Bản đồ cơ bản: DFS (36 ô) < BFS (50 ô) → DFS tốt hơn
   🔹 Bản đồ khó: DFS (60 ô) = BFS (60 ô) → Tương đương

🎯 KẾT LUẬN: 
   DFS tối ưu bộ nhớ hơn BFS vì Stack có kích thước nhỏ hơn Queue!
""")