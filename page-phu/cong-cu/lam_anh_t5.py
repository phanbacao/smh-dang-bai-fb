# Tuần 5 (05/12–11/12/2026) — tông xanh hộp + vàng + kem, chủ đề theo "Content win", kiến thức từ "Lời bình đã duyệt kênh 1"
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lam_thiet_ke import *
K = 'Ngày %d/30 · Hiểu trầm'
def tag(t, y=108, x=108): return f'<div class="abs" style="left:{x}px;top:{y}px"><span class="tag">{t}</span></div>'
def h1(t, y=176, s=84, w=864, x=108): return f'<h1 class="abs" style="left:{x}px;top:{y}px;width:{w}px;font-size:{s}px">{t}</h1>'
def p_(t, y, s=34, x=108, w=864, c=''): return f'<p class="abs" style="left:{x}px;top:{y}px;width:{w}px;font-size:{s}px;{c}">{t}</p>'
def so(n, x, y, nen='var(--vang2)', mau='var(--dem)'): return f'<div class="abs" style="left:{x}px;top:{y}px;width:64px;height:64px;border-radius:50%;background:{nen};color:{mau};font:800 34px/64px PF;text-align:center">{n}</div>'
NUT = '<div class="abs" style="right:108px;top:1062px"><span class="nut">%s<i></i></span></div>'

SANG = [
 ('T5-01', 'Thứ Bảy,<br>dọn một góc nhà,<br>lòng cũng gọn theo.', 'Lưu lại cho cuối tuần'),
 ('T5-04', 'Gọi cho bố mẹ<br>một cuộc,<br>không cần lý do.', 'Gửi cho người hay quên gọi về nhà'),
 ('T5-07', 'Tuần mới,<br>làm ít việc hơn<br>nhưng làm cho xong.', 'Gửi cho đồng nghiệp đầu tuần'),
 ('T5-10', 'Uống một ly nước<br>trước khi<br>mở điện thoại.', 'Sáng mai thử xem'),
 ('T5-13', 'Khen một người<br>hôm nay.<br>Lời tốt không tốn gì.', 'Gửi cho người anh chị muốn khen'),
 ('T5-16', 'Còn hai tuần<br>là Noel.<br>Nghĩ trước một món quà nhỏ.', 'Gửi cho người cùng chuẩn bị quà'),
 ('T5-19', 'Hết tuần rồi.<br>Cảm ơn mình<br>đã cố gắng.', 'Gửi cho người đồng hành cả tuần'),
]

def t02():  # Ngày 22: đo cổ tay bằng tờ 100.000đ — ảnh cuộn 4 ảnh
    a = tag(K % 22) + h1('Đo cổ tay<br><em>không cần thước</em>', 172, 84)
    a += ph(91, 108, 410, 864, 630, '50% 50%', 'vom', wm=[(.06, .3), (.62, .72)])
    render('T5-02a.jpg', a + NUT % 'Lướt xem cách đo' + chan(), cls='xanh')
    b = ph(303, 108, 108, 864, 600, '50% 45%', wm=[(.06, .1)]) + tag('Bước 1', 744) + h1('Quấn <em>tờ 100.000đ</em> quanh cổ tay', 806, 62)
    b += p_('Tờ tiền dài khoảng <b>14,4cm</b>. Đặt ôm sát cổ tay, nhìn khoảng hở giữa hai mép tờ tiền.', 980, 33)
    render('T5-02b.jpg', b + chan())
    c = tag('Bước 2 · Tra size chuỗi 108 hạt') + h1('Hở bao nhiêu, <em>chọn hạt nào?</em>', 172, 66)
    R = [('Vừa khít, không hở', '7 li · quấn 5 vòng'), ('Hở 0–2cm', '6 li'), ('Hở 2–4cm', '7 li'), ('Hở 4–6cm', '8 li')]
    y = 400
    for l, r in R:
        c += f'<div class="abs" style="left:108px;top:{y}px;width:864px;height:118px;display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid rgba(243,213,140,.35)"><span style="font:600 38px BV;color:#eef1f8">{l}</span><span style="font:800 44px PF;color:var(--vang2)">{r}</span></div>'; y += 134
    c += p_('Bảng chỉ để tham khảo, cổ tay mỗi người mỗi khác.', 960, 28, c='color:#c9d3ea')
    render('T5-02c.jpg', c + chan(), cls='xanh')
    d = ph(444, 108, 108, 864, 560, '50% 50%', wm=[(.62, .1)]) + tag('Muốn chắc hơn', 704) + h1('Chụp ảnh cổ tay, <em>nhờ tư vấn</em>', 766, 62)
    d += p_('Gửi ảnh cổ tay kèm số đo cho Sơn Mộc Hương để được tư vấn size kỹ hơn.', 940, 33)
    render('T5-02d.jpg', d + chan())

def t05():  # Ngày 23: vòng mới mua về cần làm gì
    h = tag(K % 23) + h1('Vòng mới mua về,<br><em>làm gì trước khi đeo?</em>', 170, 70)
    h += ph(240, 108, 380, 864, 400, '50% 55%', wm=[(.05, .1), (.68, .62)])
    S_ = [('Kiểm tra', 'Hạt, dây, độ vừa tay và mùi hương'), ('Lau nhẹ', 'Khăn mềm khô, nếu có bụi bề mặt'), ('Cứ đeo đều', 'Giữ khô, tránh hoá chất')]
    y = 820
    for i, (a, b) in enumerate(S_):
        h += so(i + 1, 108, y) + f'<div class="abs" style="left:196px;top:{y+2}px;width:776px"><span style="font:800 36px PF;color:var(--xanh)">{a}</span><span style="font:400 31px BV;color:var(--xam)"> · {b}</span></div>'; y += 92
    return render('T5-05.jpg', h + chan())

def t08():  # Ngày 24: vòng nhẹ có phải giả
    h = tag(K % 24) + h1('Vòng 108 hạt nhẹ tay<br>có phải <em>hàng giả?</em>', 172, 68)
    h += ph(443, 108, 380, 864, 360, '50% 50%', wm=[(.05, .1), (.68, .6)])
    C = [('Nặng ≠ thật', 'Gỗ tạp nấu dầu áp suất cao cũng <b>nặng, chìm nước</b>.', 'var(--xanh)', '#fff8e8'),
         ('Nhẹ ≠ giả', 'Nặng nhẹ còn tuỳ <b>phôi, lượng dầu, cỡ hạt</b>, độ khô.', '#fff', 'var(--muc)')]
    x = 108
    for t, b, bg, fg in C:
        h += f'<div class="abs the" style="left:{x}px;top:766px;width:420px;height:290px;background:{bg};box-shadow:0 10px 30px rgba(15,47,110,.1);color:{fg}"><div style="font:800 44px PF;color:{"#b5842a" if bg=="#fff" else "var(--vang2)"}">{t}</div><div style="font:400 31px/1.42 BV;margin-top:16px">{b.replace("<b>", "<b style=color:inherit;font-weight:800>")}</div></div>'
        x += 444
    h += p_('Xem thêm vân dầu, sớ gỗ, mùi. Đừng kết luận bằng một dấu hiệu.', 1088, 25, c='color:var(--xam)')
    return render('T5-08.jpg', h + chan())

def t11():  # Ngày 25: trầm công nghệ Indo — ảnh cuộn 4 ảnh
    a = ph(450, 108, 108, 864, 600, '50% 50%', wm=[(.1, .3), (.66, .62)])
    a += tag(K % 25, 750) + h1('Trầm công nghệ <em>Indo</em> là gì?', 812, 70)
    render('T5-11a.jpg', a + '<div class="abs" style="right:108px;top:1040px"><span class="nut">Lướt xem<i></i></span></div>' + chan())
    b = tag('Cách làm') + h1('Phôi có sớ, <em>ép thêm dầu</em> ở áp suất cao', 172, 64)
    L = ['Màu hạt sậm đen, rất đẹp', 'Vân sớ vẫn rõ', 'Cầm nặng tay, có thể chìm nước']
    y = 470
    for i, t in enumerate(L):
        b += so(i + 1, 108, y) + f'<div class="abs" style="left:200px;top:{y+6}px;width:772px;font:600 38px/1.3 BV;color:#fff">{t}</div>'; y += 112
    b += ph(282, 108, 840, 864, 260, '50% 50%', wm=[(.66, .3)])
    render('T5-11b.jpg', b + chan(), cls='xanh')
    c = ph(439, 108, 108, 864, 560, '50% 50%', wm=[(.06, .1)]) + tag('Vì sao dễ nhầm', 704) + h1('Đánh trúng câu <em>"càng đen, càng nặng càng tốt"</em>', 766, 58)
    c += p_('Người mới chơi dễ tin như vậy. Nhưng những dấu hiệu đó chưa đủ để kết luận là trầm tự nhiên.', 958, 32)
    render('T5-11c.jpg', c + chan())
    d = tag('Sơn Mộc Hương chọn') + h1('Để mộc. <em>Không ép dầu.</em><br>Không keo, không sáp.', 172, 70)
    d += ph(298, 108, 470, 864, 600, '50% 55%', 'vom', wm=[(.06, .3), (.62, .7)])
    render('T5-11d.jpg', d + chan(), cls='xanh')

def t14():  # Ngày 26: vòng bị nứt hạt
    h = tag(K % 26) + h1('Vòng trầm hương<br>bị <em>nứt hạt?</em>', 172, 76, 520)
    h += ph(438, 612, 172, 360, 520, '50% 50%', 'bo', wm=[(.1, .7)])
    h += '<div class="abs" style="left:108px;top:470px;width:470px;font:600 30px/1.4 BV;color:#c9d3ea">Thường do đổi nhiệt độ, phơi nắng, dính nước nhiều lần.</div>'
    L = [('Đừng', 'Ngâm nước, bôi dầu, dán keo'), ('Nứt nhẹ', 'Lau khô, để nơi thoáng, chà nhẹ khăn mềm'), ('Nứt sâu', 'Nên thay hạt để khỏi cấn tay, đứt dây')]
    y = 760
    for a, b in L:
        h += f'<div class="abs" style="left:108px;top:{y}px;width:864px;display:flex;align-items:baseline;gap:28px;border-top:1px solid rgba(243,213,140,.35);padding-top:16px"><div style="width:190px;flex:none;font:800 38px PF;color:var(--vang2)">{a}</div><div style="font:400 32px/1.35 BV;color:#eef1f8">{b}</div></div>'; y += 112
    return render('T5-14.jpg', h + chan(), cls='xanh')

def t17():  # Ngày 27: vòng đứt dây có điềm gì
    h = tag(K % 27) + h1('Vòng đứt dây<br>có phải <em>điềm xấu?</em>', 172, 76)
    h += ph(434, 108, 400, 500, 700, '50% 50%', 'vom', wm=[(.08, .3), (.4, .78)]) + '<div class="vien vom" style="left:92px;top:384px;width:532px;height:732px;opacity:.7"></div>'
    S_ = [('1', 'Thường do dây dùng lâu bị giãn, ma sát'), ('2', 'Gom đủ hạt, xem có nứt, mẻ không'), ('3', 'Thay dây mới là được')]
    y = 430
    for n, t in S_:
        h += so(n, 650, y) + f'<div class="abs" style="left:650px;top:{y+80}px;width:322px;font:600 32px/1.3 BV;color:var(--muc)">{t}</div>'; y += 230
    return render('T5-17.jpg', h + chan())

def t20():  # Ngày 28: tay nhỏ đeo chuỗi 108 hạt — ảnh cuộn 4 ảnh
    a = tag(K % 28) + h1('Cổ tay nhỏ đeo<br>chuỗi 108 hạt <em>thế nào?</em>', 172, 74)
    a += ph(305, 108, 420, 864, 620, '50% 45%', 'vom', wm=[(.06, .3), (.64, .72)])
    render('T5-20a.jpg', a + NUT % 'Lướt xem' + chan(), cls='xanh')
    B = [('b', 306, '50% 45%', 'Lỗi hay gặp', 'Hạt to, dây dài: <em>lỏng, dễ xoắn</em>', 'Vòng quấn lên bị thừa, trượt xuống bàn tay, nhìn không gọn.', 'kem'),
         ('c', 446, '50% 50%', 'Chọn size', 'Cổ tay 12–14cm: <em>7 li, 5 vòng</em>', 'Đo cổ tay kỹ trước khi chọn. Đây là mức tham khảo.', 'xanh'),
         ('d', 437, '50% 50%', 'Khi đeo', 'Quấn sát vừa phải, <em>không kéo căng</em>', 'Vòng đẹp là vòng ôm nhẹ, không siết đau, không vướng khi làm việc.', 'kem')]
    for k, n, pos, t, ti, b, c in B:
        h = ph(n, 108, 108, 864, 600, pos, wm=[(.62, .08)]) + tag(t, 744) + h1(ti, 806, 60) + p_(b, 980, 32)
        render(f'T5-20{k}.jpg', h + chan(), cls=c)

if __name__ == '__main__':
    ONLY = os.environ.get('ONLY', '').split()
    if not ONLY or 'sang' in ONLY:
        for i, (n, t, c) in enumerate(SANG): manifest(n + '.jpg', i + 3, t, c)
    for f in (t02, t05, t08, t11, t14, t17, t20):
        if not ONLY or f.__name__ in ONLY: f()
    dong(); print('xong')
