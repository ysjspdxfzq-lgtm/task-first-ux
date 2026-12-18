```text
请从 https://github.com/ysjspdxfzq-lgtm/task-first-ux 自动下载并安装最新版 Skill，读取并理解 SKILL.md，后续所有后台产品设计、UI/UX 和前端开发任务默认遵循该 Skill。
```

复制上面这句话，发给支持联网和安装 Skill 的智能体。也可以[手动安装](#手动安装)。

# Task First UX · 后台产品设计

**Task First UX 是一款面向 B 端后台、管理系统和控制台的中文设计 Skill。** 给智能体一份 PRD、一段业务流程或一个现有页面，它会先梳理用户要完成的任务，再给出页面布局、关键交互和验收方法。

例如，同样是分派工单，处理一条超时告警时，首屏要让值班员看清谁能及时接手。班前分配一批工单时，调度员要先看各类工单的数量和可用人手。任务起点变了，首屏重点和操作方式也跟着变。

[下载安装包](https://github.com/ysjspdxfzq-lgtm/task-first-ux/releases/latest/download/task-first-ux.zip) · [阅读 Skill](task-first-ux/SKILL.md) · [查看设计推导示例](task-first-ux/references/derivation.md)

## 手动安装

下载上方 ZIP，解压后将整个 `task-first-ux` 文件夹放入 Codex 的技能目录。保留文件夹内的相对路径，确认 `task-first-ux/SKILL.md` 可读。若已安装同名版本，更新前先保留自己的修改。

## 试一次

> 用 $task-first-ux 评审一个批量分派页面。调度员可以按条件筛选工单，跨页选择后分派给多人。部分工单可能已被其他同事处理。请给出首屏布局、提交前的范围核对、部分失败后的恢复方式，以及判断改版是否有效的指标。

## 按需使用

| 想解决的问题 | 参考 |
| --- | --- |
| 同样的功能，换个任务起点，界面应该怎么变？ | [从工作路径推导界面](task-first-ux/references/derivation.md) |
| 如何沿用已有技术栈、组件库和 DESIGN.md？ | [组件选型与工程落地](task-first-ux/references/components.md) |
| 如何验收圆角、焦点、动效、浮层与异常反馈？ | [组件规范与验收](task-first-ux/references/component-spec.md) |
| 如何比较操作步数、耗时、正确率与误操作？ | [度量方法](task-first-ux/references/measure.md) |

## 可选的数据汇总

复制[空白记录表](task-first-ux/assets/study.csv)，按度量方法填写匿名测试记录。在仓库根目录使用 Python 3 运行下列命令即可按任务、方案和人群汇总。

```sh
python3 task-first-ux/scripts/summarize.py study.csv
```

统计脚本仅使用 Python 标准库。设计走查和自动化测试可以验证路径，实际用户的完成率和用时需要通过用户测试获取。
