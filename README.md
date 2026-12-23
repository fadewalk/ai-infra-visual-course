# AI Infra 可视化课程

> **在线站点**：<https://fadewalk.github.io/ai-infra-visual-course/>
>
> 写给有 **Linux / Kubernetes / 云原生** 基础、但对 GPU 训练、推理、调度陌生的工程师（SRE、运维、平台工程）。对 [ForceInjection/AI-fundamentals](https://github.com/ForceInjection/AI-fundamentals) 知识库的**小白化、可视化重述**：目录与原仓库 1:1 对齐，每课含动画、类比、测验，课末链回硬核原文。

## 课程列表

| 课 | 内容 | 打开 |
| --- | --- | --- |
| 1 | **GPU 是什么** —— CPU/GPU 赛跑、SM/Warp/Tensor Core/HBM | [01_hardware_architecture/01_gpu_vs_cpu](https://fadewalk.github.io/ai-infra-visual-course/01_hardware_architecture/01_gpu_vs_cpu/) |
| 2 | **训练是怎么回事** —— 训练循环、学习率交互、AllReduce、显存账 | [05_model_training_and_fine_tuning/01_training_loop](https://fadewalk.github.io/ai-infra-visual-course/05_model_training_and_fine_tuning/01_training_loop/) |
| 3 | **推理是怎么回事** —— Prefill/Decode、KV Cache、并发×显存红线 | [09_inference_system/01_inference_pipeline](https://fadewalk.github.io/ai-infra-visual-course/09_inference_system/01_inference_pipeline/) |
| 4 | **K8s 上跑 GPU** —— Pod 六步旅程、MIG/MPS/时间片、SRE 概念映射 | [04_cloud_native_ai_platform/01_k8s_gpu](https://fadewalk.github.io/ai-infra-visual-course/04_cloud_native_ai_platform/01_k8s_gpu/) |
| 5 | **延迟金字塔** —— 七层访存延迟、"算不动/搬不动/送不到"定位法 | [01_hardware_architecture/02_latency_pyramid](https://fadewalk.github.io/ai-infra-visual-course/01_hardware_architecture/02_latency_pyramid/) |
| 6 | **并行策略** —— DP/TP/PP/EP 切法、显存计算器 | [09_inference_system/02_parallelism](https://fadewalk.github.io/ai-infra-visual-course/09_inference_system/02_parallelism/) |
| 加餐 | **单机 GPU 运维速查** —— nvidia-smi/XID/健康检查对照 Linux 主机运维 | [03_ai_cluster_ops/01_gpu_ops](https://fadewalk.github.io/ai-infra-visual-course/03_ai_cluster_ops/01_gpu_ops/) |
| 7 | **LLM 是怎么回事** —— 文字接龙采样动画、温度交互、Embedding/Attention 图示 | [06_llm_theory_and_fundamentals/01_llm_basics](https://fadewalk.github.io/ai-infra-visual-course/06_llm_theory_and_fundamentals/01_llm_basics/) |
| 加餐 2 | **GPU 排障模拟器** —— 伪终端亲手修三起"生产事故"（实操） | [03_ai_cluster_ops/02_gpu_troubleshoot_sim](https://fadewalk.github.io/ai-infra-visual-course/03_ai_cluster_ops/02_gpu_troubleshoot_sim/) |
| 8 | **RAG 是怎么回事** —— 检索增强全流程动画、微调 vs RAG 选型 | [07_rag_and_tools/01_rag_basics](https://fadewalk.github.io/ai-infra-visual-course/07_rag_and_tools/01_rag_basics/) |
| 9 | **Agent 是怎么回事** —— 运维 Agent 实况推演、ReAct 循环、MCP | [08_agentic_system/01_agent_basics](https://fadewalk.github.io/ai-infra-visual-course/08_agentic_system/01_agent_basics/) |
| 10 | **Transformer 拆解** —— token 穿层动画、Q/K/V、FFN/残差/RoPE | [06_llm_theory_and_fundamentals/02_transformer](https://fadewalk.github.io/ai-infra-visual-course/06_llm_theory_and_fundamentals/02_transformer/) |
| 11 | **对齐算法是怎么回事** —— 亲手标注偏好对、PPO/DPO/GRPO 显存对比、β 旋钮 | [05_model_training_and_fine_tuning/04_alignment](https://fadewalk.github.io/ai-infra-visual-course/05_model_training_and_fine_tuning/04_alignment/) |
| 12-14 | **机器学习基础模块**：AI/ML/DL/RL 关系图 · 神经网络与过拟合实验 · 浏览器真跑 Q-learning | [ml_basics/01_ml_map](https://fadewalk.github.io/ai-infra-visual-course/ml_basics/01_ml_map/) · [02_neural_network](https://fadewalk.github.io/ai-infra-visual-course/ml_basics/02_neural_network/) · [03_rl_basics](https://fadewalk.github.io/ai-infra-visual-course/ml_basics/03_rl_basics/) |
| 实验室 | **KV 容量计算器** · **训练显存对比（全参 vs LoRA）** · **Gang 调度演示** | [09_inference_system/03_kv_capacity_calc](https://fadewalk.github.io/ai-infra-visual-course/09_inference_system/03_kv_capacity_calc/) · [05_model_training_and_fine_tuning/02_memory_calc](https://fadewalk.github.io/ai-infra-visual-course/05_model_training_and_fine_tuning/02_memory_calc/) · [04_cloud_native_ai_platform/02_scheduling_demo](https://fadewalk.github.io/ai-infra-visual-course/04_cloud_native_ai_platform/02_scheduling_demo/) |
| 加餐 | **GPU 调度器四选一** —— Kueue/Volcano/KAI/Koordinator 三层拼图 + 缺层故障模拟 | [04_cloud_native_ai_platform/03b_scheduler_choice](https://fadewalk.github.io/ai-infra-visual-course/04_cloud_native_ai_platform/03b_scheduler_choice/) |
| 加餐 | **硬件与网络四页**：PCIe/CXL · GPUDirect · NVLink · IB/RDMA · **NCCL 导读** | [01_hardware_architecture/03_pcie_cxl](https://fadewalk.github.io/ai-infra-visual-course/01_hardware_architecture/03_pcie_cxl/) 等同目录 |
| 加餐 | **推理深入**：Batching/PagedAttention · $/token 成本速算 · 引擎与 KV 系统导读 | [09_inference_system/04_batching_attention](https://fadewalk.github.io/ai-infra-visual-course/09_inference_system/04_batching_attention/) 等 |
| 加餐 | **其余**：芯片三路线对比 · LWS/llm-d · 存储三篇 · **GitOps 与 Argo CD** · 70B 复盘 · NPU 对照 · 各章导读 | [index](https://fadewalk.github.io/ai-infra-visual-course/) 完整目录 |
| 加餐 | **视频是怎么生成的** —— 3D token 暴涨计算器 · 去噪/整流采样动画 · 缓存/量化/并行三块成本 | [12_video_generation/01_video_map](https://fadewalk.github.io/ai-infra-visual-course/12_video_generation/01_video_map/) |
| 新课 | **AI 编译器是怎么回事** —— 算子融合动画（吸收 ZOMI/微软课程） | [10_ai_related_course/03_ai_compiler](https://fadewalk.github.io/ai-infra-visual-course/10_ai_related_course/03_ai_compiler/) |
| 导读 | **外部优质教程地图** —— Datawhale/ZOMI/微软课程的价值判断与接入时机 | [10_ai_related_course/02_external_courses](https://fadewalk.github.io/ai-infra-visual-course/10_ai_related_course/02_external_courses/) |
| 面试 | **面试自测题库** —— 28 问 + 3 道系统设计，答题要点与课程互链 | [interview/01_question_bank](https://fadewalk.github.io/ai-infra-visual-course/interview/01_question_bank/) |
| 面试 | **2026 趋势速览** —— Agent 负载/线性注意力/CSA/HCA/HBF/昇腾，每条配"面试怎么聊" | [interview/02_trends_2026](https://fadewalk.github.io/ai-infra-visual-course/interview/02_trends_2026/) |
| 路线 | **岗位全覆盖学习路线** —— 14 岗 × 5 条线就绪度矩阵与投递建议 | [interview/05_career_paths](https://fadewalk.github.io/ai-infra-visual-course/interview/05_career_paths/) |
| 加餐 | **CUDA 算子开发入门** —— 第一个 Kernel + 线程编号交互 + 五周路线（算子线） | [02_gpu_programming/01_cuda_primer](https://fadewalk.github.io/ai-infra-visual-course/02_gpu_programming/01_cuda_primer/) |
| 加餐 | **训练框架地图** —— DDP/FSDP/DeepSpeed/Megatron + ZeRO 三档交互 + 编排层三选一（框架线） | [05_model_training_and_fine_tuning/06_framework_map](https://fadewalk.github.io/ai-infra-visual-course/05_model_training_and_fine_tuning/06_framework_map/) |
| 面试 | **招聘 JD 对照表** —— 2026 真实岗位要求 vs 课程逐条映射 + Slurm 速补 + 投递策略 | [interview/04_jd_mapping](https://fadewalk.github.io/ai-infra-visual-course/interview/04_jd_mapping/) |
| 加餐 | **推理引擎三选一** —— vLLM/SGLang/TensorRT-LLM 场景化推荐（JD 高频） | [09_inference_system/11_engine_choice](https://fadewalk.github.io/ai-infra-visual-course/09_inference_system/11_engine_choice/) |
| 加餐 | **推理控制面** —— 一个请求的 7 跳 · llm-d/Dynamo/AIBrix/Kthena/KServe 分工 | [09_inference_system/12_serving_control_plane](https://fadewalk.github.io/ai-infra-visual-course/09_inference_system/12_serving_control_plane/) |
| 面试 | **生产指标体系** —— 四层健康账本（$/token→SLO→MFU→SM Active），含 P99 陷阱与质量漂移 | [interview/03_metrics](https://fadewalk.github.io/ai-infra-visual-course/interview/03_metrics/) |
| 加餐 | **PD 分离小白版** · **投机解码与量化小白版**（面试高频） | [09_inference_system/09_pd_disaggregation](https://fadewalk.github.io/ai-infra-visual-course/09_inference_system/09_pd_disaggregation/) · [09_inference_system/10_spec_quant](https://fadewalk.github.io/ai-infra-visual-course/09_inference_system/10_spec_quant/) |
| 参考 | **术语图鉴** —— 60+ 个黑话的一句话解释 + SRE 类比，可搜索、带思维导图 | [glossary](https://fadewalk.github.io/ai-infra-visual-course/glossary/) |
| 加餐 | **数据与训练供给链** —— Token 预算计算器 · 去重/去污染/版本血缘/DataLoader 五道工位 | [05_model_training_and_fine_tuning/08_data_supply_chain](https://fadewalk.github.io/ai-infra-visual-course/05_model_training_and_fine_tuning/08_data_supply_chain/) |
| 加餐 | **分布式训练与后训练** —— DP/TP/PP/EP/CP 五切分 · 显存与 MFU 计算器 · SFT/DPO/GRPO 双引擎闭环 | [05_model_training_and_fine_tuning/09_distributed_post_training](https://fadewalk.github.io/ai-infra-visual-course/05_model_training_and_fine_tuning/09_distributed_post_training/) |
| 加餐 | **评测与发布闭环** —— 发布门禁模拟器 · 质量/延迟/安全/成本四类指标 · trace 与坏例回流 | [09_inference_system/13_eval_release_loop](https://fadewalk.github.io/ai-infra-visual-course/09_inference_system/13_eval_release_loop/) |
| 加餐 | **Agent 与 RAG 基础设施** —— Agent 成本计算器 · 五层链路 · 检索/沙箱/Guardrails | [08_agentic_system/03_agent_rag_infra](https://fadewalk.github.io/ai-infra-visual-course/08_agentic_system/03_agent_rag_infra/) |
| 加餐 | **多租户安全与 FinOps** —— 配额队列模拟器 · 七层隔离 · 安全红线 · GPU 成本分摊计算器 | [04_cloud_native_ai_platform/07_governance_finops](https://fadewalk.github.io/ai-infra-visual-course/04_cloud_native_ai_platform/07_governance_finops/) |
| 加餐 | **MLOps 工作流** —— 五节点 DAG 点击讲解 · 组件地图 · 最小闭环 | [04_cloud_native_ai_platform/08_mlops_workflow](https://fadewalk.github.io/ai-infra-visual-course/04_cloud_native_ai_platform/08_mlops_workflow/) |
| 加餐 | **多模态基础设施** —— 分辨率/帧数 token 暴涨计算器 · DiT 三块优化 · VLM/语音/存储瓶颈 | [12_video_generation/02_multimodal_infra](https://fadewalk.github.io/ai-infra-visual-course/12_video_generation/02_multimodal_infra/) |
| 实操 | **端到端 Capstone** —— 三条可验收项目线（7B 上线 / 多租户 GPU 平台 / 生产级 RAG·Agent）· 勾选进度本机保存 | [capstone](https://fadewalk.github.io/ai-infra-visual-course/capstone/) |
| 认证 | **认证备考总览** —— 四门 NVIDIA 认证（NCA-AIIO / NCP-AII / NCP-AIO / NCP-AIN）· 115 条考纲逐条对照本站页面 | [cert](https://fadewalk.github.io/ai-infra-visual-course/cert/) |
| 认证 | **NCA-AIIO 考纲对照** —— AI Infrastructure and Operations Associate · 3 域 22 条 | [cert/nca-aiio](https://fadewalk.github.io/ai-infra-visual-course/cert/nca-aiio/) |
| 认证 | **NCP-AII 考纲对照** —— AI Infrastructure Professional · 5 域 39 条 | [cert/ncp-aii](https://fadewalk.github.io/ai-infra-visual-course/cert/ncp-aii/) |
| 认证 | **NCP-AIO 考纲对照** —— AI Operations Professional · 4 域 31 条 | [cert/ncp-aio](https://fadewalk.github.io/ai-infra-visual-course/cert/ncp-aio/) |
| 认证 | **NCP-AIN 考纲对照** —— AI Networking Professional · 6 域 23 条 | [cert/ncp-ain](https://fadewalk.github.io/ai-infra-visual-course/cert/ncp-ain/) |
| 认证 | **官方考试参数与资料索引** —— 题型/时长/价格核对、官方模拟题、DLI 课程与第三方笔记勘误表 | [cert/exam-info](https://fadewalk.github.io/ai-infra-visual-course/cert/exam-info/) |
| 认证 | **四门考前速查与易混对照** —— 硬件/软件/命令一页速查 | [cert/cheatsheets](https://fadewalk.github.io/ai-infra-visual-course/cert/cheatsheets/) |
| 认证 | **上机实操与 Lab 手册** —— AIO 官方 3 类 Lab 与 AIN 自练清单 | [cert/labs](https://fadewalk.github.io/ai-infra-visual-course/cert/labs/) |
| 认证 | **48 张检索闪卡** —— 翻卡自测、未掌握过滤与进度保存 | [cert/flashcards](https://fadewalk.github.io/ai-infra-visual-course/cert/flashcards/) |
| 认证 | **中英术语对照表** —— 140 词可筛选 + 6 组一词多义 | [cert/terms](https://fadewalk.github.io/ai-infra-visual-course/cert/terms/) |
| 加餐 | **NVIDIA 软件栈与解决方案地图** · **数据中心供电、散热与部署形态** | [01/07](https://fadewalk.github.io/ai-infra-visual-course/01_hardware_architecture/07_nvidia_stack/) · [01/08](https://fadewalk.github.io/ai-infra-visual-course/01_hardware_architecture/08_datacenter_facility/) |
| 加餐 | **DPU / BlueField 一页通** —— 三种形态 · DOCA · SuperNIC | [02_dpu_programming/01_overview](https://fadewalk.github.io/ai-infra-visual-course/02_dpu_programming/01_overview/) |
| 加餐 | **AI 服务器上架到验收** · **NVSwitch 与 Fabric Manager** · **GPU 主机软件安装** | [03/08](https://fadewalk.github.io/ai-infra-visual-course/03_ai_cluster_ops/08_server_bringup/) · [03/09](https://fadewalk.github.io/ai-infra-visual-course/03_ai_cluster_ops/09_nvswitch_fabric_manager/) · [03/10](https://fadewalk.github.io/ai-infra-visual-course/03_ai_cluster_ops/10_gpu_host_software/) |
| 加餐 | **AI 工厂网络** · **Spectrum-X 与 RoCE 调优** · **InfiniBand 与 UFM** | [03/11](https://fadewalk.github.io/ai-infra-visual-course/03_ai_cluster_ops/11_ai_factory_network/) · [03/12](https://fadewalk.github.io/ai-infra-visual-course/03_ai_cluster_ops/12_spectrum_roce/) · [03/13](https://fadewalk.github.io/ai-infra-visual-course/03_ai_cluster_ops/13_infiniband_ufm/) |
| 加餐 | **BCM 与 Mission Control** · **Slurm 一页通** · **Run:ai 一页通** | [04/12](https://fadewalk.github.io/ai-infra-visual-course/04_cloud_native_ai_platform/12_bcm_mission_control/) · [04/13](https://fadewalk.github.io/ai-infra-visual-course/04_cloud_native_ai_platform/13_slurm/) · [04/14](https://fadewalk.github.io/ai-infra-visual-course/04_cloud_native_ai_platform/14_runai/) |

完整 1:1 课程目录（含全部章节的制作状态）见 [index](https://fadewalk.github.io/ai-infra-visual-course/)。

## 学习路径

第 0 阶段刷完十四课（约 3.5 小时，含机器学习基础模块）→ 玩排障模拟器、逛术语图鉴 → 按站点「学习路径」页的**九段路径**（按岗位方向排）进入上游硬核文档 → 自测四问（站点首页）：为什么 7B 训练单卡放不下 / decode 慢在带宽不在算力 / `nvidia.com/gpu` 从 Pod 到卡经过谁 / GPU-Util 90% 为什么不代表忙。

## 更新日志

更新历史见 [changelog](https://fadewalk.github.io/ai-infra-visual-course/changelog/)（由 `tools/gen_changelog.py` 从 git 提交历史生成，并可追加上游知识库动态；更新课程后运行该脚本重新生成）。

## 站点结构

站点用 **Hugo + [Oink](https://github.com/pgsty/oink) 主题** 构建，源在 `hugo/`，发布产物在 `hugo/public/`。

```
*.html                 课程页源文件：自包含单文件（内联样式 + 内联 JS），改内容改这里
assets/nav.js          站点地图唯一数据源：CH 章节目录 + STAGES 学习路径
assets/quiz.js         全站测验共用处理器（migrate 复制到 hugo/static/js/，页面不再内联）
tools/lesson_page.py   课程页 → Hugo 片段的转换库（样式作用域化、链接改写）
tools/migrate_to_hugo.py   生成 hugo/content/<章节>/<页>/{index.md,body.txt}
tools/gen_changelog.py     生成 hugo/content/changelog/{index.md,body.txt}
tools/check_quizzes.py     测验体检：选项长度、正确项位置、data-why 覆盖率（--core 只查 14 节核心课）
tools/build_review_bank.py 把全站测验抽成 review.html 的内嵌题库（--check 供 CI）
QUIZ-STYLE.md              测验设计规范（选项等长、位置轮换、每题一句解释）
review.html                间隔复习：229 题按 10 分钟→30 天抽题，跨章节混排
cert/                      认证备考：115 条考纲逐条对照 + 5 个备考工具箱页（速查/实验/闪卡/术语/考试信息）
hugo/                  Hugo 源站：hugo.yaml、layouts、assets/css/project.css、data/home/zh.yaml
```

每个课程页在 Hugo 里是一个 leaf bundle：`index.md` 只放 front matter（标题、摘要、别名、版心宽度）和一行 `{{< raw-lesson >}}`，正文与交互脚本在 `body.txt`，由 `layouts/_shortcodes/raw-lesson.html` 读出来塞进 `.lesson.td-content` 容器。这样既保住每页原有的动画与交互，又能吃到主题的导航、侧栏、深浅色、站内搜索和目录排版。旧页面的 `.html` 地址通过 `aliases` 重定向到新路由，外链不会断。

## 本地构建

```bash
python3 tools/build_review_bank.py        # 课程页测验 → review.html 题库（改题后必跑）
python3 tools/migrate_to_hugo.py          # 课程页 → Hugo 内容包（可重复执行）
python3 tools/gen_changelog.py            # 更新日志（可选 --upstream /tmp/upstream）
python3 tools/build_search_index.py       # 生成概念搜索索引
hugo server --source hugo --port 1313 --baseURL http://localhost:1313/ai-infra-visual-course/
```

预览地址 `http://localhost:1313/ai-infra-visual-course/`。注意必须用 `localhost` 而非 `127.0.0.1`（webfont 跨域），且必须显式给 `--baseURL`——`hugo.yaml` 开了 `canonifyURLs`，不加这个参数资源会指到生产域名。

生产构建：

```bash
hugo --source hugo --environment production \
  --baseURL https://fadewalk.github.io/ai-infra-visual-course/ --cleanDestinationDir
```

## 概念搜索

全站（所有 Hugo 课程页 + 术语图鉴）接入统一概念搜索：按 `⌘K` / `Ctrl+K`、`/` 或点主题搜索按钮打开，支持分类筛选、中英文/缩写/别名、最近搜索，结果卡展示一句话定义，并可跳转课程页、Atlas 组件抽屉或术语图鉴定位（如 `glossary/#term-55`）。

索引与脚本均为静态文件，CI 会在 Hugo 构建前自动生成：

```bash
python3 tools/build_search_index.py   # 生成 hugo/static/search-index.json，并同步 assets/search.js → hugo/static/assets/search.js
```

索引来源是 `assets/nav.js` 的课程页结构、各课页 HTML 标题/摘要与 `glossary.html` 的术语数据。改完课程标题、摘要或术语后重新跑一次脚本再构建即可。

## 部署

GitHub Actions 自动部署到 Pages（`.github/workflows/pages.yml`）：推送到 `main` 后，流水线装 Hugo 0.171.x 与 Go、克隆上游仓库、跑 `migrate_to_hugo.py`、`gen_changelog.py` 与 `build_search_index.py`、`hugo` 构建，然后发布 `hugo/public`。本地不需要提交构建产物（`hugo/public/` 已在 `.gitignore` 里）。

## 跟进上游更新

本站是二次加工，不能自己漂在前面。上游 [ForceInjection/AI-fundamentals](https://github.com/ForceInjection/AI-fundamentals)（你 fork 到 `fadewalk/AI-fundamentals`）的 Markdown 一改，这里就该跟着改，否则课程会停在旧版本。

对应关系不手写：每页底部都链了上游原文，脚本从 HTML 里抽链接即可。

```bash
python3 tools/check_sync.py --all          # 巡检：上游改过的文件 + 整块没覆盖的章节
python3 tools/check_sync.py --init         # 确认追平后，刷新内容哈希基线
```

判定用内容哈希（`.sync-state.json`），不看时间戳——上游常年全仓格式化，按时间戳会天天报红。`--all` 会额外列出「上游有、本站整块没做」的章节（当前口径：`02_dpu_programming` 仍只有外链）。

自动化在 `.github/workflows/sync-check.yml`：每周一 09:00（北京时间）跑一次，发现漂移就开/更新一个 `sync` issue；也可以手动 `workflow_dispatch`。注意 GitHub 对公开仓库的定时任务有「60 天无提交自动停用」的限制。

收到提醒后的追平顺序：先读上游 diff，判断是「口径/格式修正」还是「新增内容」；前者只改对应页的说法与数字，后者才新开页面（新页面要同时加 `assets/nav.js` 的 `CH`、`tools/migrate_to_hugo.py` 的 `SECTIONS`、`hugo/data/teach.yaml` 的学习目标）。

## 说明

- 课程为原创可视化与导读；引用的上游文章版权归原作者，站内"延伸阅读"均链接回上游原文。
- 制作规范与批次进度见站点「课程目录」页的状态标记（✅ / 🕐 P1-P3）。
- 手改 `hugo/content/**/body.txt` 会被下次 `migrate_to_hugo.py` 覆盖；要改正文请改对应的根目录 `.html` 源文件，要改样式请改 `tools/lesson_page.py` 的映射表或 `hugo/assets/css/project.css`。
