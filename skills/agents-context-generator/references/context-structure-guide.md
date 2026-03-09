# .agents-context 目录结构指南

本文档详细说明 `.agents-context` 目录的组织结构、文件命名规范和内容组织原则。

## 目录概览

```
.agents-context/
├── 01-project-overview/       # 项目概览
├── 02-commands-reference/     # 命令参考
├── 03-coding-standards/       # 编码规范
├── 04-development-patterns/   # 开发模式
├── 05-testing-guide/          # 测试指南
├── 06-workflows/              # 工作流程
└── 07-reference/              # 参考文档
```

## 命名规范

### 目录命名

- **数字前缀**: 使用 2 位数字前缀（01-99）保证顺序
- **短横线分隔**: 使用 kebab-case（如 `project-overview`）
- **语义明确**: 目录名应清楚表明内容类别

### 文件命名

- **数字前缀**: 同一目录内的文件使用数字前缀排序
- **类型前缀**: 使用类型缩写表明文档类型
  - `ref.` - 参考文档（reference）
  - `std.` - 编码规范（standard）
  - `dev.` - 开发模式（development pattern）
  - `flow.` - 工作流程（workflow）
  - `cmd.` - 命令参考（command）
  - `guide.` - 指南文档（guide）

### 命名示例

```
01-project-overview/
├── 01.ref-architecture.md      # 架构参考文档
├── 02.ref-environment.md       # 环境参考文档
└── README.md                   # 目录索引

03-coding-standards/
├── 01.std-code-style.md        # 代码风格规范
├── 02.std-imports.md           # 导入规范
├── 03.std-typescript.md        # TypeScript 规范
├── 04.std-naming.md            # 命名规范
└── README.md
```

## 01-project-overview/ - 项目概览

### 目的

提供项目的整体视图，包括架构、技术栈、环境要求等。

### 推荐文件

| 文件名 | 说明 | 内容示例 |
|--------|------|----------|
| `01.ref-architecture.md` | 架构设计 | 技术栈、架构层次、模块化设计 |
| `02.ref-environment.md` | 环境要求 | Node 版本、包管理器、开发工具 |
| `README.md` | 目录索引 | 文档列表和简要说明 |

### 内容组织

```markdown
# 架构设计

## 技术栈
- 框架、路由、状态管理等

## 架构层次
- 分层架构图示

## 模块化设计
- 目录结构、自动导入等
```

## 02-commands-reference/ - 命令参考

### 目的

记录项目中所有可用的命令，包括开发、构建、测试、部署等。

### 推荐文件

| 文件名 | 说明 | 内容示例 |
|--------|------|----------|
| `01.cmd-dev.md` | 开发命令 | `pnpm dev`, `pnpm preview` |
| `02.cmd-build.md` | 构建命令 | `pnpm build`, `pnpm release` |
| `03.cmd-lint.md` | 代码检查 | `pnpm type-check`, `pnpm lint:eslint` |
| `04.cmd-other.md` | 其他命令 | `pnpm commit`, `pnpm api:update` |
| `05.cmd-environment.md` | 环境变量 | 环境变量配置说明 |
| `README.md` | 目录索引 | 命令分类和快速查找 |

### 内容组织

```markdown
# 开发命令

## 启动开发服务器
\`\`\`bash
pnpm dev
\`\`\`

## 参数说明
- `--port`: 指定端口
- `--host`: 指定主机

## 常见问题
...
```

## 03-coding-standards/ - 编码规范

### 目的

定义项目的编码标准，确保代码质量和一致性。

### 推荐文件

| 文件名 | 说明 | 通用性 |
|--------|------|--------|
| `01.std-code-style.md` | 代码风格 | ✅ 通用 |
| `02.std-imports.md` | 导入规范 | ✅ 通用 |
| `03.std-typescript.md` | TypeScript 规范 | TS 项目 |
| `04.std-naming.md` | 命名规范 | ✅ 通用 |
| `05.std-vue.md` | Vue 规范 | Vue 项目 |
| `06.std-pinia.md` | Pinia 规范 | Vue 项目 |
| `07.std-http.md` | HTTP 服务规范 | ✅ 通用 |
| `08.std-error-handling.md` | 错误处理规范 | ✅ 通用 |
| `09.std-styling.md` | 样式规范 | ✅ 通用 |
| `10.std-composables.md` | Composables 规范 | Vue 项目 |
| `11.std-component-library.md` | UI 组件库规范 | ✅ 通用 |
| `README.md` | 目录索引 | ✅ 通用 |

### 内容组织

```markdown
# 命名约定

## 文件命名
- 使用 kebab-case

## 变量命名
- 使用 camelCase

## 示例
\`\`\`typescript
// ✅ 正确
const userName = 'John'

// ❌ 错误
const UserName = 'John'
\`\`\`
```

## 04-development-patterns/ - 开发模式

### 目的

提供常见开发任务的模式和最佳实践，如创建页面、组件、集成 API 等。

### 推荐文件

| 文件名 | 说明 | 通用性 |
|--------|------|--------|
| `01.dev-page-creation.md` | 页面创建模式 | ✅ 通用 |
| `02.dev-component-patterns.md` | 组件开发模式 | ✅ 通用 |
| `03.dev-state-management.md` | 状态管理模式 | ✅ 通用 |
| `04.dev-api-integration.md` | API 集成模式 | ✅ 通用 |
| `05.dev-form-patterns.md` | 表单开发模式 | ✅ 通用 |
| `06.dev-table-patterns.md` | 表格开发模式 | ✅ 通用 |
| `07.dev-modal-patterns.md` | 弹窗开发模式 | ✅ 通用 |
| `08.dev-dict-guide.md` | 字典使用指南 | 特定项目 |
| `README.md` | 目录索引 | ✅ 通用 |

### 内容组织

```markdown
# 页面创建

## 快速参考
- 列表页面 → TableRender + FormRender
- 表单页面 → FormRender

## 基本结构
\`\`\`vue
<script setup lang="ts">
// 代码示例
</script>

<template>
  <!-- 模板示例 -->
</template>
\`\`\`

## 最佳实践
...
```

## 05-testing-guide/ - 测试指南

### 目的

提供测试相关的指导，包括测试框架配置、测试策略、测试最佳实践等。

### 推荐文件

| 文件名 | 说明 | 内容示例 |
|--------|------|----------|
| `README.md` | 测试指南主文档 | 测试框架说明、配置、最佳实践 |

### 内容组织

```markdown
# 测试指南

## 测试框架
- 当前使用的测试框架（如果有）
- 如果没有测试框架，明确说明

## 测试策略
- 单元测试
- 集成测试
- E2E 测试

## 最佳实践
...
```

**注意**: 如果项目没有配置测试框架，应在 README.md 中明确说明，避免 AI 错误地尝试编写测试。

## 06-workflows/ - 工作流程

### 目的

定义项目的标准工作流程，如日常开发、代码提交、API 更新等。

### 推荐文件

| 文件名 | 说明 | 内容示例 |
|--------|------|----------|
| `01.flow-development.md` | 开发流程 | 本地开发、调试、测试流程 |
| `02.flow-code-generation.md` | AI 代码生成流程 | AI 辅助开发的 lint 工作流 |
| `03.flow-api-update.md` | API 更新流程 | 更新 HTTP 服务代码的流程 |
| `04.flow-commit.md` | 提交流程 | Git 提交规范和流程 |
| `README.md` | 目录索引 | 流程分类和快速查找 |

### 内容组织

```markdown
# 开发流程

## 1. 创建功能分支
\`\`\`bash
git checkout -b feature/my-feature
\`\`\`

## 2. 开发和测试
\`\`\`bash
pnpm dev
pnpm type-check
\`\`\`

## 3. 提交代码
...
```

## 07-reference/ - 参考文档

### 目的

提供项目的参考信息，如组件库、自动导入、项目结构、约束、Skills 等。

### 推荐文件

| 文件名 | 说明 | 通用性 |
|--------|------|--------|
| `01.ref-component-library.md` | UI 组件库参考 | ✅ 通用 |
| `02.ref-auto-imports.md` | 自动导入配置 | 如果有配置 |
| `03.ref-project-structure.md` | 项目结构说明 | ✅ 通用 |
| `04.ref-constraints.md` | 重要约束 | ✅ 通用（重要！） |
| `05.ref-skills.md` | Skills 引用 | 如果有 skills |
| `README.md` | 目录索引 | ✅ 通用 |

### 内容组织

```markdown
# 重要约束

> 本文档是项目中所有重要约束的**唯一权威来源**

## 1. 包管理器
**必须使用 pnpm >= 10.0.0**

## 2. Node 版本
**需要 Node.js >= 24.0.0**

## 3. 提交前检查
**必须运行以下命令**：
\`\`\`bash
pnpm type-check
pnpm lint:eslint
\`\`\`
```

**重要**: `04.ref-constraints.md` 应该是约束的**唯一权威来源**，其他文档应引用此文档而非重复说明。

## README.md 规范

每个目录都应包含 README.md 作为索引和导航。

### README.md 结构

```markdown
# {目录名称}

## 文档列表

- [01.xxx.md](01.xxx.md) - 简要说明
- [02.xxx.md](02.xxx.md) - 简要说明
...

## 快速导航

### 按场景查找
- 场景 1 → [相关文档]
- 场景 2 → [相关文档]

## 相关文档
- [其他目录的相关文档](../other-dir/xxx.md)
```

## 文档间引用

### 相对路径引用

```markdown
<!-- 引用同目录文件 -->
[命名约定](./04.std-naming.md)

<!-- 引用父目录文件 -->
[约束](../07-reference/04.ref-constraints.md)

<!-- 引用子目录文件 -->
[Vue 规范](./03-coding-standards/05.std-vue.md)
```

### AGENTS.md 中的 @ 引用

在 AGENTS.md 中使用 `@` 标记需要加载的文件：

```markdown
### 自动加载规则

@.agents-context/07-reference/04.ref-constraints.md
@.agents-context/03-coding-standards/04.std-naming.md

### 按需加载规则

**表单开发**：
@.agents-context/04-development-patterns/05.dev-form-patterns.md
```

## 渐进式披露原则

### 三层加载

1. **AGENTS.md**: 核心约束和快速参考（始终加载）
2. **自动加载文档**: 强制性约束（任务开始时加载）
3. **按需加载文档**: 特定场景文档（相关任务时加载）

### 内容分配

- **AGENTS.md**: 
  - 文件加载规则
  - 核心约束摘要（简要）
  - 核心编码实践（简要）
  - 文档索引

- **.agents-context/**:
  - 详细说明
  - 代码示例
  - 最佳实践
  - 故障排除

## 文档质量标准

### 必须包含

1. **清晰的标题**: 使用 Markdown 标题层级
2. **代码示例**: 使用正确的语法高亮
3. **示例对比**: 使用 ✅/❌ 标记正确/错误示例
4. **简要说明**: 每个规则都应说明原因

### 推荐包含

1. **目录结构**: 较长文档应包含目录
2. **快速参考**: 提供快速查找的表格或列表
3. **相关文档**: 链接到相关文档
4. **常见问题**: FAQ 或故障排除

### 避免内容

1. **重复说明**: 同一内容不应在多处重复
2. **过时信息**: 定期更新过时的内容
3. **冗长描述**: 保持简洁，避免冗余
4. **主观评价**: 使用客观描述，避免主观判断

## 特殊场景处理

### 无测试框架

如果项目没有测试框架：

```markdown
# 测试指南

⚠️ **当前项目未配置测试框架**

## 注意事项
- **禁止**添加测试框架或编写测试
- 如需添加测试，请先与团队讨论并更新本文档
```

### 微前端架构

如果项目使用微前端：

```markdown
# 架构设计

## 微前端架构
本项目支持无界(wujie)微前端架构

### 注意事项
- 避免全局变量污染
- 注意样式隔离
- 考虑子应用的生命周期
```

### 自动导入

如果项目配置了自动导入：

```markdown
# 自动导入配置

以下内容已配置自动导入，**无需手动 import**：

- Vue 3 Composition API
- Vue Router
- Pinia
- VueUse
- 自定义 hooks
- Arco Design 组件
```

## 更新和维护

### 何时更新

1. **技术栈变更**: 添加/移除依赖时
2. **架构调整**: 修改项目架构时
3. **规范变更**: 更新编码规范时
4. **新增功能**: 添加新的开发模式时

### 更新流程

1. 更新相关文档内容
2. 检查文档间引用是否有效
3. 更新 AGENTS.md 的索引（如果需要）
4. 更新文档底部的"最后更新"时间

### 版本控制

每个文档底部应包含最后更新时间：

```markdown
---

**最后更新**: 2026-03-09
```
