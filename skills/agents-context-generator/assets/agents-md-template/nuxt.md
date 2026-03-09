# Agent Coding Guidelines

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

**API 开发**：
@.agents-context/04-development-patterns/04.dev-api-integration.md

**创建页面**：
@.agents-context/04-development-patterns/01.dev-page-creation.md

**创建组件**：
@.agents-context/04-development-patterns/02.dev-component-patterns.md

**状态管理**：
@.agents-context/04-development-patterns/03.dev-state-management.md

**Composables 开发**：
@.agents-context/04-development-patterns/09.dev-composables.md

**插件开发**：
@.agents-context/04-development-patterns/10.dev-plugins.md

**中间件开发**：
@.agents-context/04-development-patterns/11.dev-middleware.md

## ⚠️ 核心约束摘要

> 以下内容已通过 `@` 引用自动加载，此处仅作快速参考

- **包管理器**: 必须使用 {PACKAGE_MANAGER} {PACKAGE_MANAGER_VERSION}
- **Node 版本**: 需要 Node.js {NODE_VERSION}
- **Nuxt 版本**: {NUXT_VERSION}
- **Vue 版本**: {VUE_VERSION}
- **提交前检查**: 必须运行 `{LINT_COMMAND}`
- **测试框架**: {TEST_FRAMEWORK_STATUS}
- **渲染模式**: {RENDER_MODE}
- **UI 组件库**: {UI_LIBRARY}

## 🔑 核心编码实践

> 以下规范已通过 `@` 引用自动加载，此处仅作快速参考

- **事件处理函数**: 使用 `onXXX` 格式（如 `onSubmit`, `onClick`）
- **方法定义**: 使用 `function` 关键字定义方法（不使用箭头函数）
- **注释规范**: 必须使用中文
- **响应式数据**: 使用 `ref()` 或 `reactive()`
- **Composables**: 使用 `use` 前缀（如 `useFetch`, `useState`, `useRouter`）
- **文件命名**: 使用 kebab-case（如 `user-list.vue`）
- **变量命名**: 使用 camelCase（如 `const userName = 'John'`）
- **组件命名**: 使用 PascalCase（如 `UserList`）
- **组件前缀**: {COMPONENT_PREFIX}（如 `<{COMPONENT_PREFIX}Button />`）
- **禁止事项**: 禁止使用 `any` 类型、尾随空格、省略文件末尾空行

## 📚 参考文档索引

> 以下文档可通过 Read 工具手动加载

### 📦 项目概览

- [架构设计](.agents-context/01-project-overview/01.ref-architecture.md) - 应用架构和 Nuxt 特性
- [环境要求](.agents-context/01-project-overview/02.ref-environment.md) - Node.js 和包管理器版本

### ⌨️ 命令参考

- [开发命令](.agents-context/02-commands-reference/01.cmd-dev.md) - 开发服务器和预览
- [构建命令](.agents-context/02-commands-reference/02.cmd-build.md) - 构建和部署
- [代码质量](.agents-context/02-commands-reference/03.cmd-lint.md) - 类型检查和代码检查
- [其他命令](.agents-context/02-commands-reference/04.cmd-other.md) - 其他常用命令
- [环境变量](.agents-context/02-commands-reference/05.cmd-environment.md) - 环境变量配置

### 📝 编码规范

- [代码风格](.agents-context/03-coding-standards/01.std-code-style.md) - 格式化、注释、换行符
- [导入规范](.agents-context/03-coding-standards/02.std-imports.md) - 导入顺序和组织
- [TypeScript](.agents-context/03-coding-standards/03.std-typescript.md) - TypeScript 使用规范
- [命名约定](.agents-context/03-coding-standards/04.std-naming.md) - 文件和变量命名规范
- [Vue 组件规范](.agents-context/03-coding-standards/05.std-vue.md) - Vue 组件开发规范
- [UI 组件库](.agents-context/03-coding-standards/11.std-component-library.md) - {UI_LIBRARY_NAME} 组件使用规范

### 🎨 开发模式

- [页面创建](.agents-context/04-development-patterns/01.dev-page-creation.md) - 创建新页面和路由
- [组件开发](.agents-context/04-development-patterns/02.dev-component-patterns.md) - 组件开发模式
- [状态管理](.agents-context/04-development-patterns/03.dev-state-management.md) - 状态管理模式
- [API 集成](.agents-context/04-development-patterns/04.dev-api-integration.md) - API 调用模式
- [Composables 开发](.agents-context/04-development-patterns/09.dev-composables.md) - Composables 开发模式
- [插件开发](.agents-context/04-development-patterns/10.dev-plugins.md) - Nuxt 插件开发
- [中间件开发](.agents-context/04-development-patterns/11.dev-middleware.md) - 路由和服务端中间件

### 🧪 测试指南

- [测试指南](.agents-context/05-testing-guide/README.md) - 测试策略和最佳实践

### 🔄 工作流程

- [开发流程](.agents-context/06-workflows/01.flow-development.md) - 日常开发工作流
- [AI 代码生成](.agents-context/06-workflows/02.flow-code-generation.md) - AI 辅助开发的 lint 工作流
- [提交流程](.agents-context/06-workflows/04.flow-commit.md) - Git 提交规范

### 📖 参考文档

- [组件库](.agents-context/07-reference/01.ref-component-library.md) - {UI_LIBRARY_NAME} 使用指南
- [自动导入](.agents-context/07-reference/02.ref-auto-imports.md) - Nuxt 自动导入配置
- [项目结构](.agents-context/07-reference/03.ref-project-structure.md) - 目录结构说明
- [重要约束](.agents-context/07-reference/04.ref-constraints.md) - 强制性约束（已自动加载）

## 💡 常见任务

### 开发指南

- [创建新页面](.agents-context/04-development-patterns/01.dev-page-creation.md)
- [创建新组件](.agents-context/04-development-patterns/02.dev-component-patterns.md)
- [创建 Composable](.agents-context/04-development-patterns/09.dev-composables.md)
- [创建插件](.agents-context/04-development-patterns/10.dev-plugins.md)
- [创建中间件](.agents-context/04-development-patterns/11.dev-middleware.md)
- [集成 API](.agents-context/04-development-patterns/04.dev-api-integration.md)

## 🚀 Nuxt 特性

### 自动导入

Nuxt 3 自动导入以下内容，**无需手动 import**：

- **Vue 3 Composition API**: `ref`, `reactive`, `computed`, `watch`, `onMounted` 等
- **Nuxt Composables**: `useRouter`, `useRoute`, `useState`, `useFetch`, `useHead` 等
- **组件**: `components/` 目录中的所有组件
- **Composables**: `composables/` 目录中的所有组合式函数
- **工具函数**: `utils/` 目录中的所有工具函数

### SSR 注意事项

- 使用 `ClientOnly` 组件包裹仅客户端代码
- 服务端代码使用 `process.server` 判断
- 数据获取使用 `useFetch` 或 `useAsyncData`
- 避免在服务端使用 `window`、`document` 等浏览器 API

---

**最后更新**: {DATE}
