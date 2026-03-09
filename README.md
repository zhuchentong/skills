# Skills

个人技能集合，包含开发偏好和最佳实践。

## Skills

| Skill | Description | 安装命令 |
|-------|-------------|---------|
| [agents-context-generator](./skills/agents-context-generator) | 为软件项目自动创建 AI 友好的开发文档系统，生成 AGENTS.md 和 .agents-context 文档目录 | `pnpx skills add zhuchentong/skills --skill='agents-context-generator'` |
| [arco-design-vue](./skills/arco-design-vue) | Arco Design Vue 组件库参考指南，提供完整的组件 API、使用示例和最佳实践 | `pnpx skills add zhuchentong/skills --skill='arco-design-vue'` |
| [form-render](./skills/form-render) | 使用 @gopowerteam/form-render 创建声明式表单，支持表单验证、字段联动和动态表单 | `pnpx skills add zhuchentong/skills --skill='form-render'` |
| [modal-render](./skills/modal-render) | Vue 3 模态框/抽屉组件，支持对话框、抽屉、确认框、表单提交等功能 | `pnpx skills add zhuchentong/skills --skill='modal-render'` |
| [request](./skills/request) | 项目网络请求库使用指南，提供 Service 调用、分页、上传等功能 | `pnpx skills add zhuchentong/skills --skill='request'` |
| [sync-upstream-code](./skills/sync-upstream-code) | 同步上游仓库代码，智能处理 package.json 和 pnpm-lock.yaml 冲突 | `pnpx skills add zhuchentong/skills --skill='sync-upstream-code'` |
| [table-render](./skills/table-render) | Vue 3 高性能表格组件，支持分页、排序、筛选、导出和多种列渲染器 | `pnpx skills add zhuchentong/skills --skill='table-render'` |

## 添加新 Skill

1. 在 `skills/` 目录下创建新的 skill 目录
2. 创建 `SKILL.md` 文件（参考 agents-context-generator）
3. 添加必要的 scripts/references/assets
4. 更新本 README 的 Skills 表格

## 安装

```bash
pnpx skills add zhuchentong/skills --skill='*'
```

## 使用

在项目中创建 AGENTS.md 引用需要的 skills，或让 AI 自动触发。
