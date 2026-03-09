---
name: agents-context-generator
description: 为软件项目自动创建 AI 友好的开发文档系统，生成 AGENTS.md 入口文档和 .agents-context 详细文档目录。使用场景：(1) 初始化新项目的 AI 开发文档，(2) 为现有项目补充结构化文档，(3) 生成项目编码规范、开发模式、工作流程等文档，(4) 分析项目结构和技术栈并生成对应文档。支持 Vue、React、Node.js 等多种项目类型。触发关键词：AGENTS.md、.agents-context、项目文档、AI 文档、项目上下文、开发规范、编码标准。
---

# Agents Context Generator

自动为软件项目创建结构化的 AI 开发文档系统，使 AI 能够更好地理解项目并提供精准的辅助。

## 核心功能

- **项目分析**: 自动检测项目类型、技术栈、依赖关系和架构模式
- **文档生成**: 创建标准化的 AGENTS.md 和 .agents-context 文档目录
- **智能填充**: 根据项目特征生成针对性内容
- **增量更新**: 支持项目演进时的文档更新（规划中）

## 工作流程

### 1. 分析项目 (analyze-project.py)

**输入**: 项目根目录路径  
**输出**: 项目分析报告 (JSON)

**分析维度**:
- **项目类型**: 识别项目类型（前端/后端/全栈/库等）
- **技术栈**: 检测框架、构建工具、语言、UI 库等
- **目录结构**: 分析标准目录和自定义目录
- **代码模式**: 识别命名规范、架构模式、测试框架
- **项目特征**: 提取特殊配置和功能（微前端、自动导入等）

**执行**:
```bash
python scripts/analyze-project.py /path/to/project
```

### 2. 生成 AGENTS.md (generate-agents-md.py)

**输入**: 
- 项目分析报告
- 用户偏好（语言、风格）

**输出**: AGENTS.md 文件

**生成内容**:
- 📂 文件加载规则（自动加载 + 按需加载）
- ⚠️ 核心约束摘要（包管理器、Node 版本、提交检查等）
- 🔑 核心编码实践（命名、注释、禁止事项等）
- 📚 参考文档索引（链接到 .agents-context 各文档）
- 💡 常见任务（使用 Skills、开发指南）

**执行**:
```bash
python scripts/generate-agents-md.py /path/to/project [--lang zh|en]
```

### 3. 生成 .agents-context (generate-context-dir.py)

**输入**:
- 项目分析报告
- AGENTS.md 内容

**输出**: .agents-context 目录及文档文件

**目录结构**:
```
.agents-context/
├── 01-project-overview/       # 项目概览
│   ├── 01.ref-architecture.md
│   ├── 02.ref-environment.md
│   └── README.md
├── 02-commands-reference/     # 命令参考
│   ├── 01.cmd-dev.md
│   ├── 02.cmd-build.md
│   ├── 03.cmd-lint.md
│   ├── 04.cmd-other.md
│   ├── 05.cmd-environment.md
│   └── README.md
├── 03-coding-standards/       # 编码规范
│   ├── 01.std-code-style.md
│   ├── 02.std-imports.md
│   ├── 03.std-typescript.md
│   ├── 04.std-naming.md
│   ├── {框架特定规范}
│   └── README.md
├── 04-development-patterns/   # 开发模式
│   ├── 01.dev-page-creation.md
│   ├── 02.dev-component-patterns.md
│   ├── {框架特定模式}
│   └── README.md
├── 05-testing-guide/          # 测试指南
│   └── README.md
├── 06-workflows/              # 工作流程
│   ├── 01.flow-development.md
│   ├── 02.flow-code-generation.md
│   ├── 03.flow-api-update.md
│   ├── 04.flow-commit.md
│   └── README.md
└── 07-reference/              # 参考文档
    ├── 01.ref-component-library.md
    ├── 02.ref-auto-imports.md
    ├── 03.ref-project-structure.md
    ├── 04.ref-constraints.md
    ├── 05.ref-skills.md
    └── README.md
```

**执行**:
```bash
python scripts/generate-context-dir.py /path/to/project
```

### 4. 完整流程（一键生成）

**推荐方式**: 让 AI 自动执行完整流程

1. AI 调用 `analyze-project.py` 分析项目
2. AI 调用 `generate-agents-md.py` 生成入口文档
3. AI 调用 `generate-context-dir.py` 生成详细文档
4. AI 验证生成的文档

## 使用方式

### 场景 1: 新项目初始化

用户: "帮我为这个项目创建 AI 开发文档"

AI 执行:
1. 分析项目结构
2. 检测技术栈
3. 生成 AGENTS.md 和 .agents-context
4. 提供文档概览

### 场景 2: 现有项目补充文档

用户: "这个项目缺少开发文档，帮我补充"

AI 执行:
1. 检测现有文档
2. 分析项目特征
3. 生成缺失的文档
4. 整合现有内容

### 场景 3: 特定文档生成

用户: "生成 Vue 组件开发规范文档"

AI 执行:
1. 分析项目 Vue 配置
2. 读取项目代码示例
3. 生成针对性规范文档
4. 保存到 .agents-context/03-coding-standards/

## 支持的项目类型

### 当前支持 (MVP)
- ✅ **通用前端项目** - 支持 Vue、React 等前端框架
- ✅ **Vue 3 + Vite** - 完整支持 Vue 3 生态
- ✅ **React + Vite** - 完整支持 React 生态
- ✅ **Nuxt** - 完整支持 Nuxt 3 全栈框架
- ✅ **NestJS** - 完整支持 NestJS 后端框架
- ✅ **uni-app** - 完整支持 uni-app 跨平台框架

### 规划支持
- ⏳ Node.js 后端项目（非 NestJS）
- ⏳ 全栈项目（其他框架）
- ⏳ 移动端项目（React Native、Flutter）
- ⏳ 库/框架项目

## 参考资源

### 模板和指南
- **[.agents-context 结构指南](references/context-structure-guide.md)** - 详细说明文档目录组织
- **[AGENTS.md 模板规范](references/agents-md-template.md)** - AGENTS.md 文件格式和内容规范
- **[项目模板](references/project-templates/)** - 不同项目类型的文档模板

### 模板资源
- **[AGENTS.md 模板](assets/agents-md-template/)** - 基础模板和框架特定模板
- **[.agents-context 模板](assets/context-templates/)** - 标准文档目录模板

## 最佳实践

### 文档编写原则

1. **渐进式披露**: AGENTS.md 只包含核心信息，详细内容在 .agents-context 中
2. **按需加载**: 使用 `@` 引用标记自动加载和按需加载规则
3. **保持简洁**: 文档应该精炼，避免冗余
4. **实用优先**: 提供可操作的建议，而非理论描述

### 文档组织原则

1. **分类清晰**: 按照功能分类（概览、命令、规范、模式、流程、参考）
2. **编号有序**: 使用数字前缀保证文档顺序
3. **索引完善**: 每个目录包含 README.md 作为索引
4. **交叉引用**: 文档间使用相对路径相互引用

## 输出语言

- **默认**: 中文（与参考项目保持一致）
- **可选**: 英文（通过 `--lang en` 参数）
- **自动**: 根据项目代码注释和 README 自动判断（规划中）

## 示例输出

### AGENTS.md 示例片段

```markdown
# Agent Coding Guidelines

## 📂 文件加载规则

遇到 `@` 引用时，**必须**使用 Read 工具按以下规则加载：

### 自动加载规则（强制性）

以下文件在**任何任务开始前**必须自动加载：

@.agents-context/07-reference/04.ref-constraints.md
@.agents-context/03-coding-standards/04.std-naming.md

### 按需加载规则（场景触发）

**表单开发**：
@.agents-context/04-development-patterns/05.dev-form-patterns.md

## ⚠️ 核心约束摘要

- **包管理器**: 必须使用 pnpm >= 10.0.0
- **Node 版本**: 需要 Node.js >= 24.0.0
- **提交前检查**: 必须运行 `pnpm type-check` 和 `pnpm lint:eslint`
```

## 故障排除

### 常见问题

**Q: 生成的文档不准确？**  
A: 检查项目结构是否标准，确保 package.json、配置文件完整

**Q: 缺少某些文档？**  
A: 脚本会根据项目特征选择性生成，如需补充可手动运行特定生成脚本

**Q: 如何自定义文档内容？**  
A: 生成后可直接编辑文档，更新时会保留用户修改

## 下一步

- **MVP**: 核心分析 + 基础文档生成
- **V1.1**: 增量更新 + 文档验证
- **V1.2**: 更多项目类型支持
- **V2.0**: 可视化配置 + CI/CD 集成
