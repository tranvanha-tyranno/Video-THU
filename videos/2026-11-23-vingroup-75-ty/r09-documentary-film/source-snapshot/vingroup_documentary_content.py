"""r09: new Vietnamese documentary narration; historical 6M2025, 16:9 only.

Assets are provisional editorial references, not proof of a transaction.
All cue and pose phrases occur literally in their scene's spoken text.
"""

TITLE = 'Vingroup: 75,8 tỷ/ngày trong 6T2025 — tiền trả nợ từ đâu?'
QUESTION = '75,8 tỷ mỗi ngày là gì, tiền đến từ đâu, và có về kịp hạn trả?'
THESIS = ('75,8 tỷ là bình quân chi phí lãi vay cộng phí phát hành của 6T2025; '
          'đường đi của tiền và ngày đến hạn mới giúp hiểu sức ép thanh toán.')


def scene(id, chapter, title, kind, text, *, source=None, asset=None,
          cues=None, poses=None):
    return dict(id=id, chapter=chapter, title=title, kind=kind, text=text,
                source=source, asset=asset, cues=cues or [],
                poses=poses or [['', '01-normal']])


SCENES = [
    scene('n01', 0, '75,8 tỷ: đang nói khoản gì?', 'hero',
          'Vingroup, bảy mươi lăm phẩy tám tỷ đồng mỗi ngày. Đây là bình quân chi phí lãi vay cộng phí phát hành trong nửa đầu năm hai nghìn không trăm hai mươi lăm, tính từ báo cáo hợp nhất đã soát xét, trang mười. Vậy ngày nào cũng phải chuyển từng ấy tiền sao? Muốn hiểu, hãy theo một căn hộ từ lúc xây đến lúc giao chìa khóa.',
          source='expense', asset='times-city.jpg',
          cues=['bảy mươi lăm phẩy tám', 'chi phí lãi vay cộng phí phát hành', 'giao chìa khóa'],
          poses=[['', '04-surprised'], ['Vậy ngày nào', '05-questioning']]),

    scene('n02', 0, 'Theo một căn hộ, nhìn hai lịch hẹn', 'context',
          'Mình là Cú Đèn của Sự Thật Ẩn Giấu. Đây là thông tin được chúng tôi tổng hợp từ nhiều nguồn, chỗ nào chưa đúng bạn góp ý ở phần bình luận giúp mình nhé. Căn hộ trong câu chuyện là ví dụ minh họa, không phải giao dịch thực tế của Vingroup. Mỗi bên có một ngày hẹn; mình sẽ theo tiền và chi phí để hiểu những ngày hẹn ấy. Nội dung mang tính chia sẻ góc nhìn, không phải lời khuyên đầu tư. Mình bắt đầu nhé.',
          asset='build-c.mp4', cues=['ví dụ minh họa', 'Mỗi bên có một ngày hẹn', 'chi phí'],
          poses=[['', '12-waving'], ['Mỗi bên có một ngày hẹn', '14-point-up']]),

    scene('n03', 1, 'Một tổng chi phí, chia cho cả kỳ', 'average',
          'Ở trang mười của báo cáo, chi phí lãi vay và phí phát hành cả kỳ khoảng mười ba nghìn bảy trăm mười bảy tỷ đồng. Chia cho một trăm tám mươi mốt ngày, được khoảng bảy mươi lăm phẩy tám tỷ mỗi ngày. Phép chia làm con số lớn dễ hình dung hơn. Nhưng nó chưa nói ngày nào ngân hàng thu tiền, hay khoản nào đến hạn trước.',
          source='expense', cues=['mười ba nghìn bảy trăm mười bảy', 'một trăm tám mươi mốt ngày', 'bảy mươi lăm phẩy tám'],
          poses=[['', '11-point-right'], ['Nhưng nó chưa nói', '05-questioning']]),

    scene('n04', 1, 'Trong tổng đó còn có phí', 'interest-fees',
          'Cũng cần gọi đúng tên khoản chi. Thuyết minh ba mươi hai, trang tám mươi, tách riêng chi phí lãi vay khoảng mười hai nghìn sáu trăm năm mươi tỷ đồng; ngoài ra còn có phí phát hành. Vậy tiêu đề rút gọn thành tiền lãi đã bỏ mất một phần nội dung. Mình giữ cả hai tên để không đem hai khoản khác nhau so như cùng một thứ.',
          source='interest', cues=['mười hai nghìn sáu trăm năm mươi', 'phí phát hành', 'cả hai tên'],
          poses=[['', '13-point-left'], ['cả hai tên', '14-point-up']]),

    scene('n05', 1, 'Lãi phát sinh trước ngày chuyển tiền', 'expense-vs-payment',
          'Trở lại công trình minh họa. Chủ đầu tư vay tiền xây nhà. Cuối tháng, lãi đã phát sinh, dù hợp đồng hẹn sang tháng mới thanh toán. Người làm sổ ghi chi phí; nhân viên ngân hàng chưa nhận lệnh chuyển tiền. Hai việc ấy có thể diễn ra khác ngày. Đến hạn, tiền mới rời tài khoản và khoản lãi phải trả được thanh toán.',
          asset='build-c.mp4', cues=['lãi đã phát sinh', 'ghi chi phí', 'tiền mới rời tài khoản'],
          poses=[['', '06-idea'], ['Đến hạn', '11-point-right']]),

    scene('n06', 1, 'Muốn biết đã trả, mở dòng tiền', 'evidence',
          'Với Vingroup, trang mười hai của báo cáo lưu chuyển tiền tệ ghi tiền lãi vay đã trả khoảng mười hai nghìn không trăm tám mươi lăm tỷ đồng. Đây mới là dòng cho biết tiền lãi đã chi trong kỳ. Ví dụ vừa rồi chỉ giúp hiểu chuyện khác ngày; nó không giải thích toàn bộ chênh lệch với chi phí, vì dòng tổng chi phí còn gồm cả phí phát hành.',
          source='paid', cues=['tiền lãi vay đã trả', 'mười hai nghìn không trăm tám mươi lăm', 'không giải thích toàn bộ'],
          poses=[['', '11-point-right'], ['không giải thích toàn bộ', '14-point-up']]),

    scene('n07', 2, 'Tiền đến trước, căn hộ chưa xong', 'advance',
          'Bây giờ theo tiền vào công trình. Trong ví dụ của mình, người mua ký hợp đồng rồi chuyển trước một phần tiền. Tài khoản chủ đầu tư tăng lên, còn căn hộ vẫn đang xây. Có tiền để làm tiếp là một thuận lợi. Đổi lại, chủ đầu tư còn phải hoàn thành và giao nhà. Tiền ứng trước đi cùng một lời hẹn chưa thực hiện.',
          asset='build-c.mp4', cues=['chuyển trước một phần tiền', 'Tài khoản chủ đầu tư tăng lên', 'còn phải hoàn thành và giao nhà'],
          poses=[['', '06-idea'], ['Đổi lại', '14-point-up']]),

    scene('n08', 2, 'Vật tư tới, hóa đơn hẹn kỳ sau', 'payables',
          'Vật tư đã tới công trường. Công trình có thêm vật liệu, nhà thầu gửi hóa đơn, nhưng hai bên đã hẹn kỳ sau mới thanh toán. Tiền chưa rời tài khoản ngay hôm nay. Song khoản phải trả đã ở đó, bên cạnh nghĩa vụ giao nhà cho khách. Nhìn riêng số dư lúc này rất dễ thấy yên tâm quá sớm: tiền còn, việc phải làm và tiền phải trả cũng còn.',
          asset='build-c.mp4', cues=['Vật tư đã tới công trường', 'kỳ sau mới thanh toán', 'khoản phải trả đã ở đó'],
          poses=[['', '11-point-right'], ['yên tâm quá sớm', '07-worried']]),

    scene('n09', 2, 'Giao chìa khóa vẫn còn khoản phải thu', 'receivable',
          'Rồi đến ngày bàn giao. Căn hộ đã xong, khách nhận chìa khóa, nhưng còn một phần tiền hẹn trả sau theo hợp đồng. Trong tình huống minh họa này, bán nhà có thể tạo lợi nhuận mà chưa thu đủ tiền. Cùng lúc, hóa đơn nhà thầu đến hạn. Mọi người đều làm theo thỏa thuận, chủ đầu tư vẫn có thể thiếu tiền để thanh toán ngay.',
          asset='handover.mp4', cues=['khách nhận chìa khóa', 'một phần tiền hẹn trả sau', 'hóa đơn nhà thầu đến hạn'],
          poses=[['', '02-happy'], ['Cùng lúc', '07-worried']]),

    scene('n10', 2, 'Thứ phải khớp là ngày thu và ngày trả', 'timing',
          'Đó là chỗ cần nhìn kỹ. Căn hộ có giá trị, giao dịch có thể có lãi, nhưng nhà thầu cần tiền đúng ngày hẹn. Nếu khách trả muộn hơn dự tính, chủ đầu tư phải dùng tiền dự trữ, tìm nguồn khác hoặc thương lượng lại hạn trả. Giá trị của căn nhà không tự biến thành tiền trong tài khoản. Câu chuyện này giải thích sức ép thời gian, chưa kết luận gì về Vingroup.',
          asset='handover.mp4', cues=['tiền đúng ngày hẹn', 'khách trả muộn hơn', 'dùng tiền dự trữ'],
          poses=[['', '05-questioning'], ['không tự biến thành tiền', '14-point-up']]),

    scene('n11', 3, 'Có lợi nhuận, còn phải hỏi từ đâu', 'profit',
          'Quay lại báo cáo thật, trang mười: lợi nhuận sau thuế hợp nhất của Vingroup trong kỳ vẫn dương. Nhưng câu chuyện căn hộ nhắc mình rằng có lãi chưa trả lời được tiền đang ở đâu. Còn một câu nữa: lợi nhuận đến từ hoạt động nào? Một tập đoàn có nhiều nguồn thu; nhìn mỗi dòng cuối sẽ bỏ qua những phần rất khác nhau bên trong kết quả ấy.',
          source='profit', asset='central-river.jpg',
          cues=['lợi nhuận sau thuế hợp nhất', 'vẫn dương', 'lợi nhuận đến từ hoạt động nào'],
          poses=[['', '11-point-right'], ['lợi nhuận đến từ hoạt động nào', '05-questioning']]),

    scene('n12', 3, 'Tài trợ được ghi nhận, chưa biết tiền còn', 'profit-source',
          'Thuyết minh ba mươi bốn, trang tám mươi mốt, ghi thu nhập từ tài trợ hơn hai mươi ba nghìn tỷ đồng. Chú thích nói chủ yếu là tài trợ không hoàn lại từ Chủ tịch Hội đồng Quản trị cho VinFast. Đây là một thành phần của kết quả được ghi nhận. Riêng dòng này chưa cho biết tiền nhận khi nào, còn bao nhiêu, hay đã dùng để trả khoản nào.',
          source='support', asset='vf8-side-safe.jpg',
          cues=['hơn hai mươi ba nghìn', 'Chú thích nói', 'chủ yếu', 'chưa cho biết'],
          poses=[['', '11-point-right'], ['chưa cho biết', '15-shrugging']]),

    scene('n13', 3, 'Tiền kinh doanh có bổ sung', 'operating-cash',
          'Muốn theo tiền, mình mở lại trang số mười hai, báo cáo lưu chuyển tiền tệ. Dòng tiền kinh doanh thuần dương khoảng bảy mươi nghìn bảy trăm bốn mươi chín tỷ đồng. Tổng này đã trừ tiền lãi thực trả và thuế đã nộp. Phía trên có điều chỉnh tăng các khoản phải trả. Như ở công trình minh họa, thời điểm thanh toán ảnh hưởng tiền trong kỳ; không thể coi cả tổng này là tiền lời bán hàng.',
          source='cfo', cues=['bảy mươi nghìn bảy trăm bốn mươi chín', 'đã trừ tiền lãi thực trả', 'tăng các khoản phải trả'],
          poses=[['', '11-point-right'], ['không thể coi', '14-point-up']]),

    scene('n14', 3, 'Khoản phải trả đã nằm trong tổng', 'payables',
          'Dừng ở dòng tăng các khoản phải trả trên trang mười hai một chút. Điều chỉnh này đã nằm trong tổng tiền kinh doanh vừa đọc, không có thêm một khoản thu mới để cộng lần nữa. Nó cũng chưa chứng minh nhà thầu nào bị trả chậm. Ví dụ công trình chỉ làm rõ một cơ chế: giữ tiền lâu hơn hôm nay vẫn đi cùng nghĩa vụ thanh toán về sau.',
          source='payables', asset='build-c.mp4',
          cues=['tăng các khoản phải trả', 'đã nằm trong tổng', 'nghĩa vụ thanh toán về sau'],
          poses=[['', '14-point-up'], ['một cơ chế', '06-idea']]),

    scene('n15', 4, 'Tiền đầu tư lấy ra nhiều hơn', 'investing',
          'Cũng tại trang mười hai, dòng tiền đầu tư thuần âm khoảng chín mươi ba nghìn tỷ đồng. Mức tiền ra này lớn hơn phần kinh doanh bổ sung trong kỳ. Đầu tư ở đây gồm nhiều hoạt động, không chỉ xây nhà trong ví dụ. Vậy để hiểu tiền thay đổi thế nào, còn phải xem một cửa nữa: huy động vốn, đồng thời trả các khoản vốn đã vay.',
          source='investment', asset='landmark-dusk.jpg',
          cues=['chín mươi ba nghìn', 'lớn hơn phần kinh doanh bổ sung', 'huy động vốn'],
          poses=[['', '13-point-left'], ['một cửa nữa', '05-questioning']]),

    scene('n16', 4, 'Vốn vào và vốn trả đều phải tính', 'loans',
          'Sang trang số mười ba của báo cáo dòng tiền: có tiền thu từ đi vay, cũng có tiền trả gốc vay. Tính cả các dòng tài chính khác, tổng tiền tài chính thuần dương khoảng năm mươi ba nghìn chín trăm lẻ bốn tỷ đồng. Đây là số sau các dòng vào và ra của nhóm tài chính. Trả gốc đã nằm trong đó; nếu lấy tổng này trừ gốc thêm, mình sẽ tính một lần chi thành hai lần.',
          source='loans', cues=['tiền thu từ đi vay', 'tiền trả gốc vay', 'năm mươi ba nghìn chín trăm lẻ bốn', 'Trả gốc đã nằm trong đó'],
          poses=[['', '13-point-left'], ['cũng có', '11-point-right'], ['hai lần', '14-point-up']]),

    scene('n17', 4, 'Vay nối thời gian, vẫn còn ngày phải trả', 'refinance',
          'Trong ví dụ, một khoản vay có thể giúp trả nhà thầu trong lúc chờ khách thanh toán. Tiền vào tài khoản, nhưng ngày trả khoản vay mới cũng xuất hiện. Nếu tiền bán về đúng dự kiến, khoảng chờ được nối lại. Nếu về chậm, vốn mới đắt hơn hoặc khó vay hơn, sức ép sẽ tăng. Vì vậy, thấy vay mới chưa đủ kết luận an toàn hay nguy hiểm; phải xem điều kiện và lịch trả.',
          asset='build-c.mp4', cues=['trả nhà thầu', 'ngày trả khoản vay mới', 'tiền bán về đúng dự kiến', 'vốn mới đắt hơn'],
          poses=[['', '06-idea'], ['Nếu về chậm', '07-worried'], ['phải xem', '14-point-up']]),

    scene('n18', 5, 'Trả lời câu hỏi tiền ở đâu', 'recap',
          'Vậy tiền đến từ đâu? Trong kỳ lịch sử vừa đọc, kinh doanh và tài chính thuần bổ sung tiền, còn đầu tư lấy tiền ra. Báo cáo tổng hợp không truy từng đồng đến một hóa đơn. Con số bảy mươi lăm phẩy tám tỷ mỗi ngày chỉ nói quy mô chi phí lãi vay cộng phí phát hành. Muốn hiểu sức ép trả nợ, hãy theo cả nguồn tiền lẫn ngày phải trả, như căn hộ ấy.',
          asset='times-city.jpg', cues=['kinh doanh và tài chính thuần bổ sung tiền', 'đầu tư lấy tiền ra', 'bảy mươi lăm phẩy tám', 'ngày phải trả'],
          poses=[['', '06-idea'], ['Muốn hiểu', '16-confident']]),

    scene('n19', 5, 'Một câu hỏi mang theo khi đọc tin', 'outro',
          'Lần sau gặp một tiêu đề tiền lãi mỗi ngày, bạn thử hỏi: đang nói kỳ nào, đó là chi phí hay tiền đã trả, và nguồn tiền có về kịp hạn không? Với câu chuyện này, bạn thấy chỗ nào dễ nhầm nhất? Kể mình nghe ở bình luận, và đăng ký nếu muốn cùng đọc tiếp. Đèn mình vẫn để sáng ở đây. Hẹn bạn ở sự thật tiếp theo.',
          asset='landmark-dusk.jpg', cues=['kỳ nào', 'chi phí hay tiền đã trả', 'bình luận', 'Đèn mình'],
          poses=[['', '05-questioning'], ['bình luận', '02-happy'], ['Đèn mình', '12-waving']]),
]
