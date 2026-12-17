---
title: "分布式训练与后训练：一张卡放不下之后"
linkTitle: "加餐 · 分布式训练与后训练"
description: "DP / TP / PP / EP / CP 不是五个名词，而是五个切分维度：切数据、切矩阵、切层、切专家、切序列。切完还要算显存、通信和故障域；后训练再把「训练器 + Rollout 引擎」拼成流水线。"
weight: 90
type: "docs"
page_width: "wide"
aliases:
  - "/05_model_training_and_fine_tuning/09_distributed_post_training.html"
params:
  kind: "加餐"
  chapter: "训练与微调"
---

{{< raw-lesson >}}
