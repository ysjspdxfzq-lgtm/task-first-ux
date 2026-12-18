# 组件选型与工程落地

## 先查项目，再补缺口

查项目指令、设计规范、依赖锁文件、主题、公共组件和实际调用处。记录组件来源、可用变体、状态由谁持有。公共组件改变时复验现有调用。不能从竞品外观推断其技术栈。

| 条件 | 决定 |
|---|---|
| 已有组件能支持任务 | 复用现有实现。按当前依赖版本核实交互、主题与可访问性。缺口先尝试组合或增加变体 |
| 新建 React 后台且没有指定方案 | 默认参考 [shadcn/ui](https://ui.shadcn.com/docs/theming) 的本地组件模式。核实实际采用的底层实现与状态属性。用户指定或已有技术栈优先 |
| 评估复杂后台控件 | 对照 Arco 的[分部位样式](https://github.com/arco-design/arco-design/blob/main/components/Select/style/index.less)和[动效变量](https://github.com/arco-design/arco-design/blob/main/components/style/theme/default.less)。用最难的一条真实操作验证候选方案，比较兼容性、缺口和维护成本 |
| 有对话或生成状态 | 需要时评估 [assistant-ui](https://www.assistant-ui.com/docs/api-reference/primitives/composer)。对话状态交给运行时，业务结果以服务回执为准。确定性输入可用结构化控件直接修正 |

## 从任务选表现形式

跨行比较固定属性优先用表格，靠预览辨认对象才考虑卡片。短且独立的决定可用对话框，需要频繁参照原列表时保留关键列并就近展开。关系本身需要编辑时再考虑画布。用 [Ant Design 列表页](https://ant-design.antgroup.com/docs/spec/research-list-cn)对照扫读与操作优先级。

## 让规则只有一个维护位置

- **项目 DESIGN.md** 写稳定的选用条件、可用变体、组件路径、状态职责和例外。采用 [Google DESIGN.md 格式](https://github.com/google-labs-code/design.md/blob/main/docs/spec.md)时遵循其正文和令牌约定，已有项目按自己的规范维护。
- **主题与组件** 维护实际样式值和共同交互。多工具交换设计值时再评估 [DTCG 格式](https://www.designtokens.org/tr/2025.10/format/)。文档引用变量或由源码生成，避免多份手填数值。
- **页面或业务说明** 保存单页字段、特有流程和未验证的试验。提炼规则时写明触发条件、例外和验收方法，并换个场景复验。参考[阿里云设计中心的设计工程与评估实践](https://github.com/Alibaba-Cloud-Design/vibe-designing-playbook)。

例如，翻页由服务端处理时，页面提供查询条件和总数，表格避免再次切分数据。筛选变更后明确页码和已选范围。把这条行为放在实际表格封装旁，项目规范引用它。参考 [Carbon 数据表](https://carbondesignsystem.com/components/data-table/usage/)。
