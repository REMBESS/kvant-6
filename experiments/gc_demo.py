import gc
import weakref


class Node:
    def __init__(self):
        self.next = None


gc.disable()

try:
    a = Node()
    b = Node()

    a.next = b
    b.next = a

    w = weakref.ref(a)

    del a, b

    print('До сборки узел жив:', w() is not None)

    gc.collect()

    print('После сборки узел жив:', w() is not None)

finally:
    gc.enable()