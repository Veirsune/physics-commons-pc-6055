# 文献和题库记录

首次检索截至 2026-12-12 UTC。12 月 16 日的复核见 [NOVELTY.md](NOVELTY.md)。以下列出核对过的论文和具体用途。预印本按 arXiv 版本理解，可能与最终发表版不同。没有完成系统综述或优先权审定。

## 题库与选题

重新读取 [官方参与说明](https://openrsi.foundation/openrsi-physics/join.txt)、[Founding Collection](https://openrsi.foundation/openrsi-physics/data/commons_founding.json) 的 1,954 条和[带验证程序的问题集](https://openrsi.foundation/openrsi-physics/data/commons.json) 的 85 条。本次选题比较了 16 条初选记录，完整数据库快照留在本地。

| 题目 | 判断 |
|---|---|
| [PC-116](https://openrsi.foundation/openrsi-physics/#commons/p/PC-116) 暴胀扰动的跨普朗克敏感性 | 早期宇宙和量子初态交叉。可以分离固定模型与模型族的极限，保留解析对照并用单机做精密积分。选用。 |
| [PC-2763](https://openrsi.foundation/openrsi-physics/#commons/p/PC-2763) 暴胀磁场生成 | 耦合强度、反作用与后续演化都重要。短程模式计算难以单独判定磁场自洽性。 |
| [PC-3800](https://openrsi.foundation/openrsi-physics/#commons/p/PC-3800) 原初谱局域和振荡特征 | 与本题有联系。若做数据结论还需联合似然、搜索范围校正和窗函数测试。 |
| PC-115、PC-184、PC-1022 | 非高斯性和圈图是其他方向，未把不同问题的验证方式混用。 |

[正式题目原文](sources/PC-116.json) 的内部编号为 PC-000116，公开编号 PC-116。状态 partially_resolved，等级 research_frontier，verification 为 expert，没有关联的 files 字段。2026-12-12 用 GitHub 插件检索 OpenRSI-Foundation/physics-commons，未限定开关状态。精确词组 [PC-116](https://github.com/OpenRSI-Foundation/physics-commons/issues?q=%22PC-116%22)、PC-000116、trans-Planckian 和 inflationary perturbations 均未返回索引记录。[原查询记录](sources/github.json) 只说明这次检索的可见结果。其他措辞、未索引提交及题库外研究仍可能存在。

## 科学定位

- [Martin & Brandenberger, hep-th/0005209](https://arxiv.org/abs/hep-th/0005209)，官方问题来源。比较高动量色散与初始条件对暴胀谱的影响。本文仅处理正频率且两端精确返回标准色散的情形。
- [Wilson-Ewing, 1612.04551](https://arxiv.org/abs/1612.04551) 与 [Garay、González、Martín-Benito、Neves, PRD 109, 123534 (2024)](https://doi.org/10.1103/PhysRevD.109.123534)，官方综述和进展。后者在混合量子化圈量子宇宙学中检验绝热性。本文不包含反弹背景。
- [Niemeyer & Parentani, astro-ph/0101451](https://arxiv.org/abs/astro-ph/0101451)，第 2 页式 (6) 及右栏末段。论证中出现小且缓变的绝热参数。本构造的导数振荡越来越快，故与缓变情形相容。
- [Macher & Parentani, 0804.1920](https://arxiv.org/abs/0804.1920)，讨论低能展开首项与大尺度分离下功率修正的标度。这里的色散在低能区严格无修正，模型族的精细结构随中心频率改变。
- [Cai et al., 1805.03639](https://arxiv.org/abs/1805.03639)，时变声速引发的共振。共振机制已有先例。这里的调制来自物理动量函数，分辨率尺度由 $d\ln\lambda/d\ln k=\epsilon$ 决定。
- [Habib、Heitmann、Jungman, astro-ph/0409599](https://arxiv.org/abs/astro-ph/0409599)，[Mastache & Hurtado, 2606.06900](https://arxiv.org/abs/2606.06900)，[Schmidt & Floerchinger, 2611.13871](https://arxiv.org/abs/2611.13871)。散射方法在宇宙学中的先例，涵盖原初谱重建和类比宇宙学的逆问题。本文求正向传输矩阵。傅里叶支撑和对数迹恒等式的推导均在 PROOF.md 给出，未主张散射恒等式本身是新发现。
- [Aravind、Lorshbough、Paban, 1303.1440](https://arxiv.org/abs/1303.1440)，式 (2.3)。近似常数激发产生 $|\beta|^2 p_{\rm UV}^4/(8\pi^2)$ 的领先能量。此处保留随动量变化的占据数，只在一个共同切片上计正项。
- [Brandenberger, hep-th/0410223](https://arxiv.org/abs/hep-th/0410223)，[Greene et al., hep-th/0411217](https://arxiv.org/abs/hep-th/0411217)，[Collins & Holman, hep-th/0501158](https://arxiv.org/abs/hep-th/0501158)，[López Nacir & Mazzitelli, 0706.2179](https://arxiv.org/abs/0706.2179)。有效理论的起始时间、初态重整化和完整能动张量会影响反作用判断。预算条件不能当作模型无关的引力禁戒。
- [Nerval et al., 2606.28310](https://arxiv.org/abs/2606.28310) 和 [Ballardini et al., 2611.34672](https://arxiv.org/abs/2611.34672) 讨论不同数据组合下原初振荡的模板检验。文献给出的观测限制依赖模板和参数范围，不能直接套在本例中心峰高上。

可能有价值的部分结果是同一组假设下的显式平均界、单个共振的正面积极限，以及给定带内能量条件下光程支撑与峰高之间的最优渐近界。仍应进一步检索其他散射或最优控制文献中的等价定理。

## 追溯

[获取记录](sources/fulltexts.json) 给出本研究相关文献的下载地址和 PDF 的 SHA-256。检索关键词和元数据来源见 [queries.json](sources/queries.json)。第三方论文全文未再分发。原始题库和完整检索响应留在本地。
