"""tu_dong_log — tự ghi log đầy đủ mỗi lần chạy

Cách dùng: đặt dòng này ở ĐẦU file, trước mọi code khác:

    import tu_dong_log

Không cần gọi hàm gì thêm. Chạy file bằng nút Run trong VS Code (hoặc
`py file.py`) là xong.

Log ghi tự động, không phụ thuộc bài viết kiểu gì:

  - thời điểm chạy, tên file, thời lượng, kết thúc OK hay lỗi
  - mọi thứ chương trình in ra (stdout)
  - mọi lỗi và traceback (stderr)
  - mọi lời nhắc input() và giá trị người dùng đã gõ
  - chương trình dừng bằng sys.exit(mã) thì ghi cả mã thoát

Mỗi lần chạy được thêm vào cuối file log, không xoá lần trước, nên so
sánh được nhiều lần chạy. Cấu trúc một lần chạy:

    ===== CHẠY 29-12-2026 14:32:05 · medium-03-3.py =====
    Nhập tuổi: << 30
    True
    ----- kết thúc: OK · 0.42s · 29-12-2026 14:32:06 -----

Nơi lưu log — giữ code/ sạch, không trộn .py với .log:

    code/29-12-2026/medium-03-3.py
      -> logs/29-12-2026/medium-03-3.log

Thư mục log tự tạo nếu chưa có.

Lưu ý:
- Đây là file công cụ dùng chung. Không sửa, chỉ import.
- Mỗi thư mục trong code/ có một bản sao dạng hard link về file gốc
  D:\\User\\Learning\\python\\tu_dong_log.py, nên sửa gốc là mọi bản sao đổi theo.
- Tạo bản sao cho thư mục mới:  .\\tao_log_helper.ps1 code\\<ngày>
"""

import atexit
import builtins
import sys
import time
import traceback
from datetime import datetime
from pathlib import Path

_LOG = None
_THOI_DIEM_BAT_DAU = time.monotonic()
_LUC_BAT_DAU = datetime.now()
_TRANG_THAI = "OK"
_INPUT_GOC = builtins.input
_EXIT_GOC = sys.exit


def _dinh_dang_thoi_gian(moc):
    return moc.strftime("%d-%m-%Y %H:%M:%S")


def _ghi_log(chuoi):
    """Ghi thẳng vào file log, không qua màn hình."""
    if _LOG is None:
        return
    _LOG.write(chuoi)
    _LOG.flush()


class _Tee:
    """Chuyển mọi thứ ra hai nơi: màn hình và file log."""

    def __init__(self, man_hinh, tep):
        self._man_hinh = man_hinh
        self._tep = tep

    def write(self, data):
        try:
            self._man_hinh.write(data)
        except UnicodeEncodeError:
            # Console Windows (cp1252) không in được tiếng Việt khi output bị
            # chuyển hướng. Chỉ dòng đó bị thay ký tự, file log vẫn đủ dấu.
            encoding = getattr(self._man_hinh, "encoding", None) or "utf-8"
            self._man_hinh.write(data.encode(encoding, "replace").decode(encoding, "replace"))
        self._tep.write(data)
        self._tep.flush()
        return len(data)

    def flush(self):
        try:
            self._man_hinh.flush()
        except Exception:
            pass
        self._tep.flush()

    def __getattr__(self, name):
        return getattr(self._man_hinh, name)


def _input(prompt=""):
    """Bọc input(): ghi lại lời nhắc và giá trị đã gõ.

    input() gốc ghi prompt ở tầng C nên log không bắt được khi chạy trong
    terminal. Ở đây prompt được in qua sys.stdout để log thấy, rồi mới đọc.
    """
    if prompt != "":
        sys.stdout.write(str(prompt))
        sys.stdout.flush()

    gia_tri = _INPUT_GOC()

    # Ghi giá trị vào log cùng dòng với lời nhắc. Màn hình đã tự hiện ký tự
    # người dùng gõ khi chạy trong terminal, nên không in lại lần nữa.
    _ghi_log(f"<< {gia_tri}\n")
    return gia_tri


def _bat_loi(loai_loi, gia_tri, vet):
    global _TRANG_THAI
    _TRANG_THAI = f"LỖI {loai_loi.__name__}"
    traceback.print_exception(loai_loi, gia_tri, vet)


def _exit(ma=None):
    global _TRANG_THAI
    if ma not in (None, 0):
        _TRANG_THAI = f"THOÁT mã {ma}"
    _EXIT_GOC(ma)


def _ket_thuc():
    giay = time.monotonic() - _THOI_DIEM_BAT_DAU
    _ghi_log(
        f"----- kết thúc: {_TRANG_THAI} · {giay:.2f}s · "
        f"{_dinh_dang_thoi_gian(datetime.now())} -----\n\n"
    )
    try:
        sys.stdout.flush()
    except Exception:
        pass


def _tim_goc_du_an(bat_dau):
    """Đi ngược lên tìm thư mục gốc môn học (nơi có tu_dong_log.py).

    Nhờ vậy log luôn nằm trong <gốc>/logs/... dù file bài tập ở sâu bao nhiêu.
    """
    for thu_muc in [bat_dau, *bat_dau.parents]:
        if (thu_muc / "tu_dong_log.py").exists() and (thu_muc / "code").is_dir():
            return thu_muc
    return bat_dau


def _duong_dan_log(file_dang_chay):
    """code/29-12-2026/medium-03-3.py -> <gốc>/logs/29-12-2026/medium-03-3.log"""
    goc = _tim_goc_du_an(file_dang_chay.parent)
    try:
        phan_sau = file_dang_chay.relative_to(goc / "code")
        thu_muc_log = goc / "logs" / phan_sau.parent
    except ValueError:
        # File không nằm trong code/ -> để log cạnh file như cũ.
        return file_dang_chay.with_suffix(".log")

    thu_muc_log.mkdir(parents=True, exist_ok=True)
    return thu_muc_log / (file_dang_chay.stem + ".log")


def _bat_dau():
    global _LOG

    file_dang_chay = Path(sys.argv[0]).resolve()
    duong_dan_log = _duong_dan_log(file_dang_chay)
    _LOG = open(duong_dan_log, "a", encoding="utf-8")

    # Khi input/output bị chuyển hướng (pipe sang file hay công cụ khác),
    # console Windows hay dùng cp1252 và làm hỏng tiếng Việt.
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure") and not stream.isatty():
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass

    sys.stdout = _Tee(sys.stdout, _LOG)
    sys.stderr = _Tee(sys.stderr, _LOG)
    builtins.input = _input
    sys.excepthook = _bat_loi
    sys.exit = _exit
    atexit.register(_ket_thuc)

    _ghi_log(
        f"===== CHẠY {_dinh_dang_thoi_gian(_LUC_BAT_DAU)} · "
        f"{Path(sys.argv[0]).name} =====\n"
    )


_bat_dau()
