"""Phần 1 (AI-0): lịch sạc trong ngày có Hoàn tác và Làm lại."""
from ctdl import LinkedStack


class LichSac:
    def __init__(self):
        self.ds_lich = []              # biển số theo thứ tự lượt sạc
        self._lich_su = LinkedStack()  # thao tác đã làm, gần nhất ở đỉnh
        self._lam_lai = LinkedStack()  # thao tác vừa hoàn tác, chờ làm lại

    def dat_lich(self, bien_so):
        """Thêm bien_so vào cuối danh sách, ghi ("dat", bien_so).
        Đã có trong danh sách thì báo ValueError("Xe đã có lịch sạc"), không ghi gì."""
        found = False
        for i in self.ds_lich:
            if i==bien_so:
                found = True
                raise ValueError("Xe đã có lịch sạc")
        if found is False:
            self.ds_lich.append(bien_so)
            self._lich_su.push(("dat",bien_so))
            self._lam_lai.clear()


    def huy_lich(self, bien_so):
        """Bỏ bien_so khỏi danh sách, ghi ("huy", bien_so, vi_tri), trả True. Không có thì trả False."""
        found = False
        for i in self.ds_lich:
            if i==bien_so:
                found = True
                vi_tri = self.ds_lich.index(i)
                self.ds_lich.remove(i)
                self._lich_su.push(("huy",bien_so,vi_tri))
                self._lam_lai.clear()
                return True
        if found is False:
            return False

    def hoan_tac(self):
        """Bỏ thao tác gần nhất, đưa danh sách về trước thao tác đó, đẩy thao tác vào _lam_lai, trả biển số.
        Không có thì trả None."""
        if self._lich_su._size == 0:
            return None
        data = self._lich_su.pop()
        if data[0]=="dat":
            self.ds_lich.remove(data[1])
            self._lam_lai.push(data)
            return data[1]
        elif data[0]=="huy":
            self.ds_lich.insert(data[2],data[1])
            self._lam_lai.push(data)
            return data[1]
                

    def lam_lai(self):
        """Làm lại thao tác ở đỉnh _lam_lai, ghi lại vào _lich_su, trả biển số. Không có thì trả None."""
        if self._lam_lai._size==0:
            return None
        data = self._lam_lai.pop()
        if data[0]=="dat":
            self.ds_lich.append(data[1])
            self._lich_su.push(data)
            return data[1]
        elif data[0]=="huy":
            self.ds_lich.remove(data[1])
            self._lich_su.push(data)
            return data[1]
