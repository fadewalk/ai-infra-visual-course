# 测验设计规范

这份规范来自 `teach` 技能的两条硬规则：**检索练习**（从记忆里把答案拉出来，而不是认出来）和**不给格式线索**。一门课如果正确选项永远最长、永远在中间，学员会很快学会"看长度选"，测验就退化成阅读理解。

## 五条规则

1. **选项等长。** 同一题内，选项字符数相差不超过 2 个。正确项不要写成"因为 + 完整解释"的长句；解释放到答完后的 `data-why` 里。
2. **位置轮换。** 0 / 1 / 2 三个位置各占约 1/3。写题时先决定正确项放哪，再填干扰项，不要默认放中间。
3. **每题一句为什么。** 每个选项都带 `data-why`，答对显示所选项的解释，答错显示正确项的解释。解释只讲一个因果，不超过 60 字；`data-why` 内不要出现 `<` / `>`，比较大小写“超过 / 低于”，否则会截断 HTML 属性。
4. **干扰项要像真的。** 用同一知识域里的常见误解（"decode 吃算力"、"KV Cache 掉精度"），不要用一眼假的选项。干扰项和正确项的信息密度要相当。
5. **一页 3 题，考判断不考记忆。** 每页覆盖三个核心判断：该选哪层、瓶颈在哪、什么场景用什么。不出纯数字/名词记忆题。

## 写题模板

```html
<div class="quiz"><p>Q1 · 把 KV Cache 从 HBM 卸载到 CPU DRAM，单次读取大约慢多少？</p>
  <button class="opt" data-ok="1" data-why="HBM 约 0.5 微秒，主机 DRAM 约几微秒，正好一个数量级。" type="button">大约慢一个数量级</button>
  <button class="opt" data-why="两个数量级是 SSD 或跨机网络的量级，DRAM 没这么慢。" type="button">大约慢两个数量级</button>
  <button class="opt" data-why="要过 PCIe，延迟差一个数量级，不可能没有感觉。" type="button">几乎没有明显变化</button>
  <span class="verdict"></span>
</div>
```

答完后的反馈由 `assets/quiz.js` 统一读取 `data-why` 渲染；`.verdict` 用 `display:block`，允许两行解释换行。页面不再内联答题脚本，改文案只改这一处。

## 检查

```bash
python3 tools/check_quizzes.py                                  # 全站体检
python3 tools/check_quizzes.py --strict                         # 接 CI：全站必须全绿
python3 tools/check_quizzes.py --core --strict                  # 快速门禁：14 节核心课
python3 tools/check_quizzes.py --page 09_inference_system/01_inference_pipeline.html
```

通过线：单题选项最大差 ≤ 2 字，平均长度比 ≤ 1.5，单一位置占比 ≤ 60%，每题都有 `data-why`。

## 当前状态（2026-12-16）

- 全站 **156 题（73 个源文件）**：平均长度比 **1.04**，0 题正确项明显更长，正确项位置 **58/50/42/6**，156 题全部带 `data-why`，单题选项最大差 **2 字**。
- `--strict` 已全站通过，可直接接 CI。
- 39 个测验页面全部统一为 `data-ok` / `data-why` 格式，无例外；答题反馈统一由 `assets/quiz.js` 处理。
- 共用脚本：`assets/quiz.js` 是唯一实现；`migrate_to_hugo.py` 复制到 `hugo/static/js/quiz.js`，`raw-lesson.html` 统一注入。
- 间隔复习已落地：`review.html` + `tools/build_review_bank.py`。题库内嵌（156 题），localStorage 记进度，按 10 分钟 / 1/3/7/14/30 天抽题，跨章节混排、答错回队。改题后先跑 `build_review_bank.py`，再跑 `check_quizzes.py --strict`。

## 为什么不用"每次刷新随机打乱"

随机打乱只能治位置，治不了长度；而且会打乱"按步骤排列"的选项（如 ZeRO-1/2/3）。正确做法是写题时就控制长度和位置，再用 linter 守住。
