---
title: "课程目录"
linkTitle: "课程目录"
description: "与上游仓库 1:1 对齐的全部章节；每章都标明页数与阅读顺序。"
weight: 190
type: "docs"
pager: false
toc_hide: true
---

## 怎么用这份目录

章节顺序与上游仓库 [AI-fundamentals](https://github.com/ForceInjection/AI-fundamentals) 一一对齐：先点章节标题进章节页，再按页序读。想按「先建立直觉」的顺序走，去[学习路径](/path/)。

## 00 · 机器学习基础（基础补全）

- [第 12 课 · 机器学习全景](/ml_basics/01_ml_map/)　AI/ML/DL/RL 同心圆关系 · 三种学习范式 · 泛化与数据集三分
- [第 13 课 · 神经网络与深度学习](/ml_basics/02_neural_network/)　亲手调出过拟合（真实多项式拟合）· CNN/RNN/Transformer 演化史
- [第 14 课 · 强化学习入门](/ml_basics/03_rl_basics/)　浏览器真跑 Q-learning · 探索 vs 利用 · 从 Q-learning 到 GRPO 谱系

## 01 · 硬件架构与互连

- [第 1 课 · GPU 是什么](/01_hardware_architecture/01_gpu_vs_cpu/)　CPU/GPU 赛跑动画 · SM / Warp / Tensor Core / HBM · 为何 AI 吃 GPU
- [第 5 课 · 延迟金字塔](/01_hardware_architecture/02_latency_pyramid/)　七层访存延迟交互 · "算不动 / 搬不动 / 送不到"定位法
- [加餐 · PCIe 与 CXL](/01_hardware_architecture/03_pcie_cxl/)　GPU 和 CPU 之间那条"普通公路"：带宽对比 + 数据路径
- [加餐 · NVLink / NVSwitch](/01_hardware_architecture/05_nvlink/)　让 8 张卡变成"一张大卡"：拓扑切换图
- [加餐 · GPUDirect](/01_hardware_architecture/04_gpudirect/)　让数据绕开 CPU 直达显存：数据包赛跑
- [加餐 · TPU / GPGPU / NPU 三路线](/01_hardware_architecture/06_chips/)　三条芯片路线一张表
- [加餐 · NVIDIA 软件栈与解决方案地图](/01_hardware_architecture/07_nvidia_stack/)　软件栈分层 · CUDA / DOCA / NIM 各管什么 · AI 生命周期
- [加餐 · 数据中心供电、散热与部署形态](/01_hardware_architecture/08_datacenter_facility/)　供电账本 · 风冷 vs 液冷 · 设施要求 · On-Prem vs 云
- [加餐 · GDRCopy 与 GPUDirect RDMA](/01_hardware_architecture/09_gpudirect_rdma/)　CPU 经 BAR1 / 网卡经 peermem 两条直通显存的路 · 读写不对称 · 部署四道门

## 02 · 底层计算与异构编程（GPU / DPU / NPU）

- [加餐 · CUDA 算子开发入门](/02_gpu_programming/01_cuda_primer/)　第一个 Kernel · 线程编号交互 · PyTorch 扩展三行骨架 · 五周路线
- [加餐 · SASS 级 GPU 编程](/02_gpu_programming/02_sass_primer/)　绕过 ptxas 的工具链 · 四道认证门 · 612 个 cubin 的产物链
- [导读 · NPU 与 CUDA 生态对照](/02_npu_programming/01_overview/)　昇腾世界一页通
- CUDA 流 / SIMT vs Tile-Based / nvbandwidth 调优 —— 进阶编程向，读原文即可（第 1 课已建 SIMT 直觉；上游自带 GPU 显存可视化）
- [加餐 · DPU / BlueField 一页通](/02_dpu_programming/01_overview/)　三种形态 · DOCA 服务 · SuperNIC · 在 AI 集群里管什么
- CUDA 学习课程体系（99_courses） —— 体系化 CUDA 课程 + 课程档案（上游新课，读原文即可）

## 03 · AI 集群运维与通信

- [加餐 · 单机 GPU 运维速查](/03_ai_cluster_ops/01_gpu_ops/)　从 Linux 主机运维平移：nvidia-smi / nvtop / DCGM / 健康检查 / 驱动
- [实操 · GPU 排障模拟器](/03_ai_cluster_ops/02_gpu_troubleshoot_sim/)　伪终端亲手修三起"生产事故"：找隐形进程 / 读 XID / 识破假忙
- [加餐 · InfiniBand 与 RDMA](/03_ai_cluster_ops/03_ib_rdma/)　让"跨机器"像"跨房间"：TCP vs RDMA 路径
- [加餐 · NCCL 调优导读](/03_ai_cluster_ops/04_nccl_intro/)　AllReduce 快不快谁说了算：环形温习 + busbw 对照法
- [加餐 · GPU 节点巡检、自愈与告警治理](/03_ai_cluster_ops/05_gpu_health_selfheal/)　四节点故障演练 · 巡检信号 / 自愈状态机 / XID 处置 / 告警降噪
- [加餐 · eBPF 与 Nsight 性能剖析](/03_ai_cluster_ops/06_ebpf_nsight_profiling/)　症状 → 证据链 · eBPF 挂载点 · nsys/ncu 时间线 · 排查顺序
- [实操 · 集群级事故指挥台](/03_ai_cluster_ops/07_oncall_incident_lab/)　网络拥塞 / 调度热点 / 训练失败三场事故 · 4 步决策 · 时间线与复盘
- [加餐 · AI 服务器上架到验收](/03_ai_cluster_ops/08_server_bringup/)　装机顺序 · BMC · 固件 · 验证 · 线缆 · 烧机 · 存储 · 换件 · BIOS
- [加餐 · NVSwitch 服务面：Fabric Manager 与 Magnum IO](/03_ai_cluster_ops/09_nvswitch_fabric_manager/)　FM 怎么把 NVSwitch 管起来 · nvidia-smi 诊断 · Magnum IO 是个集合
- [加餐 · GPU 主机软件安装](/03_ai_cluster_ops/10_gpu_host_software/)　顺序 · 驱动 · 容器工具包 · Docker · MIG · DOCA · NGC
- [加餐 · AI 工厂网络](/03_ai_cluster_ops/11_ai_factory_network/)　四张网 · GPU 通信三条路 · 轨道拓扑 · 组件清单
- [加餐 · Spectrum-X 与 RoCE 调优](/03_ai_cluster_ops/12_spectrum_roce/)　RoCE 参数 · ECN/PFC · EVPN 多租户 · WJH/NetQ/Air · NVUE/Ansible
- [加餐 · InfiniBand 运维与排障](/03_ai_cluster_ops/13_infiniband_ufm/)　UFM · PKey 分区 · QoS 与自适应路由 · ib 命令集 · Network Operator
- 中国数据中心模型精读（SemiAnalysis） —— 市场研究向，读原文即可

## 04 · 云原生 AI 平台

- [第 4 课 · K8s 上跑 GPU](/04_cloud_native_ai_platform/01_k8s_gpu/)　GPU Pod 六步旅程 · 整卡/时间片/MPS/MIG · SRE 概念映射表 · 故障速查
- [实验室 · Gang 调度演示](/04_cloud_native_ai_platform/02_scheduling_demo/)　普通 vs 成组调度跑一遍 8 卡集群：训练作业为什么"要么全上要么全等"
- [加餐 · HAMi 与 Kueue](/04_cloud_native_ai_platform/03_hami_kueue/)　显存配额与作业队列的实战拼图：配额交互 + 组件对照
- [加餐 · GPU 调度器四选一](/04_cloud_native_ai_platform/03b_scheduler_choice/)　Kueue / Volcano / KAI / Koordinator：三层拼图 + 缺层故障模拟
- [导读 · LWS 与 llm-d](/04_cloud_native_ai_platform/04_lws_llmd/)　K8s 上跑分布式推理的骨架
- [导读 · AI 存储三篇](/04_cloud_native_ai_platform/05_storage/)　JuiceFS / 3FS / ICMS 一页通
- [加餐 · GitOps 与 Argo CD](/04_cloud_native_ai_platform/06_gitops_argocd/)　对账回路交互 · Auto-Sync / Self-Heal · Flux 与 Argo Rollouts 选型
- [加餐 · 多租户安全与 FinOps](/04_cloud_native_ai_platform/07_governance_finops/)　配额队列模拟器 · 七层隔离 · 安全红线 · GPU 成本分摊计算器
- [加餐 · MLOps 工作流](/04_cloud_native_ai_platform/08_mlops_workflow/)　DAG 五节点点击讲解 · JupyterHub/MLflow/Kubeflow/Argo/Ray 组件地图 · 最小闭环
- [加餐 · K8s 四大插件原理](/04_cloud_native_ai_platform/09_k8s_plugin_internals/)　GPU Pod 创建流水线 · Operator / Device Plugin / CNI / CSI 边界与故障现场
- [加餐 · 1000 节点集群](/04_cloud_native_ai_platform/10_large_cluster_scale/)　规模账本计算器 · 控制面瓶颈 · 镜像 P2P/懒加载 · 指标与日志可观测性
- [实操 · 平台工具开发](/04_cloud_native_ai_platform/11_platform_tooling_go/)　Go Operator · Python Exporter · 指标生成器 · 三阶实操项目
- [加餐 · BCM 与 Mission Control](/04_cloud_native_ai_platform/12_bcm_mission_control/)　裸金属控制面：概念模型 · NCP-AIO 域 1 十三条落点 · HA · 排查 · Mission Control
- [加餐 · Slurm 一页通](/04_cloud_native_ai_platform/13_slurm/)　架构四角色 · sbatch 上手 · GPU 作业 · Enroot/Pyxis · 运维 · 对比 K8s
- [加餐 · Run:ai 一页通](/04_cloud_native_ai_platform/14_runai/)　对象模型 · 共享粒度（整卡/分片/MIG）· 训练与推理 · 对比 HAMi · 安装

## 05 · 模型训练与微调

- [第 2 课 · 训练是怎么回事](/05_model_training_and_fine_tuning/01_training_loop/)　训练循环五步动画 · 学习率交互（会发散）· 8 卡 AllReduce · 显存账
- [实验室 · 训练显存对比](/05_model_training_and_fine_tuning/02_memory_calc/)　全参微调 vs LoRA 显存对照，批量调节，速查表
- [加餐 · SFT 微调小白版](/05_model_training_and_fine_tuning/05_sft_primer/)　数据长什么样、坑在哪里
- [导读 · 70B 从零训练复盘](/05_model_training_and_fine_tuning/03_70b_lessons/)　大规模训练的四份作业答案（含 RL 进阶入口）
- [第 11 课 · 对齐算法是怎么回事](/05_model_training_and_fine_tuning/04_alignment/)　亲手标注偏好对 · PPO/DPO/GRPO 显存模型数对比 · β 旋钮
- [加餐 · 训练框架地图](/05_model_training_and_fine_tuning/06_framework_map/)　DDP / FSDP / DeepSpeed / Megatron 选型 · ZeRO 三档显存交互
- [加餐 · 训练作业排障](/05_model_training_and_fine_tuning/07_training_debug/)　收敛 / 拖尾 / 通信 / OOM 四类事故的嫌疑链排查（交互决策树）
- [加餐 · 数据与训练供给链](/05_model_training_and_fine_tuning/08_data_supply_chain/)　Token 预算计算器 · 去重/去污染/版本血缘/DataLoader 五道工位
- [加餐 · 分布式训练与后训练](/05_model_training_and_fine_tuning/09_distributed_post_training/)　DP/TP/PP/EP/CP 五切分 · 显存与 MFU · SFT/DPO/GRPO 双引擎闭环
- 并行策略 DP / TP / PP / EP → 本站第 6 课 —— 训练与推理共用的切分思路，放在推理章讲

## 06 · LLM 理论与基础

- [第 7 课 · LLM 是怎么回事](/06_llm_theory_and_fundamentals/01_llm_basics/)　文字接龙采样动画 · 温度交互 · Embedding / Attention 图示
- [第 10 课 · Transformer 拆解](/06_llm_theory_and_fundamentals/02_transformer/)　token 穿层动画 · Q/K/V 角色 · FFN / 残差 / RoPE
- [加餐 · LLM 工程概念补全](/06_llm_theory_and_fundamentals/03_engineering_concepts/)　Scaling Laws / CoT / 幻觉 / 评估 / 文件格式 五合一
- Tokenizer / Embedding / MoE / 量化 —— 第 7 课已覆盖核心直觉；MoE/量化上游自带可视化指南

## 07 · RAG 与工具

- [第 8 课 · RAG 是怎么回事](/07_rag_and_tools/01_rag_basics/)　给大模型开卷考试：检索增强全流程步进动画 · 微调 vs RAG 选型
- [加餐 · GraphRAG 小白版](/07_rag_and_tools/02_graphrag/)　当检索遇上知识图谱

## 08 · 智能体系统

- [第 9 课 · Agent 是怎么回事](/08_agentic_system/01_agent_basics/)　运维 Agent 实况推演 · ReAct 循环步进 · MCP / 上下文工程
- [加餐 · Agent 深水区一页通](/08_agentic_system/02_deep_dive/)　12-Factor / 记忆 / 多智能体 / 上下文工程
- [加餐 · Agent 与 RAG 基础设施](/08_agentic_system/03_agent_rag_infra/)　Agent 成本计算器 · 五层链路 · RAG 检索与沙箱/Guardrails

## 09 · 大模型推理系统

- [第 3 课 · 推理是怎么回事](/09_inference_system/01_inference_pipeline/)　Prefill / Decode 动画 · KV Cache 开关对比 · 并发×显存红线 · TTFT/TPOT
- [第 6 课 · 并行策略](/09_inference_system/02_parallelism/)　70B 怎么塞进 8 张卡 · DP/TP/PP/EP 切法动画 · 显存计算器
- [加餐 · Continuous Batching 与 PagedAttention](/09_inference_system/04_batching_attention/)　吞吐翻倍的两根杠杆（双交互）
- [加餐 · PD 分离小白版](/09_inference_system/09_pd_disaggregation/)　Prefill 与 Decode 为什么分家：负载波形交互 + KV 搬家权衡
- [加餐 · 投机解码与量化](/09_inference_system/10_spec_quant/)　推理加速两大必考（双交互）
- [实验室 · KV Cache 容量计算器](/09_inference_system/03_kv_capacity_calc/)　模型 × 会话长度 × 显存 → 并发上限，公式实时拆解
- [加餐 · $/token 成本速算](/09_inference_system/05_cost_calc/)　用 CFO 的语言聊 GPU
- [导读 · vLLM 一张图看懂](/09_inference_system/06_vllm_overview/)　源码系列入口
- [导读 · SGLang 一张图看懂](/09_inference_system/07_sglang_overview/)　源码系列入口
- [导读 · KV Cache 分布式系统](/09_inference_system/08_kv_systems/)　LMCache / Mooncake / Tair 一页通（三方案对照）
- [加餐 · 推理引擎三选一](/09_inference_system/11_engine_choice/)　vLLM / SGLang / TensorRT-LLM：点场景看推荐 + 共同地基
- [加餐 · 推理控制面](/09_inference_system/12_serving_control_plane/)　一个请求的 7 跳 · llm-d / Dynamo / AIBrix / Kthena / KServe 分工
- [加餐 · 评测与发布闭环](/09_inference_system/13_eval_release_loop/)　发布门禁模拟器 · 四类指标 · trace 与最小闭环
- [加餐 · OSDI 2026 论文地图](/09_inference_system/14_osdi2026/)　12 篇四条线 · KV 容量问题空间五方向 · 标题机制与真实收益的错位
- [加餐 · 消费级 GPU 跑 753B MoE](/09_inference_system/15_moe_consumer/)　压权重 / 借算力 / 压缓存 / 连卡 四层方法栈 · 位精确验证纪律
- 参考设计 15 篇 / 部署实践 / DeepSeek 专题 —— 工程参考文档集，概念基础各课已覆盖，读原文即可
- 手搓系列（BPE / RoPE / Attention / KV Cache / MLA） —— 百行级 numpy 从零搓机制，数字全部实测可复现——第 3 课与 KV 容量页的硬核底座
- SOSP 2026 论文精读（九篇 + CXL 四篇） —— 学术前沿向，读原文即可

## 10 · 课程与讲座

- [导读 · 上游课程章怎么用](/10_ai_related_course/01_overview/)　90 分钟讲座 · vLLM 十讲 · KV Cache 八讲 · 公开课档案 · Vibe Coding
- [导读 · 外部优质教程地图](/10_ai_related_course/02_external_courses/)　Datawhale / ZOMI / 微软 AI-System：价值判断与接入时机
- [新课 · AI 编译器是怎么回事](/10_ai_related_course/03_ai_compiler/)　从一行 PyTorch 到 GPU Kernel

## AI Native · LLM 编程 · 杂项（11 / 98 / 99）

- [导读 · AI Native 章（11）](/11_ai_native_everything/01_overview/)　方法论与 FDE 实践
- [导读 · LLM 编程章（98）](/98_llm_programming/01_overview/)　应用层开发怎么切入：LangGraph / Spring AI / Harness
- [导读 · 杂项章（99）](/99_misc/01_overview/)　三张上手任务卡 + 书单
- 20 Agent Skills / 21 OpenSpec —— 外部生态内容，读原文即可

## 12 · 视频生成模型

- [加餐 · 视频是怎么生成的](/12_video_generation/01_video_map/)　3D token 暴涨计算器 · 去噪/整流采样动画 · 缓存·量化·并行三块成本
- [加餐 · 多模态基础设施](/12_video_generation/02_multimodal_infra/)　分辨率/帧数 token 暴涨计算器 · DiT 三块优化 · VLM/语音瓶颈
- NaviCache 精读（缓存跳步） —— 推理优化主攻方向：自校准卡尔曼滤波，Wan 2.1 上 2.23×
- S²Q-VDiT 精读（视频 DiT 量化） —— W4A6 无损、3.9× 压缩；token 暴涨对 PTQ 的冲击
- Flow Matching / 3D token 化 / 综述地图 —— 本章 5 篇原文的入口，建议按 README 顺序读

## 认证备考（NVIDIA 考纲对照）

- [认证备考总览](/cert/)　四门 NVIDIA 认证（运维 / 基础设施 / 网络）· 115 条考纲 · 本轮新补 12 页
- [官方考试参数与资料索引](/cert/exam-info/)　四门真实时长/题型/价格 · 报名与免费模拟题 · DLI 课程 · 参考笔记勘误表
- [NCA-AIIO 考纲逐条对照](/cert/nca-aiio/)　AI Infrastructure and Operations Associate · 3 域 22 条 · 权重 38/40/22
- [NCP-AII 考纲逐条对照](/cert/ncp-aii/)　AI Infrastructure Professional · 5 域 39 条 · 上架调试 / 物理层 / 控制面 / 验收 / 排障
- [NCP-AIO 考纲逐条对照](/cert/ncp-aio/)　AI Operations Professional · 4 域 31 条 · BCM / Slurm / Run:ai / K8s
- [NCP-AIN 考纲逐条对照](/cert/ncp-ain/)　AI Networking Professional · 6 域 23 条 · Spectrum-X / InfiniBand / 自动化
- [四门考前速查与易混对照](/cert/cheatsheets/)　MIG/vGPU · DGX H100 硬件与电源 · BCM/Slurm 命令 · RoCE/IB/NVUE 速记
- [上机实操与 Lab 手册](/cert/labs/)　NCP-AIO 官方 3 类 Lab 分步命令与自检清单 · NCP-AIN 五组上机自练
- [48 张检索闪卡（翻卡自测）](/cert/flashcards/)　四门各 12 张高频问答卡 · 支持筛选/搜索/打乱/未掌握进度记录
- [AI Infra 中英术语对照表](/cert/terms/)　140 个常用术语 8 大类可筛选 · 6 组一词多义避坑提醒

## 面试冲刺五件套

- [面试自测题库](/interview/01_question_bank/)　28 问 + 3 道系统设计 · 答题要点 + 进度追踪 · 链回对应课程
- [2026 趋势速览](/interview/02_trends_2026/)　Agent 负载 · 线性注意力 · CSA/HCA · HBF · 昇腾 · 每条配"面试怎么聊"
- [生产指标体系](/interview/03_metrics/)　四层健康账本：$/token → TTFT/TPOT SLO → MFU/批次 → SM Active/ECC
- [招聘 JD 对照表](/interview/04_jd_mapping/)　2026 真实岗位要求逐条映射课程 · Slurm 速补 · 投递策略
- [岗位全覆盖学习路线](/interview/05_career_paths/)　14 岗 × 5 条线 · 就绪度矩阵 · 量化机构雇主池 · 投递建议
