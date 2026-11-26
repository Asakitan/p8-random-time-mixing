# 八站点量子链的随机时间均匀混合

**证明署名：** Chain.Ren · 独立研究 · [完整证明](PROOF.md) · 版本日期：2026-11-26

[固定版本证明](https://github.com/Asakitan/p8-random-time-mixing/blob/proof-v1.0.0/PROOF.md) · [GitHub Release 与公开时间](https://github.com/Asakitan/p8-random-time-mixing/releases/tag/proof-v1.0.0) · [引用信息](CITATION.cff)

对单位均匀耦合的八站点 $XY$ 链，从同一组 17 个实际时刻按一套正概率随机选择读出时刻，不管从哪个站点开始，到每个站点的平均概率都精确为 $1/8$。这是随机时间平均，不是某个单一时刻的均匀混合。

[Kang 原始论文及未决范围](https://arxiv.org/html/2609.14463v1) · [完整证明](PROOF.md) · [MIT 许可证](LICENSE)

## 复核

```sh
python -B verify.py
```

脚本只需 Python 3.9+ 标准库。它用有理数核证 17 个时间对应的精确权重严格为正，并另核对 216 个相位格点的整数矩证书。

本仓库给出可复核证明；不主张已经核定首证优先权。
