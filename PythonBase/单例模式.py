import threading

class Singleton:
    _instance = None # 创建一个示例容器
    _lock = threading.Lock()  # 创建一把锁

    def __new__(cls, *args, **kwargs):
        # 第一重检查：如果实例已存在，直接返回，避免每次加锁影响性能
        if cls._instance is None:
            with cls._lock:  # 获取锁，确保同一时间只有一个线程能进入
                # 第二重检查：防止多个线程同时通过第一重检查后重复创建
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, value=None):
        # 防止 __init__ 被多次调用（可选，视需求而定）
        if not hasattr(self, 'initialized'):
            self.value = value
            self.initialized = True

# 测试
def create_singleton():
    s = Singleton(value="test")
    print(f"线程 {threading.current_thread().name} 创建的实例 ID: {id(s)}")

if __name__ == '__main__':
    threads = []
    for i in range(10):
        t = threading.Thread(target=create_singleton, name=f"Thread-{i}")
        threads.append(t)
        t.start()
    
    for t in threads:
        t.join()
