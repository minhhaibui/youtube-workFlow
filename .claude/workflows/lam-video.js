export const meta = {
  name: 'lam-video',
  description: 'Làm trọn 1 video "The ENTIRE History of X" cho kênh From Crown to Dust: research → kịch bản → chia cảnh + ảnh thật → giọng → dựng hình → soát hình → bản cuối, mỗi cổng có agent độc lập kiểm',
  whenToUse: 'Khi user nói "dùng workflow lam-video làm video N". Trước khi chạy phải chốt với user các tham số (xem kenh/lich-su-toan-tap/QUY-TRINH-VIDEO.md).',
  phases: [
    { title: 'Chuẩn bị', detail: 'tạo video trong app, lên kế hoạch research, soát tiêu đề + thumbnail' },
    { title: 'Research', detail: '3 agent research theo giai đoạn → app lập bảng fact → 3 agent kiểm fact' },
    { title: 'Ảnh thật', detail: 'săn tranh/ảnh public domain trên Commons (chạy song song)' },
    { title: 'Kịch bản', detail: 'app viết → 2 agent soát (fact + mạch kể) → biên tập → agent kiểm cuối' },
    { title: 'Chia cảnh', detail: 'soát storyboard (đúng thời kỳ, không máu me) + ghép ảnh thật → kiểm ảnh' },
    { title: 'Giọng', detail: 'bản đọc → Gemini TTS → Whisper kiểm từng từ → sửa → phụ đề mốc thật' },
    { title: 'Dựng hình', detail: 'app vẽ HyperFrames + render' },
    { title: 'Soát hình', detail: 'soát trên video thật → sửa theo nhóm đoạn → render → kiểm lại (tối đa 3 vòng)' },
    { title: 'Hoàn thiện', detail: 'đuôi kết, mô tả/thumbnail, file note video' },
  ],
}

// ---------------------------------------------------------------- tham số
const A = args || {}
if (!A.topic || !A.slug) throw new Error('Thiếu args.topic / args.slug (vd {topic:"the Byzantine Empire", slug:"02-byzantine", videoNo:2})')
const ROOT = '/Users/avada/Project/youtube-work-project'
const TOOLS = `${ROOT}/tools/video`
const VDIR = `${ROOT}/kenh/lich-su-toan-tap/video/${A.slug}`
const CID = A.channelId || 2
const MINUTES = A.appMinutes || 13            // phút trong app; Gemini đọc chậm hơn ~1,25× → video thật ~16 phút (chốt 6/10/2026: 15-18 phút thật; video 1-2 dùng 19)
// Khung kênh (chốt 6/10/2026): câu hỏi SỤP ĐỔ đứng trước, vẫn giữ cụm "The ENTIRE History"; bỏ đuôi "(Full Documentary)".
// A.stillExists=true cho đế chế/nước còn tồn tại tới nay → câu hỏi "tại sao CHƯA sụp đổ".
const TITLE = A.title || (A.stillExists ? `Why ${A.topic} Still Hasn't Fallen — The ENTIRE History` : `Why ${A.topic} Fell — The ENTIRE History`)
const FRAME = `KHUNG "TẠI SAO SỤP ĐỔ" (bắt buộc, user chốt 6/10/2026): tên kênh đã hứa chuyện sụp đổ, nên TIÊU ĐỀ + THUMBNAIL + 15 GIÂY ĐẦU đều phải nêu rõ câu hỏi ${A.stillExists ? '"tại sao nó CHƯA sụp đổ?" (chủ thể còn tồn tại tới nay)' : '"tại sao đế chế này sụp đổ?"'}. Chỉ NÊU CÂU HỎI + độ lớn của thứ bị mất (tồn tại bao lâu, rộng/đông cỡ nào, sụp nhanh ra sao) — KHÔNG nói đáp án ở tiêu đề/thumbnail/15 giây đầu. Mọi con số dùng ở đây phải có trong bảng fact đã kiểm.${A.coldOpen ? ` MỞ BẰNG CẢNH (cold open, chốt 21/10/2026 — video 2 chỉ nêu câu hỏi suông và giữ chân rất kém): 10-15 giây đầu là MỘT CẢNH cao trào cụ thể, có hình + chi tiết giác quan, kể ở thì quá khứ như đang xảy ra (${A.coldOpen}); câu hỏi sụp đổ nằm ngay trong/cuối cảnh này (trước giây 15); rồi 1 câu chuyển rõ ràng lùi về đầu câu chuyện ("But to see how it got here, we have to go back…" — tự viết lại, đừng chép). Cảnh mở là gợi biểu tượng (lửa, khói, thành phố, nhân vật bị giữ), KHÔNG xác/máu; không lộ đáp án "tại sao". Không mở bằng logo/nhạc dạo/tiêu đề — giây 0 đã là cảnh.` : ''}`
const ORDER = ['prep', 'research', 'script', 'storyboard', 'voice', 'visuals', 'qa', 'finish']
const FROM = ORDER.indexOf(A.startAt || 'prep')
if (FROM < 0) throw new Error('args.startAt phải là một trong: ' + ORDER.join(', '))
if (FROM > 0 && !A.appVideoId) throw new Error('Chạy tiếp từ giữa chừng cần args.appVideoId')
const MAX_QA_ROUNDS = A.maxQaRounds || 3
const TAIL = A.tailSeconds || 8               // đuôi kết im lặng; cảnh mời đăng ký (~8-10 s) + đuôi = vùng End Screen 15-20 s
const NEXT = A.nextTopic || ''                // chủ đề video kế tiếp của kênh (vd "the Macedonian Empire (Alexander the Great)")
// Đoạn kết mời đăng ký (chốt 4/10/2026): 1 đoạn riêng ở CUỐI kịch bản, không chèn giữa video.
const CTA = `ĐOẠN MỜI ĐĂNG KÝ (bắt buộc): đoạn CUỐI CÙNG của kịch bản, đứng SAU câu chốt nội dung, là 1 đoạn riêng 1-2 câu, 20-30 từ (~8-10 giây): ${NEXT ? `nhắc video kế tiếp của kênh (${NEXT}) bằng 1 chi tiết gợi tò mò ĐÚNG SỬ` : 'hứa "đế chế tiếp theo" mà không nêu tên'} rồi mời subscribe. Nhắc video sau TRƯỚC, subscribe SAU. Không xin like/chuông, không "smash", không lặp lời mời ở giữa video. Câu chốt nội dung phía trước giữ nguyên.`
const WPM = A.wpm || 125                      // tốc độ đọc thật mong muốn (từ/phút); Gemini Charon tự đọc ~125
const WORDS = Math.round(MINUTES * 155)
const REAL_MIN = Math.round(WORDS / WPM)
// Kiểu kịch bản (user chốt 8/10/2026 cho video 3, rút từ kênh Genius History — xem nghien-cuu/genius-history.md).
const STYLE = `KIỂU KỊCH BẢN (bắt buộc, user chốt 8/10/2026): (a) MỘT sợi chỉ xuyên suốt${A.spine ? ` — đề xuất: "${A.spine}" (chỉ dùng nếu bảng fact đỡ được; không thì chọn sợi khác và ghi lý do)` : ''}, nhắc lại như điệp khúc ở mỗi chương, câu kết vọng lại câu mở; (b) 8-10 chương đi thẳng theo thời gian, mỗi chương MỘT ý + tối đa 1-2 nhân vật, câu cuối chương mở sang chương sau; (c) ÍT năm và tên riêng: cả bài tối đa ~15 con số năm, chỉ giữ tên người mà người xem cần nhớ; thay bằng con số gây ấn tượng (có trong bảng fact) + so sánh đời thường với thứ người Mỹ biết; (d) ngay trước câu chốt có 1 đoạn "vì sao hôm nay còn liên quan"; (e) câu trung bình 10-14 từ, tiếng Anh Mỹ NÓI thường ngày như người thật kể chuyện (user chốt 9/10/2026): luôn dùng dạng rút gọn (didn't, couldn't, wasn't), thành ngữ/khẩu ngữ Mỹ quen tai ("I don't buy it", "no plan B", "fill his shoes", "the smoking gun", "a new guy on top"), câu dài ngắn xen nhau; tránh giọng sách giáo khoa và câu dập khuôn ("What followed was…", "It was not."); không lạm dụng tiếng lóng game/mạng; quá khứ đơn, thể chủ động; (f) truyền thuyết phải rào ("According to legend…"); KHÔNG nói quá ("first in history"), không đơn giản hoá tới mức sai sử, không máu me.${A.scope ? ` PHẠM VI: ${A.scope}.` : ''}`
const STYLE_EN = `Script style (mandatory): ONE throughline repeated as a refrain in every chapter${A.spine ? ` (suggested: "${A.spine}" — only if the fact table supports it)` : ''}; 8-10 chronological chapters, one idea each, last sentence of a chapter bridges to the next; at most ~15 year-numbers in the whole script and only the names viewers must remember; vivid verified numbers and everyday comparisons instead of dates; a short "why it still matters today" section before the closing line; spoken American English the way a real person tells a story: always use contractions, familiar American idioms and colloquial turns (e.g. "I don't buy it", "no plan B", "fill his shoes"), varied sentence rhythm, never textbook or formulaic phrasing; past simple, active voice, average sentence 10-14 words; hedge legends ("According to legend"); no overclaims, no gore.${A.scope ? ` Scope: ${A.scope}.` : ''}${A.coldOpen ? ` COLD OPEN (mandatory): the first 30-40 words drop the viewer straight into ONE vivid climactic scene (${A.coldOpen}), told in past tense as if it's happening, with concrete sensory detail; the "why did this empire fall?" question lands inside or right after that scene (before second 15); then one clear line jumps back to the beginning. No logo, no slow intro, no answer to "why" yet, no bodies or blood.` : ''}`

const CTX = `
BỐI CẢNH CHUNG (đọc kỹ):
- Kênh YouTube "From Crown to Dust" (khán giả Mỹ), khuôn "Why [X] Fell — The ENTIRE History". ${FRAME}
- Video này: ${A.videoNo ? '#' + A.videoNo + ' — ' : ''}"${TITLE}", chủ đề: ${A.topic}. Độ dài mục tiêu ~${WORDS} từ ≈ ${REAL_MIN} phút thật.
- ${STYLE}
- Thư mục làm việc của video: ${VDIR} (ghi mọi báo cáo/file trung gian vào đây). Mẫu tham khảo đã làm xong: ${ROOT}/kenh/lich-su-toan-tap/video/01-austro-hungarian/ (+ file note 01-austro-hungarian.md, kiem-cheo.md).
- App ytstudio chạy sẵn ở http://127.0.0.1:8765 (KHÔNG khởi động lại, KHÔNG sửa code app trừ khi prompt bảo). Điều khiển bằng: python3 ${TOOLS}/ytapp.py (status/wait/wait-step/act/photo/dump — đọc docstring). Dữ liệu video trong app: ${ROOT}/app/data/videos/<VID>/.
- Công cụ: ${TOOLS}/stt_check.py (Whisper), captions.py (phụ đề mốc thật), sheets.sh (tấm ghép kiểm hình), outro.sh (đuôi kết), commons.py (tìm ảnh Commons). Node 22: export PATH=$HOME/.nvm/versions/node/v22.23.1/bin:$PATH.
LUẬT CỦA KÊNH (bắt buộc):
1. ĐÚNG THỜI KỲ: mọi công trình, nội thất, bản đồ, biên giới, quân phục, trang phục, xe cộ, tuổi/ngoại hình nhân vật phải đúng như TẠI NĂM được kể — không lấy dáng hiện đại hay dáng sau trùng tu. Khi ai đó đề xuất "cho giống thật", thẩm lại "thật" là năm nào (bài học: nhà thờ Matthias 1867 CHƯA có mái ngói màu).
2. An toàn quảng cáo: không vẽ trực tiếp cái chết, xác, máu, hành quyết, người bị bắn/treo; gợi ý bằng biểu tượng (nến, mũ rỗng, bản đồ, bộ đếm). Không ảnh thương vong ở thumbnail và 30 giây đầu.
3. KHÔNG ảnh AI. ~85% hình vẽ bằng code (HyperFrames), ~15% tranh/ảnh thật public domain (hoặc CC có ghi giấy phép), luôn ghi nguồn.
4. Không bịa số: mọi con số/tên/ngày trên hình và trong lời phải có trong bảng fact đã kiểm hoặc nguồn mở được. Opus hay bịa số trung gian trong bộ đếm/biểu đồ và vẽ sai tuổi → soát.
5. Chỉ sửa đúng file trong phạm vi được giao. Ghi lại mọi chỗ bắt được + cách sửa.
Trả lời cuối cùng ngắn gọn, bằng tiếng Việt (trừ khi schema yêu cầu khác).`

const P = (role, body) => `VAI: ${role}\n${CTX}\n\nVIỆC:\n${body}`

// ---------------------------------------------------------------- schema
const S_SETUP = { type: 'object', properties: { vid: { type: 'integer' }, note: { type: 'string' } }, required: ['vid'] }
const S_PLAN = {
  type: 'object',
  properties: {
    eras: { type: 'array', items: { type: 'object', properties: { name: { type: 'string' }, from: { type: 'string' }, to: { type: 'string' }, focus: { type: 'string' } }, required: ['name', 'from', 'to', 'focus'] } },
    angles: { type: 'array', items: { type: 'string' } },
    photo_wishlist: { type: 'array', items: { type: 'string' } },
  },
  required: ['eras', 'angles', 'photo_wishlist'],
}
const S_PACK = { type: 'object', properties: { title: { type: 'string' }, thumb_text: { type: 'string' }, concept: { type: 'integer' }, verdict: { type: 'string' }, changes: { type: 'array', items: { type: 'string' } } }, required: ['title', 'thumb_text', 'concept', 'verdict', 'changes'] }
const S_DONE = { type: 'object', properties: { ok: { type: 'boolean' }, summary: { type: 'string' }, files: { type: 'array', items: { type: 'string' } } }, required: ['ok', 'summary'] }
const S_VERDICT = { type: 'object', properties: { pass: { type: 'boolean' }, heavy: { type: 'integer' }, medium: { type: 'integer' }, light: { type: 'integer' }, report: { type: 'string' }, must_fix: { type: 'array', items: { type: 'string' } } }, required: ['pass', 'heavy', 'medium', 'light', 'report', 'must_fix'] }
const S_SEGS = { type: 'object', properties: { video: { type: 'string' }, segments: { type: 'array', items: { type: 'object', properties: { seg: { type: 'integer' }, start: { type: 'number' }, end: { type: 'number' } }, required: ['seg', 'start', 'end'] } }, groups: { type: 'array', items: { type: 'object', properties: { from: { type: 'number' }, to: { type: 'number' }, sheets: { type: 'array', items: { type: 'string' } } }, required: ['from', 'to', 'sheets'] } } }, required: ['video', 'segments', 'groups'] }
const S_FINDINGS = {
  type: 'object',
  properties: {
    findings: { type: 'array', items: { type: 'object', properties: { t: { type: 'number' }, seg: { type: 'integer' }, severity: { type: 'string', enum: ['heavy', 'medium', 'light'] }, issue: { type: 'string' }, fix: { type: 'string' } }, required: ['t', 'seg', 'severity', 'issue', 'fix'] } },
  },
  required: ['findings'],
}

let vid = A.appVideoId || null
const log2 = (m) => log(m)
const reports = []

// ================================================================ 1. Chuẩn bị
let plan = null
if (FROM <= ORDER.indexOf('prep')) {
  phase('Chuẩn bị')
  const [setup, pl] = await parallel([
    () => agent(P('Người dựng video trong app', `
1. mkdir -p ${VDIR}/research ${VDIR}/photo-pool. Kiểm app đang chạy (curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:8765/ phải 200; nếu không, dừng và báo lỗi).
2. ${A.appVideoId ? `Dùng lại video ${A.appVideoId} trong app (kiểm topic khớp "${A.topic}"; nếu đang ở bước 1 thì dùng tiếp, nếu đã qua bước 2 thì dừng và báo).` : `Tạo video mới: python3 ${TOOLS}/ytapp.py new ${CID} "${A.topic}" ${MINUTES} (redirect trả /videos/<VID>). Nếu đã có video cùng chủ đề ở bước 1 trong kênh ${CID} (ytapp.py dump) thì DÙNG LẠI video đó, không tạo trùng.`}
   Kiểm cài đặt app: hf_image_ratio=0, hf_photo_ratio≈0.15, render_engine=hyperframes, tts_voice=Charon (cd ${ROOT}/app && uv run python -c "from ytstudio.store import Store; s=Store(); print(...)"). Sai thì báo, KHÔNG tự đổi. Nếu minutes của video khác ${MINUTES} thì sửa trường minutes trong bản ghi (Store().get/save).
3. Chờ bước ① xong (ytapp.py wait VID), rồi: ytapp.py act VID a=idea "topic=${A.topic}" → chờ (wait) tới khi bước ② ở trạng thái gate (app đề xuất tiêu đề + chữ thumbnail + concept).
4. Ghi đề xuất đóng gói của app (ytapp.py dump VID packaging) vào ${VDIR}/packaging-app.json.
Trả vid.`), { label: 'setup', phase: 'Chuẩn bị', schema: S_SETUP }),
    () => agent(P('Trưởng nhóm research', `
Lên kế hoạch research cho "${A.topic}" (dùng web search): chia toàn bộ đời đế chế thành ĐÚNG 3 giai đoạn cân khối lượng (khởi đầu → đỉnh cao/bước ngoặt → suy tàn/kết cục), mỗi giai đoạn nêu trọng tâm cần đào.
Đề xuất 3 góc kể (angle) có "xương sống" xuyên suốt như video 1 ("The Empire That Survived by Making Deals"), tránh lối bách khoa; và 15-25 tranh/ảnh/bản đồ thật (public domain) nên săn (người, nơi, vật, sự kiện chính — ghi năm).
Ghi ${VDIR}/research/plan.md.`), { label: 'research-plan', phase: 'Chuẩn bị', schema: S_PLAN }),
  ])
  if (!setup || !(setup.vid > 0)) throw new Error('Không tạo được video trong app (app 8765 có chạy không? khởi động: uv --directory app run ytstudio) — ' + (setup && setup.note))
  vid = setup.vid
  plan = pl
  log2(`Video app #${vid}`)

  const pack = await agent(P('Người soát ĐÓNG GÓI (độc lập)', `
Đọc đề xuất app ở ${VDIR}/packaging-app.json. Chốt:
- Tiêu đề: đúng khuôn "${TITLE}" — câu hỏi sụp đổ + tên chủ thể nằm trong ~50 ký tự đầu, không thêm "(Full Documentary)". Được đổi động từ cho đúng sử (Fell / Collapsed / Was Destroyed…). Chỉ đổi nếu có lý do mạnh (vd tên gọi phổ biến hơn trên YouTube Mỹ — kiểm bằng web/YouTube search không đăng nhập) — ghi lý do.
- Chữ thumbnail (user chốt 26/10/2026): 2-4 từ IN HOA như LỜI THOẠI/LỜI KÊU của nhân vật chính, gợi đúng ý chính "tại sao sụp đổ" của video mà không nói hết đáp án (mẫu video 4: "THEY TURNED ON US!"). Không nhắc lại tên đế chế (tiêu đề đã có).
- Concept thumbnail (user chốt 26/10/2026, thay kiểu bản đồ cũ): NHÂN VẬT CẬN MẶT. Trái: 1 nhân vật của đế chế cận mặt (~40% khung), biểu cảm PHÓNG ĐẠI (lông mày lo sợ đầu trong nhướng vọt, mắt trợn con ngươi tí xíu, miệng hét lộ răng, mồ hôi, vạch sốc) — user từng chê bản đầu "không có cảm xúc". Phải: phe đối thủ/mối đe doạ (nhân vật phản diện cười nham hiểm lộ răng + đám đông/biểu tượng), mũi tên đỏ từ mối đe doạ chỉ về nhân vật chính. Nền trời sáng, màu rực; chữ Arial Black trắng + vàng viền đen dày, dấu "!" đỏ, ở góc trên phải; chừa góc dưới phải (đồng hồ YouTube). Trang phục/vũ khí đúng thời kỳ. Mẫu + script: ${ROOT}/kenh/lich-su-toan-tap/video/04-aztec/thumbnails/make_thumb_C.py (SVG vẽ code → Chrome headless). Không thương vong, không ảnh AI. Chọn số concept của app gần nhất.
Ghi ${VDIR}/kiem-cheo.md mục "Cổng ② Tiêu đề + thumbnail" (tạo file nếu chưa có, tiêu đề "# Nhật ký kiểm chéo").`), { label: 'soat-dong-goi', phase: 'Chuẩn bị', schema: S_PACK })

  // research song song theo giai đoạn
  phase('Research')
  const eras = (plan && plan.eras.length === 3) ? plan.eras : [{ name: 'origins', from: '', to: '', focus: 'origins to first peak' }, { name: 'height', from: '', to: '', focus: 'height and turning points' }, { name: 'fall', from: '', to: '', focus: 'decline, fall and legacy' }]
  const parts = await parallel(eras.map((e, i) => () => agent(P(`Researcher giai đoạn ${i + 1}`, `
Research sâu giai đoạn "${e.name}" (${e.from}–${e.to}) của ${A.topic}. Trọng tâm: ${e.focus}.
Dùng web: nguồn học thuật/bảo tàng/Britannica/sách, KHÔNG dùng blog nội dung AI. Cần: mốc thời gian, con số đáng ngạc nhiên đã kiểm, chi tiết giác quan, nhân vật (tuổi + ngoại hình ĐÚNG năm), nơi chốn (dáng công trình ĐÚNG năm), câu nói có nguồn (ghi "is said to" nếu chỉ là tương truyền). Mỗi fact ghi URL nguồn + độ tin (high/medium) + DISPUTED nếu nguồn vênh.
Ghi ${VDIR}/research/part${i + 1}.md (dạng gạch đầu dòng, 40-60 fact).`), { label: `research-${i + 1}`, phase: 'Research', schema: S_DONE })))
  log2(`Research xong ${parts.filter(Boolean).length}/3 phần`)

  // ảnh thật: chạy nền, song song với research-feed/kịch bản
  var photoHunt = agent(P('Người săn ảnh thật', `
Dựng kho ảnh cho video: ${VDIR}/photo-pool/. Danh sách muốn có: ${JSON.stringify((plan && plan.photo_wishlist) || [])} + đọc ${VDIR}/research/part*.md để bổ sung.
- Tìm bằng python3 ${TOOLS}/commons.py "query" (Wikimedia Commons), thêm Library of Congress / The Met open access nếu cần. Chỉ lấy Public domain (hoặc CC BY/CC BY-SA — ghi rõ giấy phép + tác giả, phải ghi trong mô tả).
- Tải bản ≥1600 px cạnh dài (tối thiểu 1000 px) bằng curl với User-Agent "YTStudioResearch/1.0 (personal research project)". Tên file kiểu nguoi-ten-nam.jpg.
- MỞ TỪNG ẢNH ra xem (Read) để chắc đúng người/nơi/năm: loại ảnh sai người, sai thời kỳ, có nhãn viết tay lớn, watermark, ảnh thương vong. Nhớ bài học: ảnh "Franz Ferdinand & Sophie" thật ra là ông với con gái; tranh lễ đăng quang bị ghi nhầm tác giả → đối chiếu trang Commons.
- Mục tiêu 30-45 ảnh. Ghi ${VDIR}/photo-pool/credits.json: [{file, title, year, subject, author, license, source_url, width, height}].`), { label: 'san-anh', phase: 'Ảnh thật', schema: S_DONE })

  // đưa research vào app → app lập bảng fact
  const feed = await agent(P('Người nạp research vào app', `
1. Gộp ${VDIR}/research/part1..3.md thành ${VDIR}/research/all-notes.txt, mở đầu bằng: "RESEARCH NOTES from 3 parallel research agents (verified sources; 'confidence: medium' or DISPUTED items need care — prefer high-confidence facts, never state disputed numbers as certain). Channel angle: tell the COMPLETE life of the empire, origins → turning points → fate. Ad-friendly: war content factual, no gore. ${STYLE_EN} Target length ~${WORDS} words. Suggested story spines: ${JSON.stringify((plan && plan.angles) || [])}".
2. Duyệt cổng ②: python3 ${TOOLS}/ytapp.py act ${vid} a=go "title=${pack ? pack.title : TITLE}" "thumb_text=${pack ? pack.thumb_text : ''}" concept=${pack ? pack.concept : 0} notes=@${VDIR}/research/all-notes.txt
3. Chờ bước ③ tới gate (ytapp.py wait ${vid} 3000). Lỗi thì báo.
4. Lưu bảng fact app: ytapp.py dump ${vid} facts > ${VDIR}/facts-app.json; ytapp.py dump ${vid} angles > ${VDIR}/angles-app.json. Chia facts thành 3 phần gần bằng nhau, mỗi phần giữ chỉ số gốc (id = vị trí trong facts-app.json): ${VDIR}/factcheck-in-1.json..3.json dạng [{id, kind, text, source, confidence}].`), { label: 'nap-research', phase: 'Research', schema: S_DONE })
  if (!feed || !feed.ok) throw new Error('Nạp research vào app lỗi: ' + (feed && feed.summary))

  const fc = await parallel([1, 2, 3].map(i => () => agent(P(`Người kiểm fact ${i}/3 (độc lập)`, `
Kiểm TỪNG fact trong ${VDIR}/factcheck-in-${i}.json: mở nguồn ghi kèm + tìm nguồn thứ 2 độc lập. Verdict: keep (đúng), fix (sửa lại cho đúng — viết text mới, nguồn đúng, độ tin), drop (không kiểm được/sai hẳn). Số liệu nhiều nguồn vênh → viết dạng khoảng + "estimates vary". Câu nói không có nguồn gốc chắc → "is said to". Tuổi nhân vật tính đúng theo ngày sinh.
Ghi ${VDIR}/factcheck-out-${i}.json: [{id, verdict, text, source, confidence, note}] — ĐỦ mọi id của file vào.`), { label: `kiem-fact-${i}`, phase: 'Research', schema: S_DONE })))
  log2(`Kiểm fact: ${fc.filter(Boolean).map(x => x.summary).join(' | ')}`)

  const rsOk = await agent(P('Người chốt research (duyệt cổng ③)', `
1. Gộp ${VDIR}/factcheck-out-1..3.json với ${VDIR}/facts-app.json (theo id): bỏ drop, dùng text/source/confidence đã sửa. Kiểm đủ số id. Ghi ${VDIR}/facts-final.json [{kind,text,source,confidence}].
2. Chọn góc kể từ ${VDIR}/angles-app.json + đề xuất ${JSON.stringify((plan && plan.angles) || [])}: góc có xương sống cảm xúc xuyên suốt, không bách khoa.
3. Duyệt: POST http://127.0.0.1:8765/videos/${vid}/act với a=research, n=<số fact>, text0..,kind0..,src0..,conf0.., angle_choice=<góc> (python urllib, xem web.py video_act nhánh "research"). App sẽ tự viết kịch bản.
4. Ghi ${VDIR}/kiem-cheo.md mục "Cổng ③ Research": số giữ/sửa/bỏ + các sửa quan trọng + góc đã chọn.`), { label: 'chot-research', phase: 'Research', schema: S_DONE })
  if (!rsOk || !rsOk.ok) throw new Error('Chốt research lỗi')
}

// ================================================================ 3. Kịch bản
if (FROM <= ORDER.indexOf('script')) {
  phase('Kịch bản')
  const draft = await agent(P('Người giữ khung kịch bản', `
1. Chờ app viết xong kịch bản + QC: python3 ${TOOLS}/ytapp.py wait ${vid} 3600 (bước ④ phải ở gate).
2. Lưu bản app: ytapp.py dump ${vid} script → ${VDIR}/script-v1.md (các đoạn cách nhau 1 dòng trống); qc → ${VDIR}/qc-v1.json.
3. Nếu số từ ngoài khoảng ${WORDS - 250}–${WORDS + 250} (≈${MINUTES} phút app ≈ ${REAL_MIN} phút thật) HOẶC ${A.coldOpen ? 'không mở bằng CẢNH cao trào hoặc câu hỏi sụp đổ chưa xuất hiện trong ~40 từ đầu' : '3 câu đầu chưa nêu câu hỏi sụp đổ'} theo KHUNG kênh HOẶC QC < 34/40 HOẶC >10 chi tiết ngoài bảng fact HOẶC sai KIỂU KỊCH BẢN (đếm bằng code: >18 con số năm; không có sợi chỉ lặp lại; thiếu đoạn "hôm nay còn liên quan"; ngoài 8-10 chương): viết feedback cụ thể bằng tiếng Anh (chép nguyên khối này vào: "${STYLE_EN}"; độ dài mục tiêu, cách nén phần mở đầu thành prologue nhanh, giữ hook mạnh + xương sống, áp mọi lỗi QC, không chi tiết ngoài bảng fact, bớt câu châm ngôn) vào ${VDIR}/feedback-v1.txt, rồi ytapp.py act ${vid} a=script_revise feedback=@${VDIR}/feedback-v1.txt → wait → lưu thành script-v2.md. Làm tối đa 1 lần.
4. Ghi bản làm việc hiện tại thành ${VDIR}/script-work.md và báo số từ + điểm QC.`), { label: 'khung-kich-ban', phase: 'Kịch bản', schema: S_DONE })

  let finalPass = false
  for (let round = 1; round <= 2 && !finalPass; round++) {
    const [factRev, storyRev] = await parallel([
      () => agent(P('Người soát kịch bản — FACT (độc lập)', `
Soát ${VDIR}/script-work.md với ${VDIR}/facts-final.json và web: mọi tên/ngày/số/tuổi/nơi/quan hệ phải đúng; câu nói trích phải có nguồn; chỗ khẳng định quá mức → hạ mức ("reportedly", "almost"). Mỗi lỗi: câu gốc (chép NGUYÊN VĂN, duy nhất trong file) → câu mới + lý do + mức (heavy/medium/light).
Ghi ${VDIR}/audit-facts-r${round}.json [{old,new,reason,severity}].`), { label: `soat-fact-r${round}`, phase: 'Kịch bản', schema: S_VERDICT }),
      () => agent(P('Người soát kịch bản — MẠCH KỂ + CHÍNH SÁCH YouTube (độc lập)', `
Soát ${VDIR}/script-work.md như biên tập viên documentary cho khán giả Mỹ:
- 15 GIÂY ĐẦU theo khung kênh: nêu độ lớn của đế chế (bao lâu/rộng cỡ nào) → nó mất nhanh/đau ra sao → hỏi thẳng ${A.stillExists ? '"why hasn\'t it fallen?"' : '"Why?"'} — rồi mới vào cảnh mở. Mẫu video 2: "This empire lasted 1,123 years. Five times the world wrote it off, and five times it got back up. Then, in fifty-three days, it was gone. Why?". Thiếu câu hỏi này trong 15 giây đầu = lỗi NẶNG. Phần kết phải TRẢ LỜI câu hỏi đó thành lời.
- Hook 30 giây đầu có cái được-mất rõ; xương sống góc kể xuyên suốt; nhịp cảm xúc; kết có câu chốt đọng lại.
- Không lối bách khoa/liệt kê tên; giải nghĩa thuật ngữ lạ; số lớn → làm tròn + so sánh dễ hình dung (vd diện tích so với Texas).
- Câu quan điểm cá nhân ≤ 3; không châm ngôn sáo; không gây sốc vô cớ; không mô tả máu me; không lặp hook/câu của video trước trong kênh (xem ${ROOT}/kenh/lich-su-toan-tap/video/01-austro-hungarian/script-final.md).
- Độ dài mục tiêu ~${WORDS} từ.
- KIỂU KỊCH BẢN ở bối cảnh chung: đếm số con số năm, số tên riêng, số chương; chỉ ra chương ôm nhiều hơn 1 ý, chỗ thiếu câu nối chương, chỗ nói quá. Vi phạm = medium.
- ${CTA} Thiếu hoặc sai khuôn → mức medium: "old" = câu chốt cuối bài (nguyên văn), "new" = chính câu đó + 1 dòng trống + đoạn mời đăng ký.
Mỗi lỗi: câu gốc NGUYÊN VĂN (duy nhất trong file) → câu mới + lý do + mức. Ghi ${VDIR}/audit-story-r${round}.json [{old,new,reason,severity}].`), { label: `soat-mach-ke-r${round}`, phase: 'Kịch bản', schema: S_VERDICT }),
    ])
    const edit = await agent(P('Biên tập viên kịch bản', `
Áp các sửa ở ${VDIR}/audit-facts-r${round}.json và ${VDIR}/audit-story-r${round}.json vào ${VDIR}/script-work.md (bằng code: mỗi "old" phải xuất hiện đúng 1 lần; sửa chồng nhau thì hợp nhất bằng tay). Sửa nào sai sử/sai thời kỳ hoặc làm hỏng mạch thì BỎ và ghi lý do. Giữ phân đoạn (đoạn cách nhau 1 dòng trống).
Lưu bản trước thành ${VDIR}/script-r${round}-before.md. Ghi mục "Cổng ④ Kịch bản — vòng ${round}" vào ${VDIR}/kiem-cheo.md (số chỗ sửa theo mức + các sửa quan trọng).`), { label: `bien-tap-r${round}`, phase: 'Kịch bản', schema: S_DONE })
    const fin = await agent(P('Người kiểm CUỐI kịch bản (độc lập, chưa thấy các vòng trước)', `
Đọc ${VDIR}/script-work.md. Kiểm web MỌI ý mới thêm ở vòng này (so với ${VDIR}/script-r${round}-before.md) + đọc lại toàn bài tìm lỗi fact/thời kỳ/chính sách còn sót. ${CTA} Thiếu → tự thêm; chi tiết nhắc video sau phải kiểm web. Sửa nhỏ còn lại ghi ${VDIR}/audit-final-r${round}.json [{old,new,reason,severity}] và TỰ ÁP vào script-work.md.
pass=true chỉ khi 0 heavy và 0 medium còn lại (kết luận "DUYỆT ĐƯỢC"). Ghi kết luận vào kiem-cheo.md.`), { label: `kiem-cuoi-kb-r${round}`, phase: 'Kịch bản', schema: S_VERDICT })
    finalPass = !!(fin && fin.pass)
    log2(`Kịch bản vòng ${round}: ${finalPass ? 'DUYỆT ĐƯỢC' : 'chưa đạt — ' + (fin ? fin.must_fix.join('; ') : 'agent lỗi')}`)
  }
  if (!finalPass) throw new Error('Kịch bản chưa qua kiểm cuối sau 2 vòng — Claude cần xem tay ' + VDIR + '/script-work.md')

  await agent(P('Người duyệt cổng ④', `
cp ${VDIR}/script-work.md ${VDIR}/script-final.md. Duyệt: python3 ${TOOLS}/ytapp.py act ${vid} a=script_ok script=@${VDIR}/script-final.md. Chờ app chia cảnh xong (ytapp.py wait ${vid} 3600, bước ⑤ gate). Lưu ytapp.py dump ${vid} scenes > ${VDIR}/scenes-v1.json. Báo số đoạn, số từ, số cảnh, tổng giây ước.`), { label: 'duyet-kich-ban', phase: 'Kịch bản', schema: S_DONE })
}

// ================================================================ 4. Chia cảnh + ảnh thật
if (FROM <= ORDER.indexOf('storyboard')) {
  phase('Chia cảnh')
  const sbAudit = agent(P('Người soát STORYBOARD (độc lập)', `
Soát TỪNG cảnh trong ${VDIR}/scenes-v1.json (lời + mô tả hình "visual") theo luật kênh: đúng thời kỳ (công trình/nội thất/bản đồ/biên giới/quân phục/tuổi + ngoại hình nhân vật tại năm đó), đúng nơi xảy ra, không vẽ cái chết/máu/hành quyết, không bịa người có mặt, cảnh đông người/khó vẽ → bản đồ động/biểu tượng/bộ đếm (HyperFrames vẽ 1-2 lớp phẳng), hai cảnh liền nhau không trùng kiểu.
CẢNH MỜI ĐĂNG KÝ (cảnh cuối, lời nhắc video kế tiếp + subscribe): luôn viết lại "new_visual" thành nền tối tĩnh, ít chuyển động, 1 dòng chữ nhỏ ở 1/4 trên${NEXT ? ` ("Next: ${NEXT}")` : ''}; để TRỐNG vùng giữa và dưới cho 2 ô End Screen của YouTube (ô video bên trái, nút subscribe tròn bên phải); không vẽ nút/chữ "SUBSCRIBE" giả, không nhân vật, không bản đồ.
Mỗi cảnh cần sửa: viết lại "new_visual" đầy đủ bằng tiếng Anh (cụ thể: năm, tuổi, râu tóc, trang phục, màu, số người, thẻ ngày/nơi) + reason + severity. Ghi ${VDIR}/audit-storyboard.json [{n,new_visual,reason,severity}].`), { label: 'soat-storyboard', phase: 'Chia cảnh', schema: S_VERDICT })
  const hunt = (typeof photoHunt !== 'undefined') ? await photoHunt : null
  if (hunt) log2('Kho ảnh: ' + hunt.summary)
  const match = agent(P('Người ghép ảnh thật vào cảnh', `
Kho ảnh ${VDIR}/photo-pool/ (credits.json). Cảnh: ${VDIR}/scenes-v1.json. Chọn ~15% số cảnh (không hơn 18%) hợp NHẤT với ảnh thật: ảnh phải đúng người/nơi/vật/năm mà lời đọc đang nói ĐÚNG LÚC đó (mở từng ảnh ra xem). Không dùng ảnh cho cảnh lời kể lệch (vd ảnh lính Đức cho câu nói quân Áo-Hung). Rải đều cả video, không 2 ảnh sát nhau trừ khi cùng mạch.
Ghi ${VDIR}/photo-map.json [{n, file, credit}] — credit dạng "Tác giả, Tên tác phẩm (năm). Nguồn/Giấy phép".`), { label: 'ghep-anh', phase: 'Chia cảnh', schema: S_DONE })
  const [sb, mt] = [await sbAudit, await match]
  const applySb = await agent(P('Người áp storyboard vào app (duyệt cổng ⑤ ⑥)', `
1. Thẩm từng sửa trong ${VDIR}/audit-storyboard.json (bỏ sửa nào sai sử — ghi lý do), rồi áp: python3 ${TOOLS}/ytapp.py act ${vid} a=edit n=<n> visual="<new_visual>" (giữ nguyên text lời).
2. Duyệt ⑤: ytapp.py act ${vid} a=storyboard_ok → wait.
3. Đặt loại cảnh ĐÚNG: cảnh trong ${VDIR}/photo-map.json → kind=photo, TẤT CẢ cảnh còn lại → kind=code (KHÔNG có cảnh image/Gemini): ytapp.py act ${vid} a=toggle_kind n=<n> kind=<photo|code>. Kiểm lại bằng dump scenes.
4. Duyệt ⑥ (không có cảnh ảnh AI nên không cần vẽ nhân vật): ytapp.py act ${vid} a=cast_ok → wait.
5. Nạp ảnh thật: ytapp.py photo ${vid} <n> ${VDIR}/photo-pool/<file> "<credit>" cho từng mục photo-map. Cắt nhãn lưu trữ/viền xước bằng PIL trước khi nạp nếu có.
6. Ghi mục "Cổng ⑤ Chia cảnh" + "Ghép ảnh thật" vào ${VDIR}/kiem-cheo.md. Lưu dump scenes > ${VDIR}/scenes-final.json.`), { label: 'ap-storyboard', phase: 'Chia cảnh', schema: S_DONE })
  const phv = await agent(P('Người kiểm ẢNH THẬT (độc lập)', `
Mở TỪNG file photo-NNN.* trong ${ROOT}/app/data/videos/${vid}/ và đối chiếu với lời + visual của cảnh đó (${VDIR}/scenes-final.json) và credit: đúng người/nơi/năm? giấy phép dùng được? nguồn ghi đúng tác giả (kiểm trang Commons)? ảnh đủ nét (ghi ảnh < 1000 px)? không thương vong/không nhạy cảm?
pass=true khi mọi ảnh đạt. Sai → must_fix ghi rõ cảnh + cách sửa (đổi ảnh/chuyển về code). Ghi ${VDIR}/audit-photos.json + mục "Cổng ⑦ Ảnh thật" trong kiem-cheo.md.`), { label: 'kiem-anh', phase: 'Chia cảnh', schema: S_VERDICT })
  if (phv && !phv.pass) {
    await agent(P('Người sửa ảnh thật', `Sửa theo danh sách: ${JSON.stringify(phv.must_fix)}. Đổi ảnh (ytapp.py photo) hoặc chuyển cảnh về code (toggle_kind kind=code). Ghi vào kiem-cheo.md.`), { label: 'sua-anh', phase: 'Chia cảnh', schema: S_DONE })
  }
  await agent(P('Người duyệt cổng ⑦', `python3 ${TOOLS}/ytapp.py act ${vid} a=scenes_ok (nếu app báo thiếu ảnh thật → nạp lại hoặc chuyển cảnh đó về code, rồi duyệt lại). Báo tỷ lệ cảnh ảnh thật / tổng cảnh.`), { label: 'duyet-anh', phase: 'Chia cảnh', schema: S_DONE })
}

// ================================================================ 5. Giọng
if (FROM <= ORDER.indexOf('voice')) {
  phase('Giọng')
  const tts = await agent(P('Người làm giọng', `
1. Soạn bản đọc: python3 ${TOOLS}/ytapp.py act ${vid} a=delivery → wait. Lưu ytapp.py dump ${vid} delivery > ${VDIR}/delivery.json.
2. Kiểm bằng code: ghép text của delivery, so TỪNG TỪ với ${VDIR}/script-final.md (bỏ dấu câu, chữ thường). Chỉ được khác kiểu đọc (St → Saint, & → and, số → chữ). Khác nội dung → sửa delivery (Store) cho khớp. Chỉ đạo (style) KHÔNG được trích chữ của lời thoại trong ngoặc (Gemini hay đọc to chỉ đạo khi nó chứa chữ của lời) — viết lại chỉ đạo đó chỉ tả cảm xúc/nhịp.
${WPM > 130 ? `2b. TỐC ĐỘ ĐỌC mục tiêu ~${WPM} từ/phút (Gemini Charon tự đọc ~125). Thêm chỉ đạo nhịp nhanh vào style của bản đọc CHO RIÊNG video này (vd "brisk, energetic documentary pace, no long pauses" — không đổi cài đặt chung của app; đọc code app xem style lấy từ đâu). THỬ TRƯỚC trên 2 đoạn đầu bằng tts.gemini_speak (tốn vài trăm đồng), đo từ/phút bằng ffprobe; ghi kết quả vào ${VDIR}/pace-test.md và giữ file mp3 thử ở ${VDIR}/pace-test.mp3 cho user nghe. Nếu sau khi đọc cả bài tốc độ thật vẫn < ${WPM - 10} từ/phút: tăng tốc voice.mp3 bằng ffmpeg atempo (giữ cao độ) vừa đủ để đạt ~${WPM - 5}, KHÔNG quá 1.15 lần; giữ bản gốc thành voice-goc-toc-do.mp3. Việc tăng tốc phải làm XONG trước bước kiểm Whisper/dựng mốc. Báo tốc độ cuối + hệ số atempo đã dùng.
` : ''}3. Đọc giọng (đã được user duyệt chi phí ~450đ/phút): ytapp.py act ${vid} a=gemini_tts → chờ tới khi ${ROOT}/app/data/videos/${vid}/voice.mp3 mới + voice.vnd có (ytapp.py wait ${vid} 3600; lỗi "content_blocked" → chạy lại 1 lần; vẫn lỗi thì báo, KHÔNG thử liên tục).
4. Báo độ dài giọng (ffprobe) + số tiền (voice.vnd).`), { label: 'lam-giong', phase: 'Giọng', schema: S_DONE })
  if (!tts || !tts.ok) throw new Error('Làm giọng lỗi: ' + (tts && tts.summary))
  const stt = await agent(P('Người kiểm giọng bằng Whisper + sửa + mốc thật', `
D=${ROOT}/app/data/videos/${vid}
1. python3 ${TOOLS}/stt_check.py $D/voice.mp3 ${VDIR}/delivery.json ${VDIR}/stt → đọc từng chỗ lệch. Lỗi thật: đọc to lời chỉ đạo (LEAK), đọc lặp câu, bỏ câu, đọc sai chữ (không tính tên riêng nước ngoài Whisper viết khác chính tả).
2. Sửa CÓ MỤC TIÊU (không đọc lại cả bài): đọc riêng câu hỏng bằng tts.gemini_speak([câu], key, out, voice Charon, style kênh, model trong cài đặt) rồi cắt ghép bằng ffmpeg vào đúng khoảng lặng quanh chỗ hỏng (silencedetect), giữ bản gốc thành voice-v1-loi.mp3. Cách làm video 1 ghi ở ${ROOT}/kenh/lich-su-toan-tap/video/01-austro-hungarian/kiem-cheo.md (Cổng ⑧). Chạy lại stt_check tới khi sạch.
3. Dựng voice.srt MỐC THẬT: giữ nguyên danh sách câu/cue app đang có trong $D/voice.srt, chỉ thay mốc bằng thời điểm Whisper nghe thấy từ đầu câu (difflib khớp từ). Kiểm bằng media.align_scenes không có cảnh <2,5 s hay >17 s bất thường.
4. Dựng phụ đề hiển thị: cd ${ROOT}/app && uv run python ${TOOLS}/captions.py ${vid} ${VDIR}/stt/voice.json (dùng file Whisper của bản giọng CUỐI). Yêu cầu: mid_sentence_ending_on_function_word rỗng, after_app_split == captions.
5. Ghi mục "Cổng ⑧ Giọng" vào ${VDIR}/kiem-cheo.md.`), { label: 'kiem-giong', phase: 'Giọng', schema: S_DONE })
  const vv = await agent(P('Người kiểm giọng CUỐI (độc lập)', `
D=${ROOT}/app/data/videos/${vid}. Chạy lại python3 ${TOOLS}/stt_check.py $D/voice.mp3 ${VDIR}/delivery.json ${VDIR}/stt-verify: không còn LEAK/lặp/bỏ câu. Kiểm các chỗ đã cắt ghép (xem kiem-cheo.md): không vấp, không mất chữ (Whisper + silencedetect quanh điểm nối). Kiểm $D/captions.srt: đo lệch mốc bắt đầu so với lúc giọng vang lên (năng lượng âm thanh) — trung vị < 0,15 s, không phụ đề nào lệch > 0,6 s; không phụ đề 3+ dòng (≤110 ký tự). pass=true nếu đạt.`), { label: 'kiem-giong-cuoi', phase: 'Giọng', schema: S_VERDICT })
  if (!vv || !vv.pass) throw new Error('Giọng/phụ đề chưa đạt: ' + (vv ? vv.must_fix.join('; ') : 'agent lỗi'))
  await agent(P('Người duyệt cổng ⑧', `python3 ${TOOLS}/ytapp.py act ${vid} a=voice_ok — app bắt đầu vẽ HyperFrames (8 luồng Opus, ~40 phút cho 25 phút video) rồi render (~20 phút). Chỉ xác nhận app đã chuyển sang bước ⑨ running rồi trả về.`), { label: 'duyet-giong', phase: 'Giọng', schema: S_DONE })
}

// ================================================================ 6. Dựng hình
if (FROM <= ORDER.indexOf('visuals')) {
  phase('Dựng hình')
  const r = await agent(P('Người trông render', `
Chờ app vẽ + render xong: lặp python3 ${TOOLS}/ytapp.py wait ${vid} 540 (mỗi lệnh ≤ 9 phút) tới khi bước ⑨ không còn running (tối đa ~3 giờ). Theo dõi ${ROOT}/app/data/videos/${vid}/hf/render.log.
Nếu lỗi: đọc log; lỗi render do tài nguyên → ytapp.py act ${vid} a=retry (render dùng --resume) tối đa 2 lần; lỗi 1 đoạn HyperFrames (lint/parse) → báo đoạn nào, đừng tự viết lại cả video.
Xong: báo độ dài video.mp4 (ffprobe) + số đoạn seg-NN + thời gian vẽ/render nếu đọc được.`), { label: 'trong-render', phase: 'Dựng hình', schema: S_DONE })
  if (!r || !r.ok) throw new Error('Dựng hình lỗi: ' + (r && r.summary))
}

// ================================================================ 7. Soát hình (vòng lặp)
const lows = []
if (FROM <= ORDER.indexOf('qa')) {
  phase('Soát hình')
  for (let round = 1; round <= MAX_QA_ROUNDS; round++) {
    const prep = await agent(P('Người chuẩn bị tấm soát', `
D=${ROOT}/app/data/videos/${vid}. Tạo tấm ghép: bash ${TOOLS}/sheets.sh $D/video.mp4 ${VDIR}/qa-r${round} 5
Lập bảng đoạn: mốc bắt đầu/kết thúc của từng hf/compositions/seg-NN.html trong video (đọc $D/hf/index.html: data-start/data-duration của từng đoạn).
Chia các tấm thành 3 nhóm liên tục theo thời gian, số tấm gần bằng nhau (from/to = giây). Trả video path, segments, groups.`), { label: `chuan-bi-soat-r${round}`, phase: 'Soát hình', schema: S_SEGS })
    if (!prep) throw new Error('Không tạo được tấm soát')
    const segTable = JSON.stringify(prep.segments)
    const lookers = prep.groups.map((g, i) => () => agent(P(`Người soát hình bằng mắt ${i + 1}/3 (độc lập)`, `
Xem (Read) từng tấm: ${g.sheets.join(', ')} (mỗi tấm 9 khung, góc phải ghi giây). Đối chiếu lời + visual các cảnh trong khoảng ${g.from}-${g.to}s (${VDIR}/scenes-final.json, mốc theo ${ROOT}/app/data/videos/${vid}/voice.srt). Khi nghi thì trích thêm khung bằng ffmpeg -ss <t> để xem rõ.
Tìm: sai thời kỳ (công trình/bản đồ/biên giới/quân phục/tuổi, râu tóc nhân vật), hình gây hiểu sai (vật trông như tay đứt, người trông như đang bắn người khác), máu me, chữ/số sai hoặc tràn khung/đè phụ đề/bị cắt mép, hình không khớp lời đang đọc, khung trống/đen, nhân vật méo.
${round > 1 ? `Vòng ${round}: tập trung kiểm các chỗ đã sửa (xem ${VDIR}/qa-r${round - 1}-fixes.md) + lỗi nặng/vừa mới; lỗi nhẹ mới chỉ ghi light.` : ''}
Mức: heavy (phải sửa trước khi đăng), medium (nên sửa), light (chi tiết). seg = số đoạn theo bảng ${segTable}.`), { label: `soat-mat-r${round}-${i + 1}`, phase: 'Soát hình', schema: S_FINDINGS }))
    const coders = round === 1 ? [0, 1].map(k => () => agent(P(`Người soát CHỮ/SỐ trên hình ${k + 1}/2 (đọc mã)`, `
Đọc mã các đoạn ${k === 0 ? 'nửa đầu' : 'nửa sau'} trong ${ROOT}/app/data/videos/${vid}/hf/compositions/ (bảng đoạn ${segTable}). Mọi chữ/số/ngày/tên/nhãn bản đồ/bộ đếm/trích dẫn trên hình phải khớp ${VDIR}/facts-final.json + script-final.md; số trung gian trong bộ đếm/biểu đồ không được bịa; tên nước/vùng đúng năm; không ngoặc kép cho câu diễn giải; lỗi cú pháp style làm tràn khung. t = giây trong video.`), { label: `soat-chu-r1-${k + 1}`, phase: 'Soát hình', schema: S_FINDINGS })) : []
    const found = (await parallel([...lookers, ...coders])).filter(Boolean).flatMap(x => x.findings)
    const must = found.filter(f => f.severity !== 'light')
    found.filter(f => f.severity === 'light').forEach(f => lows.push({ round, ...f }))
    log2(`Soát vòng ${round}: ${must.filter(f => f.severity === 'heavy').length} nặng, ${must.filter(f => f.severity === 'medium').length} vừa, ${found.length - must.length} nhẹ`)
    if (!must.length) break
    if (round === MAX_QA_ROUNDS) { log2('Hết số vòng soát mà vẫn còn lỗi nặng/vừa — báo user.'); lows.push(...must.map(f => ({ round, unresolved: true, ...f }))); break }

    // chia việc sửa theo nhóm đoạn không chồng nhau (tối đa 3 agent)
    const bySeg = {}
    must.forEach(f => { (bySeg[f.seg] = bySeg[f.seg] || []).push(f) })
    const segs = Object.keys(bySeg).map(Number).sort((a, b) => a - b)
    const nGroups = Math.min(3, segs.length)
    const groups = Array.from({ length: nGroups }, (_, i) => segs.filter((_, k) => Math.floor(k * nGroups / segs.length) === i))
    await parallel(groups.map((gs, i) => () => agent(P(`Người sửa hình nhóm ${i + 1} (chỉ được sửa seg ${gs.join(', ')})`, `
Sửa trong ${ROOT}/app/data/videos/${vid}/hf/compositions/seg-NN.html với NN ∈ {${gs.map(n => String(n).padStart(2, '0')).join(', ')}} — KHÔNG đụng file khác, KHÔNG sửa voice.srt/scenes (đổi là app vẽ lại hết).
Trước khi sửa: cp mỗi file sang ${VDIR}/qa-r${round}-backup/. Lỗi cần sửa: ${JSON.stringify(gs.flatMap(s => bySeg[s]))}
- Thẩm lại từng lỗi trước khi sửa: lỗi "sai thời kỳ" phải kiểm nguồn (năm đó trông thế nào) — agent soát có thể sai. Không đồng ý thì ghi lý do, không sửa.
- Đọc skill HyperFrames (${ROOT}/.agents/skills/) khi cần; giữ đúng mốc thời gian, chuyển cảnh mượt, không cắt cứng.
- Kiểm cú pháp: chụp khung tại các mốc đã sửa (npx --yes hyperframes@0.8.75 snapshot trong ${ROOT}/app/data/videos/${vid}/hf, --at <giây> --describe false) và Read ảnh xem đã đúng.
Ghi (append) ${VDIR}/qa-r${round}-fixes.md: mỗi lỗi → đã sửa gì / vì sao không sửa, kèm mốc giây.`), { label: `sua-hinh-r${round}-${i + 1}`, phase: 'Soát hình', schema: S_DONE })))
    const rr = await agent(P('Người ráp lại + kiểm điểm sửa (độc lập)', `
1. So các file đã sửa với ${VDIR}/qa-r${round}-backup/ (diff) — chỉ các đoạn trong danh sách bị đổi, không vỡ cấu trúc template/script.
2. Ráp lại: python3 ${TOOLS}/ytapp.py act ${vid} a=repack → lặp ytapp.py wait ${vid} 540 tới khi xong (~20 phút). Kiểm hf/render.log: app KHÔNG được gọi Claude vẽ lại đoạn nào (nếu có → dừng, báo).
3. Trên video mới: trích khung tại từng mốc trong ${VDIR}/qa-r${round}-fixes.md và kiểm từng điểm sửa đã đạt. pass=true nếu mọi điểm nặng/vừa đã sửa đạt.`), { label: `rap-lai-r${round}`, phase: 'Soát hình', schema: S_VERDICT })
    if (rr && !rr.pass) log2('Vòng sửa chưa đạt hết: ' + rr.must_fix.join('; '))
  }
}

// ================================================================ 8. Hoàn thiện
phase('Hoàn thiện')
const fin = await parallel([
  () => agent(P('Người làm đuôi kết', `
bash ${TOOLS}/outro.sh ${vid} ${TAIL} → video-final.mp4 (đuôi ${TAIL} s, cùng độ phân giải với video.mp4). Kiểm: ffprobe video-final.mp4 cùng width/height với video.mp4 và dài hơn đúng ~${TAIL} s; ffmpeg -v error giải mã 20 s cuối không lỗi; trích 6 khung ở đuôi: phụ đề cuối (nếu có) mờ đi → giữ khung cuối (KHÔNG phụ đề) → mờ về đen → đen hẳn; âm thanh im ở đuôi. Đạt thì: cd ${ROOT}/app/data/videos/${vid} && mv video-final.mp4 video.mp4. Xoá các bản render trung gian mà workflow tạo trong thư mục này (video-draft*.mp4, video-final-v*.mp4) — chỉ giữ 1 video.mp4 hoàn chỉnh; KHÔNG xoá gì khác. Báo độ dài cuối.`), { label: 'duoi-ket', phase: 'Hoàn thiện', schema: S_DONE }),
  () => agent(P('Người soát MÔ TẢ + THUMBNAIL (độc lập)', `
D=${ROOT}/app/data/videos/${vid}. Đọc metadata app (ytapp.py dump ${vid} package) + $D/thumbnail.jpg (Read xem ảnh).
- Mô tả: 1-2 dòng đầu có tên chính + từ khoá tìm kiếm; chương (mốc 00:00 đầu tiên, tên chương khớp nội dung, mốc tăng dần, đủ ≥10 s); mục "Image credits" đủ MỌI ảnh thật đã dùng (so với scenes kind=photo) với tác giả + giấy phép (CC phải ghi tên giấy phép); không câu "NO AI"; không link lạ.
- Tag 8-15 cái, không nhồi.
- Thumbnail (kiểu NHÂN VẬT CẬN MẶT, user chốt 26/10/2026): TỰ DỰNG bằng script theo mẫu ${ROOT}/kenh/lich-su-toan-tap/video/04-aztec/thumbnails/make_thumb_C.py, đúng concept + chữ đã chốt ở cổng ②; lưu thumbnails/thumb-A.jpg (1920x1080) + bản 320x180 rồi chép đè $D/thumbnail.jpg. Read lại để soát: biểu cảm có PHÓNG ĐẠI rõ chưa (nhìn cỡ 320x180 vẫn thấy hoảng/sợ), chữ không bị cắt mép, không đè lên mặt, góc dưới phải trống, đúng thời kỳ, không thương vong. KHÔNG làm bản B / A/B test (user bỏ từ video 4). Ghi "user chưa duyệt thumbnail" trong upload.md.
Sửa được thì sửa trong app (Store) và ghi lại; nặng thì báo. Ghi ${VDIR}/upload.md: tiêu đề, mô tả (bản cuối), tag, file video/thumbnail/phụ đề (subtitles.srt), cài đặt khi tải lên (Not made for kids · Altered/synthetic content = No · Paid promotion = No · Category Education · Language English · End Screen: bắt đầu tại mốc cảnh mời đăng ký (ghi mốc mm:ss, lấy từ voice.srt; tối đa 20 s cuối), 2 phần tử = Video (chọn video trước của kênh) bên trái + Subscribe bên phải · lịch: ${A.publishAt || 'Thứ Bảy kế tiếp 12:00 ET (23:00 VN)'}).`), { label: 'soat-mo-ta', phase: 'Hoàn thiện', schema: S_VERDICT }),
])

const hook = await agent(P('Người soát 30 GIÂY ĐẦU trên bản cuối (độc lập)', `
D=${ROOT}/app/data/videos/${vid}. Đây là đoạn quyết định thuật toán có đẩy video hay không (video 2 của kênh: người xem bỏ đi sau ~6 giây). Soát trên $D/video.mp4 BẢN CUỐI (đã có đuôi), không soát trên kịch bản.
1. Trích 1 khung/giây cho 0-30 s (ffmpeg -ss 0 -t 30 -vf fps=1), ghép tấm và Read xem từng khung.
2. Cắt tiếng 0-30 s, chạy Whisper (python3 ${TOOLS}/stt_check.py hoặc venv .stt) lấy lời + mốc từng câu.
Kiểm: (a) giây 0 đã có hình nội dung + giọng (không logo/nhạc dạo/màn đen > 0,5 s); (b) ${A.coldOpen ? 'giây 0-15 là CẢNH cao trào đúng như kịch bản, hình khớp lời' : 'câu hỏi sụp đổ'} và câu hỏi sụp đổ đã được nói trước giây 15; (c) hình đổi/chuyển động ít nhất mỗi ~4 s, không khung đứng yên lâu; (d) giọng khớp hình, không vấp/lặp/khoảng lặng > 1,2 s; (e) không thương vong/máu, chữ trên hình đọc được và đúng bảng fact.
Ghi ${VDIR}/hook-30s.md (mỗi điểm: đạt/không + mốc giây + ảnh khung). Lỗi nặng thì KHÔNG tự sửa — báo trong must_fix để user quyết. pass=true nếu (a)-(e) đều đạt.`), { label: 'soat-30s-dau', phase: 'Hoàn thiện', schema: S_VERDICT })
if (hook && !hook.pass) lows.push({ hook30s: true, unresolved: true, must_fix: hook.must_fix })

const note = await agent(P('Người viết FILE NOTE video', `
Viết ${ROOT}/kenh/lich-su-toan-tap/video/${A.slug}.md theo đúng khung của ${ROOT}/kenh/lich-su-toan-tap/video/01-austro-hungarian.md: trạng thái (XONG, CHỜ BẠN XEM), đóng gói, nội dung (góc kể, hook, kết, số đoạn/từ, số fact giữ/sửa/bỏ), hình + giọng (số cảnh, tỷ lệ ảnh thật, độ dài, lỗi TTS đã sửa), chi phí (voice.vnd), việc bạn cần kiểm (hook, kết, câu quan điểm, các mốc giây đã cắt ghép giọng, chỗ nghi ngờ), chỗ chưa ổn đã biết, video cuối (đường dẫn, độ dài, dung lượng), lịch sử sửa (tóm từ ${VDIR}/kiem-cheo.md).
Lỗi NHẸ còn lại chưa sửa (để user quyết): ${JSON.stringify(lows).slice(0, 12000)}
Kết quả hoàn thiện: ${JSON.stringify(fin).slice(0, 3000)}
Thêm 1 dòng vào ${ROOT}/kenh/lich-su-toan-tap/video-log.csv nếu chưa có (tieu_de,,). Trả tóm tắt 8-12 dòng tiếng Việt cho user.`), { label: 'file-note', phase: 'Hoàn thiện', schema: S_DONE })

return { vid, slug: A.slug, note: note && note.summary, lows: lows.length, finishing: fin }
