# Tuần 5 (05/12–11/12/2026): Reels 19:30 từ video thật, phụ đề kiểu mới (chạy trong thư mục cong-cu)
import os, sys
_D = os.path.dirname(os.path.abspath(__file__)); os.chdir(_D); sys.path.insert(0, _D)
exec(open('lam_reel_that.py').read().rsplit("if __name__ == '__main__':", 1)[0].replace("exec(open('lam_reel.py')", "exec(open(_D + '/lam_reel.py')"))
import lam_thiet_ke as TK
def overlay_text(path, text, sub=None, kicker=None, pos='bottom', big=70):
    return TK.phu_de(path, text, sub, kicker, hook=big >= 90)
TD = 'Theo dõi Trầm Hương Mỗi Ngày để xem tiếp'
H = 90  # cỡ câu mở đầu
if __name__ == '__main__':
    _ONLY = os.environ.get('ONLY', '').split(); _rt = reel_that
    reel_that = lambda n, *a, **k: (_rt(n, *a, **k) if not _ONLY or n in _ONLY else None)
    reel_that('T5-03', [
        (12, dict(text='Câu anh chị hỏi *Sơn Mộc Hương* nhiều nhất?', big=H)),
        (48, dict(text='"Tay em đeo *size nào?*"', ss=2)),
        (88, dict(text='Đo cổ tay trước, *rồi mới chọn hạt*', ss=1)),
        (101, dict(text='Tờ 100.000đ dài *14,4cm*, quấn quanh tay là đo được', sub=TD, ss=1))])
    reel_that('T5-06', [
        (9, dict(text='Một ngày cùng *chuỗi vòng trầm hương*', big=H)),
        (4, dict(text='Đi làm: hương lên *theo nhiệt tay*', ss=1)),
        (14, dict(text='Đi tắm: *tháo ra* trước nhé', ss=1)),
        (27, dict(text='Tối: cất vào *hộp khô*', sub=TD, ss=1))])
    reel_that('T5-09', [
        (23, dict(text='Đen, nặng, chìm nước là *trầm xịn?*', big=H)),
        (53, dict(text='*Chưa chắc* anh chị ạ', ss=1)),
        (68, dict(text='Hàng ép dầu áp suất cao cũng *đen, nặng, chìm*', ss=1)),
        (15, dict(text='Đừng kết luận chỉ bằng *một dấu hiệu*', sub=TD, ss=1))])
    reel_that('T5-12', [
        (50, dict(text='Noel tặng *đồng nghiệp* món gì?', big=H)),
        (40, dict(text='Món nhỏ, đeo được *mỗi ngày*', ss=1)),
        (75, dict(text='Vòng trầm hương *để mộc*, mùi dịu nhẹ', ss=1)),
        (108, dict(text='Hỏi khéo *số đo cổ tay* trước nhé', sub=TD, ss=1))])
    reel_that('T5-15', [
        (13, dict(text='Vòng đẹp hay không, *nhìn lỗ khoan*', big=H)),
        (26, dict(text='Hạt phải *tròn đều*, đúng kích thước', ss=1)),
        (96, dict(text='Lỗ khoan *đúng tâm*, miệng lỗ không mẻ', ss=1)),
        (65, dict(text='Hạt lỗi bị loại *trước khi xâu*', sub=TD, ss=1))])
    reel_that('T5-18', [
        (54, dict(text='Bạn mượn vòng đeo thử, *có nên cho?*', big=H)),
        (18, dict(text='Theo quan niệm, vòng mang *ý nghĩa riêng* của người đeo', ss=1)),
        (42, dict(text='Mỗi cổ tay cũng *một size* khác nhau', ss=1)),
        (84, dict(text='Thích thì rủ bạn *đo tay*, chọn vòng riêng', sub=TD, ss=1))])
    reel_that('T5-21', [
        (89, dict(text='Thứ Sáu rồi, *thở ra một hơi dài*', big=H)),
        (103, dict(text='Gập máy tính lại *năm phút*', ss=2)),
        (71, dict(text='Lăn từng hạt, *thả lỏng vai*', ss=1)),
        (49, dict(text='Cuối tuần *thật nhẹ* nhé anh chị', sub=TD, ss=1))])
    TK.dong()
