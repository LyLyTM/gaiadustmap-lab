# gaiadustmap-lab

Kiểm toán số học chính xác (phân số `Fraction`) đối với abstract của
Bingqiu Chen, Haibo Yuan, Jian Gao, *Three-dimensional dust density
map of the Milky Way from Gaia DR4 XP reddenings*,
[arXiv:2612.46992](https://arxiv.org/abs/2612.46992) (nộp 29/12/2026).
Chỉ đọc abstract chính thức; lab này không chạy lại mô hình Bayes
gốc. Thư viện chuẩn thuần, không phụ thuộc ngoài.

## Abstract nói gì

- Hiệu chuẩn reddening XP của Gaia DR4 theo đo cặp sao LAMOST, rồi
  dùng reddening + parallax của khoảng 504 triệu sao để dựng bản đồ
  mật độ bụi 3D trên lưới vươn tới 12 kpc từ Mặt Trời; cấu trúc bụi
  được nghiên cứu trong vòng 5 kpc.
- Lưới toàn bầu trời: góc 3,44′, 512 vỏ xuyên tâm; vỏ đầu 0–50 pc,
  511 vỏ còn lại cách đều theo log từ 50 pc tới 12 kpc. Mô hình
  Bayes đa thang tính cả bất định khoảng cách và reddening.
- Mẫu kiểm tra cuối 3,05 triệu sao: reddening của sao vượt dự đoán
  bản đồ một median chỉ 0,94 mmag.
- 2,80 triệu sao trong 1,25 kpc: khớp nhất với reddening quang phổ
  cặp sao trong 5 bản đồ so sánh, NMAD chỉ 24 mmag.

Abstract không in: cỡ mẫu hiệu chuẩn LAMOST, NMAD của 4 bản đồ còn
lại hay biên thắng, sai số theo khoảng cách, đơn vị/giá trị điển
hình của mật độ bụi, tỉ lệ voxel có sao, 2,80 triệu có phải tập con
của 3,05 triệu hay không, khoảng tin cậy.

## Phát hiện của lab

1. **Lưới mịn hơn dữ liệu hơn một bậc**: pixel 3,44′ khớp HEALPix
   nside=1024 (3,435′; abstract không nêu HEALPix) → 12.582.912
   pixel × 512 vỏ = 6.442.450.944 voxel, gấp 12,78 lần số sao
   504 triệu: chỉ 0,078 sao/voxel, ~40,1 sao mỗi cột pixel. Phần lớn
   voxel không chứa sao nào trực tiếp — bản đồ là sản phẩm của mô
   hình Bayes đa thang lấp khoảng trống, không phải đếm sao từng ô.
2. **Voxel kéo dài theo bán kính ~10,78:1 ở mọi khoảng cách**: vỏ
   log tăng 1,078%/vỏ (240^(1/511)), trong khi pixel ngang là
   0,100% khoảng cách. Ở 1,25 kpc vỏ dày 13,5 pc so với bề ngang
   1,25 pc; ở 12 kpc là 129 pc so với 12 pc. Vỏ đầu còn cực đoan
   hơn: 0–50 pc so với bề ngang 0,05 pc tại 50 pc. "Độ phân giải
   3,44′" chỉ là độ phân giải ngang; theo chiều sâu thô hơn ~11 lần.
3. **Lưới vươn xa hơn vùng nghiên cứu nhiều**: 12 kpc so với 5 kpc
   là thể tích gấp 13,8 lần; vùng nghiên cứu chỉ 125/1728 = 7,23%
   thể tích lưới, dù chứa ~430/512 vỏ (84%) vì vỏ log dồn gần.
   Vùng kiểm tra gần 1,25 kpc chứa ~301/512 vỏ.
4. **Mẫu kiểm tra rất nhỏ so với dữ liệu dựng**: 3,05 triệu =
   0,605% của 504 triệu sao. Nếu 2,80 triệu sao gần là tập con của
   mẫu kiểm tra thì 91,8% mẫu kiểm tra nằm trong 1,25 kpc — kiểm
   chứng chủ yếu ở vùng gần, trong khi lưới tới 12 kpc; abstract
   không nói quan hệ hai mẫu.
5. **Bias nhỏ hơn scatter 25,5 lần**: median lệch 0,94 mmag
   (~0,087% thông lượng) so với NMAD 24 mmag (~2,19% thông lượng).
   Nhưng với n=3,05 triệu, sai số chuẩn minh họa của median là
   ~0,017 mmag, nên 0,94 mmag bằng ~55 SE — "chỉ 0,94" là nhỏ theo
   thang vật lý nhưng không phải nhiễu thống kê; nó là hệ thống còn
   lại của hiệu chuẩn/mô hình (minh họa: hai con số có thể từ hai
   mẫu khác nhau).
6. **"Khớp nhất trong 5 bản đồ" không có biên**: abstract không in
   NMAD của 4 bản đồ đối thủ, nên không biết thắng 24 so với 24,1
   hay 24 so với 40 mmag, và không có CI để biết thứ hạng có chắc
   hay không ở n=2,80 triệu (SE của NMAD không suy được nếu không
   biết phân bổ và tương quan không gian).

## Chạy

```bash
python3 -m unittest -v   # 14 test
python3 benchmark.py     # 6 bảng kiểm toán
```

## English summary

Exact-arithmetic audit of the abstract of Chen, Yuan & Gao,
arXiv:2612.46992 (Gaia DR4 3D dust map). Findings: the 3.44′ × 512
grid implies ~6.44 billion voxels (HEALPix nside=1024 assumed) for
504M stars — 0.078 stars/voxel, so most voxels are model-filled, not
star-counted; log shells (+1.078%/shell) make voxels ~10.8× longer
radially than transversely at every distance (129 pc vs 12 pc at
12 kpc), so 3.44′ is transverse-only resolution; the studied 5 kpc
sphere is 7.23% of the 12 kpc grid volume yet holds ~430/512 shells;
the 3.05M test sample is 0.605% of the input stars and, if the 2.80M
near sample is its subset, 91.8% of validation sits within 1.25 kpc;
the 0.94 mmag median excess is 25.5× smaller than the 24 mmag NMAD
but ~55 illustrative median standard errors, i.e. residual
systematics rather than noise; "closest of five maps" prints no
rival NMADs or margin. Standard library only; 14 tests.
