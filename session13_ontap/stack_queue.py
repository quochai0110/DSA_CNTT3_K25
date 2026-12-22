"""Câu 3 & Câu 4: Quản lý yêu cầu hỗ trợ với chức năng Hoàn tác / Làm lại."""


class QuanLyYeuCau:
    def __init__(self):
        self.ds_yeu_cau = []
        self._lich_su = []
        self._lam_lai = []

    def them_yeu_cau(self, ma):
        """Thêm mã yêu cầu vào cuối danh sách và ghi vào lịch sử."""
        self.ds_yeu_cau.append(ma)
        self._lich_su.append(("them", ma))
        # HOAN_THIEN (Câu 4c: xoá lịch sử làm lại khi có thao tác mới)
        self._lam_lai.clear()
        return True

    def xoa_yeu_cau(self, ma):
        # HOAN_THIEN (Câu 3b & Câu 4c)
        # if ma not in self.ds_yeu_cau:
        #     return False
        # index = self.ds_yeu_cau.index(ma)
        # return index
        try:
            index = self.ds_yeu_cau.index(ma)
        except:
            print("không tìm thấy mã")
        # có vị trí xóa trong danh sách yêu cầu
        self.ds_yeu_cau.pop(index)
        # lưu vào trong danh sách lịch sử
        self._lich_su.append(("xóa",ma, index))
        self._lam_lai.clear()
        return True

    def hoan_tac(self):
        # HOAN_THIEN (Câu 3c & Câu 4a)
        if self._lich_su is None:
            raise ValueError("Lịch sử rỗng")
        thao_tac = self._lich_su.pop()
        if thao_tac[0] =="them":
            self.ds_yeu_cau.pop()
        else:
            self.ds_yeu_cau.insert(thao_tac[2], thao_tac[1])
        self._lam_lai.append(thao_tac)
        return thao_tac[1]

    def lam_lai(self):
        # HOAN_THIEN (Câu 4b)
        pass
