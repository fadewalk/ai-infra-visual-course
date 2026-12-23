#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""课程页 → Hugo + OINK 内容包。

用法：
    python3 tools/migrate_to_hugo.py            # 全量重建 hugo/content
    python3 tools/migrate_to_hugo.py --dry-run  # 只打印将要写入的路径

目录权威仍是 assets/nav.js 的 CH / STAGES：章节名、页面顺序、一句话摘要都从那里读，
所以「新增一页只改 nav.js」的约定没有变，重跑本脚本即可同步到站点。
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_page  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
HUGO = ROOT / 'hugo'
CONTENT = HUGO / 'content'
NAV_JS = ROOT / 'assets' / 'nav.js'
QUIZ_JS = ROOT / 'assets' / 'quiz.js'
UPSTREAM = 'https://github.com/ForceInjection/AI-fundamentals/blob/main/'

# 目录名 → (站点章节名, 侧边栏序号, 一句话摘要)
SECTIONS = {
    'ml_basics': ('机器学习基础', 5,
                  'AI / ML / DL / RL 的关系、神经网络与过拟合实验、浏览器里真跑 Q-learning。'),
    '01_hardware_architecture': ('硬件架构与互连', 10,
                                 '从 SM / Warp / Tensor Core / HBM 到 PCIe、NVLink：先把一块卡和它的总线看清楚。'),
    '02_gpu_programming': ('GPU 编程', 20,
                           '第一个 CUDA Kernel、线程编号交互、PyTorch 扩展骨架。'),
    '02_npu_programming': ('NPU 编程', 21,
                           '昇腾世界一页通，与 CUDA 生态逐项对照。'),
    '02_dpu_programming': ('DPU / BlueField', 22,
                           'DPU 三种形态、DOCA 服务、SuperNIC，以及它在 AI 集群里管什么。'),
    '03_ai_cluster_ops': ('集群运维与通信', 30,
                          'nvidia-smi、XID、健康检查、IB/RDMA、NCCL、GPU 巡检与自愈、告警治理、eBPF/Nsight 剖析、OnCall 事故指挥。'),
    '04_cloud_native_ai_platform': ('云原生 AI 平台', 40,
                                    'GPU Pod 六步旅程、整卡与切片、Gang 调度、HAMi / Kueue、调度器四选一、存储、GitOps 与 Argo CD、多租户安全与 FinOps、MLOps 工作流、K8s 四大插件、1000 节点规模与镜像/可观测性、平台工具开发。'),
    '05_model_training_and_fine_tuning': ('训练与微调', 50,
                                          '训练循环、显存账、SFT 与对齐、框架地图、训练作业排障、数据供给链、分布式训练与后训练。'),
    '06_llm_theory_and_fundamentals': ('LLM 理论与基础', 60,
                                       '文字接龙与温度、Transformer 拆解、工程概念补全。'),
    '07_rag_and_tools': ('RAG 与工具', 70,
                         '检索增强全流程、微调与 RAG 选型、GraphRAG。'),
    '08_agentic_system': ('智能体系统', 80,
                          'ReAct 循环、MCP、记忆与多智能体、上下文工程、Agent 与 RAG 基础设施。'),
    '09_inference_system': ('推理系统', 90,
                            'Prefill / Decode、KV Cache、并行策略、PD 分离、引擎选型、推理控制面与成本、评测与发布闭环。'),
    '10_ai_related_course': ('课程与讲座', 100,
                             '外部优质教程的地图与接入时机，AI 编译器入门。'),
    '11_ai_native_everything': ('AI Native 一切', 110,
                                '当基础设施长出智能：这个方向在讲什么。'),
    '12_video_generation': ('视频生成', 105,
                            '3D token、流匹配与整流、视频 DiT 的三块推理成本：缓存跳步、量化、并行、多模态基础设施。'),
    '98_llm_programming': ('LLM 编程', 111,
                           '把模型当成被编排的一环：LLM 编程的基本盘。'),
    '99_misc': ('杂项', 112,
                '没归类的导读与备忘。'),
    'cert': ('认证备考（NVIDIA 考纲对照）', 115,
             '四门 NVIDIA 认证、115 条考纲逐条对照本站页面（NCA-AIIO、NCP-AII、NCP-AIO、NCP-AIN），另含速查表、上机实验、闪卡与术语工具箱。'),
    'interview': ('面试冲刺', 120,
                  '28 问题库、2026 趋势、生产指标体系、JD 对照、岗位路线。'),
}

# 根目录的独立页（不在 CH 里，自己成页）；更新日志由 gen_changelog.py 全权生成，不在此列
STANDALONE = {
    'glossary': dict(title='术语图鉴', link='术语图鉴', weight=200, width='wide',
                     desc='60+ 个 AI Infra 黑话：一句话解释 + SRE 类比，可搜索、带思维导图。'),
    'plan': dict(title='四周实操计划', link='实操计划', weight=210, width='normal',
                 desc='从租一张卡到跑通训练与推理：四周、每周一个可验收的产出。'),
    'capstone': dict(title='端到端 Capstone', link='Capstone', weight=215, width='wide',
                     desc='三条可验收项目线：7B 上线、多租户 GPU 平台、生产级 RAG/Agent。'),
    'review': dict(title='间隔复习', link='间隔复习', weight=220, width='normal',
                   desc='229 道测验按 10 分钟到 30 天抽题，跨章节混排；答错自动回到队首。'),
}

# 演示密度高的页面放宽版心，纯阅读页保持主题默认行宽
PAGE_WIDTH = {
    '09_inference_system/02_parallelism.html': 'wide',
    '09_inference_system/03_kv_capacity_calc.html': 'wide',
    '09_inference_system/04_batching_attention.html': 'wide',
    '05_model_training_and_fine_tuning/02_memory_calc.html': 'wide',
    '05_model_training_and_fine_tuning/06_framework_map.html': 'wide',
    '04_cloud_native_ai_platform/02_scheduling_demo.html': 'wide',
    '04_cloud_native_ai_platform/01_k8s_gpu.html': 'wide',
    '04_cloud_native_ai_platform/06_gitops_argocd.html': 'wide',
    '04_cloud_native_ai_platform/07_governance_finops.html': 'wide',
    '04_cloud_native_ai_platform/08_mlops_workflow.html': 'wide',
    '05_model_training_and_fine_tuning/08_data_supply_chain.html': 'wide',
    '05_model_training_and_fine_tuning/09_distributed_post_training.html': 'wide',
    '09_inference_system/13_eval_release_loop.html': 'wide',
    '08_agentic_system/03_agent_rag_infra.html': 'wide',
    '12_video_generation/02_multimodal_infra.html': 'wide',
    '01_hardware_architecture/01_gpu_vs_cpu.html': 'wide',
    '01_hardware_architecture/06_chips.html': 'wide',
    '03_ai_cluster_ops/02_gpu_troubleshoot_sim.html': 'wide',
    '03_ai_cluster_ops/05_gpu_health_selfheal.html': 'wide',
    '03_ai_cluster_ops/06_ebpf_nsight_profiling.html': 'wide',
    '03_ai_cluster_ops/07_oncall_incident_lab.html': 'wide',
    '04_cloud_native_ai_platform/09_k8s_plugin_internals.html': 'wide',
    '04_cloud_native_ai_platform/10_large_cluster_scale.html': 'wide',
    '04_cloud_native_ai_platform/11_platform_tooling_go.html': 'wide',
    '04_cloud_native_ai_platform/12_bcm_mission_control.html': 'wide',
    '04_cloud_native_ai_platform/13_slurm.html': 'wide',
    '04_cloud_native_ai_platform/14_runai.html': 'wide',
    '03_ai_cluster_ops/08_server_bringup.html': 'wide',
    '03_ai_cluster_ops/10_gpu_host_software.html': 'wide',
    '03_ai_cluster_ops/11_ai_factory_network.html': 'wide',
    '03_ai_cluster_ops/12_spectrum_roce.html': 'wide',
    '03_ai_cluster_ops/13_infiniband_ufm.html': 'wide',
    '01_hardware_architecture/07_nvidia_stack.html': 'wide',
    '01_hardware_architecture/08_datacenter_facility.html': 'wide',
    '02_dpu_programming/01_overview.html': 'wide',
    'cert/index.html': 'wide',
    'cert/nca-aiio.html': 'wide',
    'cert/ncp-aii.html': 'wide',
    'cert/ncp-aio.html': 'wide',
    'cert/ncp-ain.html': 'wide',
    'cert/exam-info.html': 'wide',
    'cert/cheatsheets.html': 'wide',
    'cert/labs.html': 'wide',
    'cert/flashcards.html': 'wide',
    'cert/terms.html': 'wide',
    'interview/04_jd_mapping.html': 'wide',
}

FRONT = '---\n'


def load_nav():
    script = r'''
const fs = require('fs');
const src = fs.readFileSync(process.argv[1], 'utf8');
const start = src.indexOf('function P(');
const end = src.indexOf('var STAGES');
const tail = src.indexOf('];', end) + 2;
const code = src.slice(start, tail);
const UP = process.argv[2];
const fn = new Function('UP', 'ROOT', code + ';return {CH: CH, STAGES: STAGES};');
process.stdout.write(JSON.stringify(fn(UP, '/')));
'''
    out = subprocess.run(['node', '-e', script, str(NAV_JS), UPSTREAM],
                         capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def yaml_str(value):
    return json.dumps(value, ensure_ascii=False)


def url_for(page_path):
    """旧页路径 → 新路由（目录式）。"""
    new = page_path[:-5] if page_path.endswith('.html') else page_path
    if new.endswith('/index'):
        new = new[: -len('/index')]
    url = '/' + new.strip('/')
    return url + '/' if url != '/' else '/'


def build_pages(nav):
    """返回 (pages, section_order)；pages 保留 nav 顺序与归属章节。"""
    pages, order = [], []
    for group in nav['CH']:
        for entry in group['pages']:
            if entry.get('ref'):
                continue
            path = entry['p']
            section = path.split('/')[0] if '/' in path else ''
            if section and section not in order:
                order.append(section)
            pages.append(dict(group=group, **entry, section=section))
    return pages, order


def write_page(page, bundle_dir, dry_run, section_index=False):
    """section_index=True：该页是章节首页（如 cert/index.html），写成 <章节>/_index.md + body.txt，
    权重沿用章节权重，避免盖掉侧栏里的章节顺序。"""
    src = ROOT / page['p']
    html = src.read_text(encoding='utf-8')
    title, subtitle, css, body = lesson_page.extract(html, page['p'])
    fragment = lesson_page.wrap(css, body)

    meta = SECTIONS.get(page['section'])
    front = {
        'title': title or page['t'],
        'linkTitle': page['t'],
        'description': subtitle or page.get('d', ''),
        'weight': meta[1] if (section_index and meta) else page['weight'],
        'type': 'docs',
        'page_width': PAGE_WIDTH.get(page['p'], 'normal'),
        'aliases': [url_for(page['p'])[:-1] + '.html'],
        'params': {'kind': page.get('k', '')},
    }
    if meta:
        front['params']['chapter'] = meta[0]

    md = FRONT + yaml_lines(front) + '---\n\n{{< raw-lesson >}}\n'
    if dry_run:
        print('  page  ', bundle_dir.relative_to(ROOT))
        return
    bundle_dir.mkdir(parents=True, exist_ok=True)
    (bundle_dir / ('_index.md' if section_index else 'index.md')).write_text(md, encoding='utf-8')
    (bundle_dir / 'body.txt').write_text(fragment, encoding='utf-8')


def yaml_lines(data, indent=0):
    lines = []
    pad = '  ' * indent
    for key, value in data.items():
        if isinstance(value, dict):
            lines.append('%s%s:' % (pad, key))
            lines.append(yaml_lines(value, indent + 1).rstrip('\n'))
        elif isinstance(value, list):
            lines.append('%s%s:' % (pad, key))
            for item in value:
                lines.append('%s  - %s' % (pad, yaml_str(item)))
        elif isinstance(value, bool):
            lines.append('%s%s: %s' % (pad, key, 'true' if value else 'false'))
        elif isinstance(value, int):
            lines.append('%s%s: %d' % (pad, key, value))
        else:
            lines.append('%s%s: %s' % (pad, key, yaml_str(value)))
    return '\n'.join(lines) + '\n'


def write_section(section, pages, group, dry_run):
    meta = SECTIONS.get(section)
    if not meta:
        print('  ! 未知章节 %s，按目录名兜底' % section)
        meta = (section, 900, '')
    name, weight, desc = meta
    up = group.get('up') or ''
    parts = []
    if up:
        parts.append('对应上游章节：[%s](%s)' % (up.split('/')[-2], up))
    first = pages[0]
    parts.append('本章 **%d 页**，建议按顺序读；每页都是可以点、可以拖的交互页，'
                 '读完再回上游读原文。' % len(pages))
    if section == 'cert':
        parts = ['四门 NVIDIA 认证（AI 运维 / AI 基础设施 / AI 网络）的考纲逐条对照与备考工具箱：'
                 '**115 条**考纲保留原文转述，每条标注对应本站页面与「✅ 已有 / 🆕 新补」，另配速查表、上机实验、闪卡与术语表。'
                 '从[认证总览](/cert/)进，按权重域从高到低读。']
    if section == 'interview':
        parts = ['五件套：题库、趋势、指标、JD 对照、岗位路线。面试前按这个顺序过一遍，'
                 '每页底部都有互相跳转。']
    front = {
        'title': name,
        'description': desc,
        'weight': weight,
        'type': 'docs',
        'pager': False,
    }
    md = FRONT + yaml_lines(front) + '---\n\n' + '\n\n'.join(parts) + '\n'
    target = CONTENT / section / '_index.md'
    if dry_run:
        print('  sect  ', target.relative_to(ROOT))
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(md, encoding='utf-8')


def write_standalone(key, dry_run):
    info = STANDALONE[key]
    src = ROOT / ('%s.html' % key)
    html = src.read_text(encoding='utf-8')
    title, subtitle, css, body = lesson_page.extract(html, '%s.html' % key)
    fragment = lesson_page.wrap(css, body)
    front = {
        'title': info['title'],
        'linkTitle': info['link'],
        'description': subtitle or info['desc'],
        'weight': info['weight'],
        'type': 'docs',
        'page_width': info['width'],
        'pager': False,
        'toc_hide': True,
        'aliases': ['/%s.html' % key],
    }
    md = FRONT + yaml_lines(front) + '---\n\n{{< raw-lesson >}}\n'
    target = CONTENT / key
    if dry_run:
        print('  page  ', target.relative_to(ROOT))
        return
    target.mkdir(parents=True, exist_ok=True)
    (target / 'index.md').write_text(md, encoding='utf-8')
    (target / 'body.txt').write_text(fragment, encoding='utf-8')


def write_catalog(nav, pages, dry_run):
    by_group = []
    for group in nav['CH']:
        items = []
        for entry in group['pages']:
            if entry.get('ref'):
                items.append('- %s —— %s' % (entry['t'], entry.get('d', '')))
            else:
                items.append('- [%s](%s)　%s' % (entry['t'], url_for(entry['p']), entry.get('d', '')))
        by_group.append((group, items))

    lines = ['## 怎么用这份目录', '',
             '章节顺序与上游仓库 [AI-fundamentals](https://github.com/ForceInjection/AI-fundamentals) '
             '一一对齐：先点章节标题进章节页，再按页序读。想按「先建立直觉」的顺序走，'
             '去[学习路径](/path/)。', '']
    for group, items in by_group:
        no = group['no']
        heading = ('%s · %s' % (no, group['name'])) if no.isdigit() else group['name']
        lines.append('## %s' % heading)
        lines.append('')
        lines.extend(items)
        lines.append('')

    front = {
        'title': '课程目录',
        'linkTitle': '课程目录',
        'description': '与上游仓库 1:1 对齐的全部章节；每章都标明页数与阅读顺序。',
        'weight': 190,
        'type': 'docs',
        'pager': False,
        'toc_hide': True,
    }
    md = FRONT + yaml_lines(front) + '---\n\n' + '\n'.join(lines)
    target = CONTENT / 'catalog'
    if dry_run:
        print('  page  ', target.relative_to(ROOT))
        return
    target.mkdir(parents=True, exist_ok=True)
    (target / 'index.md').write_text(md, encoding='utf-8')


def write_path(nav, dry_run):
    lookup = {}
    for group in nav['CH']:
        for entry in group['pages']:
            if not entry.get('ref'):
                lookup[entry['p']] = entry['t']

    lines = ['## 九段路，按你的处境挑一段', '',
             '同一套页面，两种走法：想系统补齐按「完整课程目录」一章一章来；'
             '想尽快能聊就照下面走——先建立直觉，再按岗位方向加深。', '']
    for stage in nav['STAGES']:
        lines.append('## 第 %s 段 · %s' % (stage['n'], stage['name']))
        lines.append('')
        lines.append('> %s' % stage['goal'])
        lines.append('')
        for i, path in enumerate(stage['pages'], 1):
            label = lookup.get(path, path)
            lines.append('%d. [%s](%s)' % (i, label, url_for(path)))
        lines.append('')

    front = {
        'title': '学习路径',
        'linkTitle': '学习路径',
        'description': '九段路：从十四课建立直觉，到面试冲刺与岗位投递。',
        'weight': 195,
        'type': 'docs',
        'pager': False,
        'toc_hide': True,
    }
    md = FRONT + yaml_lines(front) + '---\n\n' + '\n'.join(lines)
    target = CONTENT / 'path'
    if dry_run:
        print('  page  ', target.relative_to(ROOT))
        return
    target.mkdir(parents=True, exist_ok=True)
    (target / 'index.md').write_text(md, encoding='utf-8')


def sync_quiz_js(dry_run):
    """把通用测验脚本复制到 Hugo static；源文件只有 assets/quiz.js 一份。"""
    dest = HUGO / 'static' / 'js' / 'quiz.js'
    if dry_run:
        print('  asset ', dest.relative_to(ROOT))
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(QUIZ_JS, dest)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--dry-run', action='store_true')
    parser.add_argument('--keep-standalone', action='store_true',
                        help='只重建章节页，跳过 glossary/plan 的清理与重写')
    args = parser.parse_args()

    sync_quiz_js(args.dry_run)

    nav = load_nav()
    pages, order = build_pages(nav)

    if not args.dry_run:
        wipe = list(SECTIONS) + ['catalog', 'path']
        if not args.keep_standalone:
            wipe += list(STANDALONE)
        for section in wipe:
            target = CONTENT / section
            if target.exists():
                shutil.rmtree(target)

    by_section = {}
    for page in pages:
        by_section.setdefault(page['section'], []).append(page)

    for section, items in by_section.items():
        group = items[0]['group']
        write_section(section, items, group, args.dry_run)
        for i, page in enumerate(items, 1):
            page['weight'] = i * 10
            slug = Path(page['p']).stem
            if slug == 'index':
                write_page(page, CONTENT / section, args.dry_run, section_index=True)
            else:
                write_page(page, CONTENT / section / slug, args.dry_run)

    if not args.keep_standalone:
        for key in STANDALONE:
            write_standalone(key, args.dry_run)

    write_catalog(nav, pages, args.dry_run)
    write_path(nav, args.dry_run)

    print('done: %d 页 / %d 章' % (len(pages), len(by_section)))


if __name__ == '__main__':
    main()
