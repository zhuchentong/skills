# 通用前端项目模板

本文档提供通用前端项目的文档生成指南，适用于 Vue、React、Angular 等前端框架。

## 项目特征识别

### 关键文件

| 文件 | 说明 | 检测内容 |
|------|------|----------|
| `package.json` | 项目配置 | 依赖、脚本、引擎要求 |
| `vite.config.*` | Vite 配置 | 构建工具、插件配置 |
| `webpack.config.*` | Webpack 配置 | 构建工具、模块打包 |
| `tsconfig.json` | TypeScript 配置 | TypeScript 配置 |
| `.eslintrc.*` | ESLint 配置 | 代码检查规则 |
| `.prettierrc.*` | Prettier 配置 | 代码格式化规则 |
| `src/` | 源码目录 | 目录结构、代码组织 |

### 框架检测

**Vue 项目**:
- `vue` 依赖
- `vue.config.js` 或 `vite.config.*` 中包含 Vue 插件
- `.vue` 文件

**React 项目**:
- `react` 依赖
- `react-scripts` 或 `vite-plugin-react`
- `.jsx`, `.tsx` 文件

**Angular 项目**:
- `@angular/core` 依赖
- `angular.json` 配置
- `.component.ts` 文件

## AGENTS.md 模板

### 文件加载规则

```markdown
## 📂 文件加载规则

遇到 `@` 引用时，**必须**使用 Read 工具按以下规则加载：

### 自动加载规则（强制性）

以下文件在**任何任务开始前**必须自动加载：

@.agents-context/07-reference/04.ref-constraints.md
@.agents-context/03-coding-standards/04.std-naming.md
@.agents-context/03-coding-standards/01.std-code-style.md

### 按需加载规则（场景触发）

**API 集成**：
@.agents-context/04-development-patterns/04.dev-api-integration.md

**创建页面**：
@.agents-context/04-development-patterns/01.dev-page-creation.md

**创建组件**：
@.agents-context/04-development-patterns/02.dev-component-patterns.md

**状态管理**：
@.agents-context/04-development-patterns/03.dev-state-management.md
```

### 核心约束

根据项目配置填充：

```markdown
## ⚠️ 核心约束摘要

> 以下内容已通过 `@` 引用自动加载，此处仅作快速参考

- **包管理器**: {检测包管理器} {版本要求}
- **Node 版本**: 需要 Node.js {版本要求}
- **提交前检查**: 必须运行 `{命令}`
- **测试框架**: {测试框架或未配置}
- **构建工具**: {构建工具名称}
```

### 核心编码实践

```markdown
## 🔑 核心编码实践

> 以下规范已通过 `@` 引用自动加载，此处仅作快速参考

- **文件命名**: 使用 {命名规范}
- **变量命名**: 使用 camelCase
- **注释规范**: {语言}
- **组件命名**: {命名规范}
- **禁止事项**: 禁止使用 `any` 类型、尾随空格
```

## .agents-context 结构

### 01-project-overview/

#### 01.ref-architecture.md

```markdown
# 架构设计

## 技术栈

- **框架**: {框架名称} {版本}
- **构建工具**: {构建工具} {版本}
- **语言**: TypeScript / JavaScript
- **包管理器**: {包管理器}

## 架构层次

{根据项目类型提供架构图}

## 目录结构

{列出主要目录及其用途}
```

#### 02.ref-environment.md

```markdown
# 环境要求

## 必需软件

- **Node.js**: {版本要求}
- **包管理器**: {包管理器} {版本要求}
- **IDE**: 推荐 VSCode

## 安装依赖

\`\`\`bash
{包管理器} install
\`\`\`

## 启动开发

\`\`\`bash
{包管理器} dev
\`\`\`
```

### 02-commands-reference/

#### 01.cmd-dev.md

```markdown
# 开发命令

## 启动开发服务器

\`\`\`bash
{包管理器} dev
\`\`\`

## 参数说明

{列出可用的 CLI 参数}

## 开发工具

{列出开发相关的工具和插件}
```

#### 02.cmd-build.md

```markdown
# 构建命令

## 生产构建

\`\`\`bash
{包管理器} build
\`\`\`

## 构建产物

- 输出目录: `dist/`
- 静态资源: `dist/assets/`

## 构建优化

{列出构建优化配置}
```

#### 03.cmd-lint.md

```markdown
# 代码质量

## 类型检查

\`\`\`bash
{包管理器} type-check
\`\`\`

## 代码检查

\`\`\`bash
{包管理器} lint
\`\`\`

## 自动修复

\`\`\`bash
{包管理器} lint:fix
\`\`\`
```

### 03-coding-standards/

#### 01.std-code-style.md

```markdown
# 代码风格

## 格式化

- 使用 Prettier 进行代码格式化
- 配置文件: `.prettierrc`

## 注释

- 必须使用 {语言} 注释
- 函数和类必须有文档注释

## 换行符

- 使用 LF (Unix 风格)
- 禁止 CRLF (Windows 风格)
```

#### 02.std-imports.md

```markdown
# 导入规范

## 导入顺序

1. 外部依赖
2. 内部模块
3. 类型导入
4. 样式文件

## 示例

\`\`\`typescript
// 1. 外部依赖
import { ref } from 'vue'
import { useRouter } from 'vue-router'

// 2. 内部模块
import { useUserStore } from '@/store/user'
import { formatDate } from '@/utils/date'

// 3. 类型导入
import type { User } from '@/types'

// 4. 样式文件
import './style.css'
\`\`\`
```

#### 04.std-naming.md

```markdown
# 命名约定

## 文件命名

使用 kebab-case:

- `user-list.vue`
- `date-formatter.ts`
- `auth.guard.ts`

## 变量命名

使用 camelCase:

- `const userName = 'John'`
- `const isLoading = false`

## 组件命名

使用 PascalCase:

- `UserList`
- `DatePicker`

## 常量命名

使用 UPPER_SNAKE_CASE:

- `const API_BASE_URL = 'https://api.example.com'`
```

### 04-development-patterns/

#### 01.dev-page-creation.md

```markdown
# 页面创建

## 基本结构

{提供页面组件的基本结构示例}

## 最佳实践

{列出页面开发的最佳实践}

## 相关文档

- [组件开发模式](./02.dev-component-patterns.md)
- [状态管理模式](./03.dev-state-management.md)
```

#### 02.dev-component-patterns.md

```markdown
# 组件开发模式

## 组件分类

- **页面组件**: 路由级组件
- **业务组件**: 可复用的业务逻辑组件
- **基础组件**: 通用的 UI 组件

## 组件结构

{提供组件的基本结构示例}

## 最佳实践

{列出组件开发的最佳实践}
```

#### 04.dev-api-integration.md

```markdown
# API 集成

## API 调用

{说明如何进行 API 调用}

## 错误处理

{说明错误处理方式}

## 最佳实践

{列出 API 集成的最佳实践}
```

### 05-testing-guide/

#### README.md

```markdown
# 测试指南

{如果有测试框架，说明测试配置和策略}

{如果没有测试框架}

⚠️ **当前项目未配置测试框架**

## 注意事项

- **禁止**添加测试框架或编写测试
- 如需添加测试，请先与团队讨论并更新本文档
```

### 06-workflows/

#### 01.flow-development.md

```markdown
# 开发流程

## 1. 创建分支

\`\`\`bash
git checkout -b feature/my-feature
\`\`\`

## 2. 开发

\`\`\`bash
{包管理器} dev
\`\`\`

## 3. 检查

\`\`\`bash
{包管理器} type-check
{包管理器} lint
\`\`\`

## 4. 提交

{提交流程}
```

#### 04.flow-commit.md

```markdown
# 提交流程

## 提交前检查

1. 运行类型检查
2. 运行代码检查
3. 确保没有 console.log 等调试代码

## 提交信息格式

{说明提交信息格式}

## 示例

\`\`\`
feat: 添加用户列表页面

- 实现用户列表展示
- 添加搜索功能
- 添加分页功能
\`\`\`
```

### 07-reference/

#### 04.ref-constraints.md

```markdown
# 重要约束

> 本文档是项目中所有重要约束的**唯一权威来源**

## 1. 包管理器

**必须使用 {包管理器} {版本要求}**

## 2. Node 版本

**需要 Node.js {版本要求}**

## 3. 提交前检查

**必须运行以下命令**：

\`\`\`bash
{检查命令}
\`\`\`

## 4. 测试

{如果有测试框架，说明测试要求}

{如果没有测试框架}

当前项目未配置测试框架，**禁止**添加测试框架或编写测试
```

## 框架特定配置

### Vue 项目

在 `03-coding-standards/` 添加：
- `05.std-vue.md` - Vue 组件规范
- `06.std-pinia.md` - Pinia 状态管理规范
- `10.std-composables.md` - Composables 开发规范

### React 项目

在 `03-coding-standards/` 添加：
- `05.std-react.md` - React 组件规范
- `06.std-redux.md` - Redux/Zustand 状态管理规范
- `10.std-hooks.md` - Hooks 开发规范

### TypeScript 项目

在 `03-coding-standards/` 添加：
- `03.std-typescript.md` - TypeScript 使用规范

## 生成检查清单

生成文档后，确保：

- [ ] 所有文件路径正确
- [ ] 所有命令可以执行
- [ ] 所有配置与项目一致
- [ ] 没有占位符变量（如 `{变量}`）
- [ ] README.md 文件存在且内容完整
- [ ] 文档间的引用有效

## 下一步

- 实现 `analyze-project.py` 脚本自动识别项目类型
- 实现 `generate-agents-md.py` 脚本生成 AGENTS.md
- 实现 `generate-context-dir.py` 脚本生成 .agents-context 目录
