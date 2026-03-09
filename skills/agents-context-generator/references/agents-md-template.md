# AGENTS.md 模板规范

本文档定义 AGENTS.md 文件的格式、结构、内容规范和最佳实践。

## 文件目的

AGENTS.md 是 AI 理解项目的**入口文档**，提供：
- 文件加载规则（自动加载 + 按需加载）
- 核心约束摘要（强制性要求）
- 核心编码实践（快速参考）
- 参考文档索引（导航到详细文档）
- 常见任务指南（快速开始）

## 文件结构

### 标准结构

```markdown
# Agent Coding Guidelines

## 📂 文件加载规则

### 自动加载规则（强制性）
@.agents-context/07-reference/04.ref-constraints.md
...

### 按需加载规则（场景触发）
**表单开发**：
@.agents-context/04-development-patterns/05.dev-form-patterns.md
...

## ⚠️ 核心约束摘要

- **包管理器**: ...
- **Node 版本**: ...
...

## 🔑 核心编码实践

- **事件处理函数**: ...
- **方法定义**: ...
...

## 📚 参考文档索引

### 📦 项目概览
...

### ⌨️ 命令参考
...

## 💡 常见任务

### 使用 Skills
...

### 开发指南
...

---

**最后更新**: YYYY-MM-DD
```

## 各部分详细说明

### 1. 文件加载规则

#### 目的

告诉 AI 如何加载项目文档，实现渐进式披露。

#### 结构

```markdown
## 📂 文件加载规则

遇到 `@` 引用时，**必须**使用 Read 工具按以下规则加载：

### 自动加载规则（强制性）

以下文件在**任何任务开始前**必须自动加载，因为它们包含强制性约束：

@.agents-context/07-reference/04.ref-constraints.md
@.agents-context/03-coding-standards/04.std-naming.md
@.agents-context/03-coding-standards/05.std-vue.md
@.agents-context/03-coding-standards/01.std-code-style.md

### 按需加载规则（场景触发）

以下文件**仅在相关任务时**加载：

**表单开发**：
@.agents-context/04-development-patterns/05.dev-form-patterns.md

**表格开发**：
@.agents-context/04-development-patterns/06.dev-table-patterns.md

**弹窗开发**：
@.agents-context/04-development-patterns/07.dev-modal-patterns.md

**API 集成**：
@.agents-context/04-development-patterns/04.dev-api-integration.md

**创建页面**：
@.agents-context/04-development-patterns/01.dev-page-creation.md

**创建组件**：
@.agents-context/04-development-patterns/02.dev-component-patterns.md

**状态管理**：
@.agents-context/04-development-patterns/03.dev-state-management.md
```

#### 规则

1. **自动加载**: 包含强制性约束的文档，如命名规范、代码风格、重要约束
2. **按需加载**: 特定场景的文档，如表单开发、表格开发、API 集成等
3. **使用 `@` 标记**: 每个 `@` 引用独占一行，路径相对于项目根目录
4. **分类清晰**: 使用加粗标题分类（如 **表单开发**）

### 2. 核心约束摘要

#### 目的

提供强制性要求的快速参考，避免 AI 违反项目规范。

#### 结构

```markdown
## ⚠️ 核心约束摘要

> 以下内容已通过 `@` 引用自动加载，此处仅作快速参考

- **包管理器**: 必须使用 pnpm >= 10.0.0
- **Node 版本**: 需要 Node.js >= 24.0.0
- **提交前检查**: 必须运行 `pnpm type-check` 和 `pnpm lint:eslint`
- **测试框架**: 当前项目未配置测试框架，**禁止**添加测试框架或编写测试
- **微前端**: 项目支持无界(wujie)微前端架构
```

#### 规则

1. **简洁明了**: 每条约束一行，使用列表格式
2. **明确具体**: 包含具体版本号、命令等
3. **重要提示**: 使用 **加粗** 强调禁止事项
4. **引用说明**: 在顶部说明这些是摘要，详细内容在自动加载的文档中

#### 常见约束

| 约束类型 | 示例 |
|---------|------|
| 包管理器 | `pnpm >= 10.0.0` |
| Node 版本 | `Node.js >= 24.0.0` |
| 提交检查 | `pnpm type-check && pnpm lint:eslint` |
| 测试框架 | `未配置 / Vitest / Jest` |
| 微前端 | `wujie / qiankun / 无` |
| UI 库 | `Arco Design / Ant Design / Element Plus` |
| 样式方案 | `UnoCSS / Tailwind / CSS Modules` |

### 3. 核心编码实践

#### 目的

提供编码规范的快速参考，帮助 AI 快速了解项目编码风格。

#### 结构

```markdown
## 🔑 核心编码实践

> 以下规范已通过 `@` 引用自动加载，此处仅作快速参考

- **事件处理函数**: 使用 `onXXX` 格式（如 `onSubmit`, `onSearch`, `onClick`）
- **方法定义**: 使用 `function` 关键字定义方法（不使用箭头函数）
- **注释规范**: 必须使用中文
- **响应式数据**: 使用 `$ref` 语法糖（如 `let count = $ref(0)`）
- **组件前缀**: 使用 `A` 前缀（如 `<AButton />`, `<AModal />`）
- **函数式组件**: Message、Modal、Notification 必须显示导入
- **文件命名**: 使用 kebab-case（如 `user-list.vue`）
- **变量命名**: 使用 camelCase（如 `const userName = 'John'`）
- **禁止事项**: 禁止使用 `any` 类型、尾随空格、省略文件末尾空行
```

#### 规则

1. **分类组织**: 按类型分组（命名、方法、注释、禁止事项等）
2. **示例丰富**: 提供具体示例（如 `onSubmit`, `user-list.vue`）
3. **对比清晰**: 使用 ✅/❌ 或文字说明正确/错误示例
4. **实用优先**: 只包含最常用的规范，详细内容在 .agents-context 中

#### 常见实践

| 实践类型 | 示例 |
|---------|------|
| 事件处理 | `onSubmit`, `onClick`, `handleChange` |
| 方法定义 | `function fetchData()` vs `const fetchData = ()` |
| 注释语言 | 中文 / 英文 |
| 响应式语法 | `$ref` / `ref()` / `useState` |
| 组件前缀 | `A` / `El` / 无前缀 |
| 文件命名 | kebab-case / camelCase / PascalCase |
| 变量命名 | camelCase / snake_case |
| 禁止事项 | `any`, `var`, 尾随空格等 |

### 4. 参考文档索引

#### 目的

提供 .agents-context 目录的导航，方便 AI 和用户查找详细文档。

#### 结构

```markdown
## 📚 参考文档索引

> 以下文档可通过 Read 工具手动加载

### 📦 项目概览

- [架构设计](.agents-context/01-project-overview/01.ref-architecture.md) - 应用架构和微前端设计
- [环境要求](.agents-context/01-project-overview/02.ref-environment.md) - Node.js 和包管理器版本

### ⌨️ 命令参考

- [开发命令](.agents-context/02-commands-reference/01.cmd-dev.md) - 开发服务器和预览
- [构建命令](.agents-context/02-commands-reference/02.cmd-build.md) - 构建和部署
- [代码质量](.agents-context/02-commands-reference/03.cmd-lint.md) - 类型检查和代码检查
- [其他命令](.agents-context/02-commands-reference/04.cmd-other.md) - 提交、API 更新等
- [环境变量](.agents-context/02-commands-reference/05.cmd-environment.md) - 环境变量配置

### 📝 编码规范（其他）

- [代码风格](.agents-context/03-coding-standards/01.std-code-style.md) - 格式化、注释、换行符
- [导入规范](.agents-context/03-coding-standards/02.std-imports.md) - 导入顺序和组织
- [TypeScript](.agents-context/03-coding-standards/03.std-typescript.md) - TypeScript 使用规范
- [UI 组件库](.agents-context/03-coding-standards/11.std-component-library.md) - Arco Design Vue 组件使用规范
- [状态管理](.agents-context/03-coding-standards/06.std-pinia.md) - Pinia 使用规范
- [HTTP 服务](.agents-context/03-coding-standards/07.std-http.md) - API 调用规范和约束
- [错误处理](.agents-context/03-coding-standards/08.std-error-handling.md) - 错误处理规范
- [样式规范](.agents-context/03-coding-standards/09.std-styling.md) - UnoCSS 使用规范
- [组合式函数](.agents-context/03-coding-standards/10.std-composables.md) - Composables 开发规范

### 🎨 开发模式

- [字典指南](.agents-context/04-development-patterns/08.dev-dict-guide.md) - 字典使用指南

### 🧪 测试指南

- [测试指南](.agents-context/05-testing-guide/README.md) - ⚠️ 当前无测试框架

### 🔄 工作流程

- [开发流程](.agents-context/06-workflows/01.flow-development.md) - 日常开发工作流
- [AI 代码生成](.agents-context/06-workflows/02.flow-code-generation.md) - AI 辅助开发的 lint 工作流
- [API 更新](.agents-context/06-workflows/03.flow-api-update.md) - 更新 HTTP 服务代码
- [提交流程](.agents-context/06-workflows/04.flow-commit.md) - Git 提交规范

### 📖 参考文档

- [组件库](.agents-context/07-reference/01.ref-component-library.md) - Arco Design Vue 使用指南
- [自动导入](.agents-context/07-reference/02.ref-auto-imports.md) - 自动导入配置说明
- [项目结构](.agents-context/07-reference/03.ref-project-structure.md) - 目录结构说明
- [Skills 引用](.agents-context/07-reference/05.ref-skills.md) - AI Skills 索引和使用指南
```

#### 规则

1. **分类清晰**: 使用 emoji + 标题分类
2. **简要说明**: 每个链接后提供简短描述
3. **相对路径**: 使用相对于项目根目录的路径
4. **重要提示**: 使用 ⚠️ 标记特殊情况（如无测试框架）

### 5. 常见任务

#### 目的

提供常见开发任务的快速开始指南。

#### 结构

```markdown
## 💡 常见任务

### 使用 Skills

参考：[Skills 引用](.agents-context/07-reference/05.ref-skills.md)

### 开发指南

- [创建新页面](.agents-context/04-development-patterns/01.dev-page-creation.md)
- [创建新组件](.agents-context/04-development-patterns/02.dev-component-patterns.md)
- [创建新 Hook](.agents-context/03-coding-standards/10.std-composables.md)
- [创建新 Service](.agents-context/03-coding-standards/07.std-http.md)
- [集成 API](.agents-context/04-development-patterns/04.dev-api-integration.md)
```

#### 规则

1. **任务分类**: 按类型分组（Skills、开发指南等）
2. **链接文档**: 指向详细的开发模式文档
3. **常用优先**: 只列出最常用的任务
4. **简洁明了**: 不需要详细说明，直接提供链接

### 6. 最后更新时间

#### 目的

记录文档最后更新时间，方便追踪版本。

#### 格式

```markdown
---

**最后更新**: YYYY-MM-DD (更新说明)
```

#### 示例

```markdown
---

**最后更新**: 2026-03-09 (初始创建)
```

```markdown
---

**最后更新**: 2026-03-06 (重构为自动加载 + 索引导航文档)
```

## 最佳实践

### 1. 渐进式披露

- **AGENTS.md**: 只包含摘要和索引
- **自动加载文档**: 包含详细规范
- **按需加载文档**: 包含特定场景指南

### 2. 避免重复

- **不要在 AGENTS.md 中重复详细内容**
- 使用摘要 + 引用的方式
- 详细的代码示例和说明放在 .agents-context 中

### 3. 保持简洁

- **AGENTS.md 应该控制在 150 行以内**
- 使用列表而非段落
- 每条规则一行

### 4. 清晰的导航

- 使用 emoji 图标增强可读性
- 使用相对路径链接
- 提供简要说明

### 5. 特殊情况标记

- 使用 ⚠️ 标记重要提示
- 使用 **加粗** 强调禁止事项
- 明确说明项目的特殊配置

## 模板变量

在生成 AGENTS.md 时，可以使用以下变量：

| 变量 | 说明 | 示例 |
|-----|------|------|
| `{PROJECT_NAME}` | 项目名称 | `my-project` |
| `{PACKAGE_MANAGER}` | 包管理器 | `pnpm` |
| `{PACKAGE_MANAGER_VERSION}` | 包管理器版本 | `>= 10.0.0` |
| `{NODE_VERSION}` | Node 版本要求 | `>= 24.0.0` |
| `{FRAMEWORK}` | 框架名称 | `Vue 3` |
| `{FRAMEWORK_VERSION}` | 框架版本 | `3.5.29` |
| `{BUILD_TOOL}` | 构建工具 | `Vite` |
| `{UI_LIBRARY}` | UI 组件库 | `Arco Design Vue` |
| `{CSS_FRAMEWORK}` | CSS 框架 | `UnoCSS` |
| `{TEST_FRAMEWORK}` | 测试框架 | `Vitest` 或 `未配置` |
| `{DATE}` | 当前日期 | `2026-03-09` |

## 验证清单

生成 AGENTS.md 后，应检查：

- [ ] 包含所有必需部分（文件加载规则、核心约束、核心实践、文档索引）
- [ ] 所有 `@` 引用的路径正确
- [ ] 所有链接可以访问
- [ ] 没有重复内容
- [ ] 格式正确（标题层级、列表格式）
- [ ] 包含最后更新时间
- [ ] 文件长度合理（< 150 行）

## 示例模板

### 基础模板

见 [assets/agents-md-template/base.md](../assets/agents-md-template/base.md)

### Vue 3 模板

见 [assets/agents-md-template/vue3.md](../assets/agents-md-template/vue3.md)

### React 模板

见 [assets/agents-md-template/react.md](../assets/agents-md-template/react.md)
