"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
import timeit
from collections import deque
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    """Với từng n: dựng sẵn (không tính giờ) list, LinkedQueue, deque có n phần tử; đo (ms) việc lấy hết
    từ đầu bằng pop(0), dequeue(), popleft() (mỗi cách đo 1 lần bằng timeit, number=1).
    Trả về list bộ (n, ms_list, ms_linked, ms_deque), mỗi số làm tròn 1 chữ số thập phân."""
    ket_qua = []
    for n in cac_n:
        ds_list = []
        for i in range(n):
            ds_list.append(i)
        def lay_het_list():
            while len(ds_list)>0:
                ds_list.pop(0)
        t_list = timeit.timeit(lay_het_list, number=1)
        ms_list = round(t_list*1000, 1)
        ds_linked = LinkedQueue()
        for i in range(n):
            ds_linked.enqueue(i)
        def lay_het_linked():
            while ds_linked.is_empty() is False:
                ds_linked.dequeue()
        t_linked = timeit.timeit(lay_het_linked, number=1)
        ms_linked = round(t_linked*1000, 1)
        ds_deque = deque()
        for i in range(n):
            ds_deque.append(i)
        def lay_het_deque():
            while len(ds_deque)>0:
                ds_deque.popleft()
        t_deque = timeit.timeit(lay_het_deque, number=1)
        ms_deque = round(t_deque*1000, 1)
        ket_qua.append((n,ms_list,ms_linked,ms_deque))
    return ket_qua
