
# FCC ミニデモ（可計算解析フレンドリー）

このフォルダには、有限閉包理論（FCC）の**スコープ内デモ**が入っています。依存なしで Python だけで動きます。

## ファイル
- `fcc_demo.py` — メインデモ。以下を表示します:
  1. ρ_C（√2 の速収束コーシー名）→ ρ_K（K(α)=1/(1+α^2)）の**有理解区間**。
  2. 有限帯域正性：`δ = 1/(1+Γ^2)`（例：Γ=3→δ=1/10）。
  3. K区間からの単調二分探索による**α区間の回復**（ρ_K→ρ_C）。
  4. Σ₁ 証明書の雛形（`certificate_sigma1.csv` のプレビュー）。

- `certificate_sigma1.csv` — **Σ₁ 証明書風の表**：すべて `p/q` の有理数で、第三者がそのまま検証できます。

## 実行
```bash
python fcc_demo.py
```

## 注意
- 本デモは**原理の最小モデル**です。核として K(α)=1/(1+α^2) を用い、単調性と有限帯域の正性を明示することで、
  ρ_K の**可計算変換**と**Σ₁ 検証可能性**の直観を示します。
- 小数は使わず `Fraction` のみを使うため、**丸め誤差ゼロ**で挙動を追えます。


## Figures (SVG, Word-friendly)
- figs/fig1_tri_rep_equivalence.svg
- figs/fig2_finite_band_positivity.svg
- figs/fig3_outward_rounding_pipeline.svg
- figs/fig4_admissibility_geometry.svg
- figs/fig5_traceability_convergence.svg
- figs/fig6_lineage_matrix.svg

