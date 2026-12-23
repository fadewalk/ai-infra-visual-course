---
title: "学习路径"
linkTitle: "学习路径"
description: "九段路：从十四课建立直觉，到面试冲刺与岗位投递。"
weight: 195
type: "docs"
pager: false
toc_hide: true
---

## 九段路，按你的处境挑一段

同一套页面，两种走法：想系统补齐按「完整课程目录」一章一章来；想尽快能聊就照下面走——先建立直觉，再按岗位方向加深。

## 第 0 段 · 建立直觉 · 十四课

> 3 小时看懂全景，每课 15 分钟

1. [第 1 课 · GPU 是什么](/01_hardware_architecture/01_gpu_vs_cpu/)
2. [第 2 课 · 训练是怎么回事](/05_model_training_and_fine_tuning/01_training_loop/)
3. [第 3 课 · 推理是怎么回事](/09_inference_system/01_inference_pipeline/)
4. [第 4 课 · K8s 上跑 GPU](/04_cloud_native_ai_platform/01_k8s_gpu/)
5. [第 5 课 · 延迟金字塔](/01_hardware_architecture/02_latency_pyramid/)
6. [第 6 课 · 并行策略](/09_inference_system/02_parallelism/)
7. [第 7 课 · LLM 是怎么回事](/06_llm_theory_and_fundamentals/01_llm_basics/)
8. [第 8 课 · RAG 是怎么回事](/07_rag_and_tools/01_rag_basics/)
9. [第 9 课 · Agent 是怎么回事](/08_agentic_system/01_agent_basics/)
10. [第 10 课 · Transformer 拆解](/06_llm_theory_and_fundamentals/02_transformer/)
11. [第 11 课 · 对齐算法是怎么回事](/05_model_training_and_fine_tuning/04_alignment/)
12. [第 12 课 · 机器学习全景](/ml_basics/01_ml_map/)
13. [第 13 课 · 神经网络与深度学习](/ml_basics/02_neural_network/)
14. [第 14 课 · 强化学习入门](/ml_basics/03_rl_basics/)

## 第 1 段 · 硬件与芯片

> 看懂一块卡、它的总线和三条芯片路线

1. [加餐 · PCIe 与 CXL](/01_hardware_architecture/03_pcie_cxl/)
2. [加餐 · NVLink / NVSwitch](/01_hardware_architecture/05_nvlink/)
3. [加餐 · GPUDirect](/01_hardware_architecture/04_gpudirect/)
4. [加餐 · GDRCopy 与 GPUDirect RDMA](/01_hardware_architecture/09_gpudirect_rdma/)
5. [加餐 · TPU / GPGPU / NPU 三路线](/01_hardware_architecture/06_chips/)
6. [加餐 · CUDA 算子开发入门](/02_gpu_programming/01_cuda_primer/)
7. [加餐 · SASS 级 GPU 编程](/02_gpu_programming/02_sass_primer/)
8. [导读 · NPU 与 CUDA 生态对照](/02_npu_programming/01_overview/)

## 第 2 段 · 单机运维

> nvidia-smi 时代基本功，亲手排障与自动巡检

1. [加餐 · 单机 GPU 运维速查](/03_ai_cluster_ops/01_gpu_ops/)
2. [实操 · GPU 排障模拟器](/03_ai_cluster_ops/02_gpu_troubleshoot_sim/)
3. [加餐 · GPU 节点巡检、自愈与告警治理](/03_ai_cluster_ops/05_gpu_health_selfheal/)

## 第 3 段 · 集群与云原生

> 你的 K8s 主场移植到 GPU：网络、调度、存储

1. [加餐 · InfiniBand 与 RDMA](/03_ai_cluster_ops/03_ib_rdma/)
2. [加餐 · NCCL 调优导读](/03_ai_cluster_ops/04_nccl_intro/)
3. [实验室 · Gang 调度演示](/04_cloud_native_ai_platform/02_scheduling_demo/)
4. [加餐 · HAMi 与 Kueue](/04_cloud_native_ai_platform/03_hami_kueue/)
5. [加餐 · GPU 调度器四选一](/04_cloud_native_ai_platform/03b_scheduler_choice/)
6. [导读 · LWS 与 llm-d](/04_cloud_native_ai_platform/04_lws_llmd/)
7. [导读 · AI 存储三篇](/04_cloud_native_ai_platform/05_storage/)
8. [加餐 · GitOps 与 Argo CD](/04_cloud_native_ai_platform/06_gitops_argocd/)
9. [加餐 · 多租户安全与 FinOps](/04_cloud_native_ai_platform/07_governance_finops/)
10. [加餐 · MLOps 工作流](/04_cloud_native_ai_platform/08_mlops_workflow/)
11. [加餐 · K8s 四大插件原理](/04_cloud_native_ai_platform/09_k8s_plugin_internals/)
12. [加餐 · 1000 节点集群](/04_cloud_native_ai_platform/10_large_cluster_scale/)
13. [实操 · 平台工具开发](/04_cloud_native_ai_platform/11_platform_tooling_go/)
14. [加餐 · eBPF 与 Nsight 性能剖析](/03_ai_cluster_ops/06_ebpf_nsight_profiling/)
15. [实操 · 集群级事故指挥台](/03_ai_cluster_ops/07_oncall_incident_lab/)

## 第 4 段 · 训练

> 看懂训练作业在干什么、显存花在哪

1. [实验室 · 训练显存对比](/05_model_training_and_fine_tuning/02_memory_calc/)
2. [加餐 · SFT 微调小白版](/05_model_training_and_fine_tuning/05_sft_primer/)
3. [导读 · 70B 从零训练复盘](/05_model_training_and_fine_tuning/03_70b_lessons/)
4. [加餐 · 训练框架地图](/05_model_training_and_fine_tuning/06_framework_map/)
5. [加餐 · 训练作业排障](/05_model_training_and_fine_tuning/07_training_debug/)
6. [加餐 · 数据与训练供给链](/05_model_training_and_fine_tuning/08_data_supply_chain/)
7. [加餐 · 分布式训练与后训练](/05_model_training_and_fine_tuning/09_distributed_post_training/)

## 第 5 段 · 推理

> 看懂推理三大矛盾与两大引擎

1. [加餐 · Continuous Batching 与 PagedAttention](/09_inference_system/04_batching_attention/)
2. [加餐 · PD 分离小白版](/09_inference_system/09_pd_disaggregation/)
3. [加餐 · 投机解码与量化](/09_inference_system/10_spec_quant/)
4. [导读 · vLLM 一张图看懂](/09_inference_system/06_vllm_overview/)
5. [导读 · SGLang 一张图看懂](/09_inference_system/07_sglang_overview/)
6. [导读 · KV Cache 分布式系统](/09_inference_system/08_kv_systems/)
7. [加餐 · 推理引擎三选一](/09_inference_system/11_engine_choice/)
8. [加餐 · 推理控制面](/09_inference_system/12_serving_control_plane/)
9. [加餐 · 评测与发布闭环](/09_inference_system/13_eval_release_loop/)
10. [加餐 · OSDI 2026 论文地图](/09_inference_system/14_osdi2026/)
11. [加餐 · 消费级 GPU 跑 753B MoE](/09_inference_system/15_moe_consumer/)

## 第 6 段 · 成本与容量

> 用 CFO 的语言说话：$/token、并发上限、四层指标

1. [实验室 · KV Cache 容量计算器](/09_inference_system/03_kv_capacity_calc/)
2. [加餐 · $/token 成本速算](/09_inference_system/05_cost_calc/)
3. [生产指标体系](/interview/03_metrics/)

## 第 7 段 · 应用层与扩展阅读

> RAG / Agent 深水区、编译器、外部教程与其他章导读

1. [加餐 · GraphRAG 小白版](/07_rag_and_tools/02_graphrag/)
2. [加餐 · Agent 深水区一页通](/08_agentic_system/02_deep_dive/)
3. [加餐 · Agent 与 RAG 基础设施](/08_agentic_system/03_agent_rag_infra/)
4. [加餐 · 多模态基础设施](/12_video_generation/02_multimodal_infra/)
5. [加餐 · LLM 工程概念补全](/06_llm_theory_and_fundamentals/03_engineering_concepts/)
6. [新课 · AI 编译器是怎么回事](/10_ai_related_course/03_ai_compiler/)
7. [导读 · 上游课程章怎么用](/10_ai_related_course/01_overview/)
8. [导读 · 外部优质教程地图](/10_ai_related_course/02_external_courses/)
9. [导读 · AI Native 章（11）](/11_ai_native_everything/01_overview/)
10. [导读 · LLM 编程章（98）](/98_llm_programming/01_overview/)
11. [导读 · 杂项章（99）](/99_misc/01_overview/)

## 第 8 段 · 面试冲刺

> 输出检验：题库、趋势、JD 对照、投递路线

1. [面试自测题库](/interview/01_question_bank/)
2. [2026 趋势速览](/interview/02_trends_2026/)
3. [招聘 JD 对照表](/interview/04_jd_mapping/)
4. [岗位全覆盖学习路线](/interview/05_career_paths/)
