#!/usr/bin/env python3
"""
AGENTS.md 生成脚本
根据项目分析报告生成 AGENTS.md 文件
"""

import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Optional


class AgentsMdGenerator:
    """AGENTS.md 生成器"""

    def __init__(self, analysis_result: Dict[str, Any], language: str = "zh"):
        self.analysis = analysis_result
        self.language = language
        self.project_path = Path(analysis_result.get("projectPath", "."))

    def generate(self) -> str:
        """生成 AGENTS.md 内容"""
        template = self._get_template()
        content = self._fill_template(template)
        return content

    def _get_template(self) -> str:
        """获取模板"""
        # 根据项目类型选择模板
        project_type = self.analysis.get("projectType", "unknown")
        framework = self.analysis.get("framework")

        # Nuxt 优先检测
        if framework == "nuxt":
            return self._get_nuxt_template()
        # Next.js 优先检测
        elif framework == "next":
            return self._get_next_template()
        # 通用前端项目
        elif project_type == "frontend" or framework in [
            "vue",
            "react",
            "angular",
            "svelte",
        ]:
            return self._get_frontend_template()
        else:
            return self._get_base_template()

    def _get_base_template(self) -> str:
        """获取基础模板"""
        return """# Agent Coding Guidelines

## 📂 文件加载规则

遇到 `@` 引用时，**必须**使用 Read 工具按以下规则加载：

### 自动加载规则（强制性）

以下文件在**任何任务开始前**必须自动加载，因为它们包含强制性约束：

@.agents-context/07-reference/04.ref-constraints.md
@.agents-context/03-coding-standards/04.std-naming.md
@.agents-context/03-coding-standards/01.std-code-style.md

### 按需加载规则（场景触发）

以下文件**仅在相关任务时**加载：

**API 集成**：
@.agents-context/04-development-patterns/04.dev-api-integration.md

**创建页面**：
@.agents-context/04-development-patterns/01.dev-page-creation.md

**创建组件**：
@.agents-context/04-development-patterns/02.dev-component-patterns.md

**状态管理**：
@.agents-context/04-development-patterns/03.dev-state-management.md

## ⚠️ 核心约束摘要

> 以下内容已通过 `@` 引用自动加载，此处仅作快速参考

{CONSTRAINTS}

## 🔑 核心编码实践

> 以下规范已通过 `@` 引用自动加载，此处仅作快速参考

- **文件命名**: 使用 kebab-case（如 `user-list.ts`）
- **变量命名**: 使用 camelCase（如 `const userName = 'John'`）
- **注释规范**: 必须使用中文
- **禁止事项**: 禁止使用 `any` 类型、尾随空格、省略文件末尾空行

## 📚 参考文档索引

> 以下文档可通过 Read 工具手动加载

### 📦 项目概览

- [架构设计](.agents-context/01-project-overview/01.ref-architecture.md) - 应用架构和技术栈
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
- [命名约定](.agents-context/03-coding-standards/04.std-naming.md) - 文件和变量命名规范

### 🎨 开发模式

- [页面创建](.agents-context/04-development-patterns/01.dev-page-creation.md) - 创建新页面
- [组件开发](.agents-context/04-development-patterns/02.dev-component-patterns.md) - 组件开发模式
- [状态管理](.agents-context/04-development-patterns/03.dev-state-management.md) - 状态管理模式
- [API 集成](.agents-context/04-development-patterns/04.dev-api-integration.md) - API 调用模式

### 🧪 测试指南

- [测试指南](.agents-context/05-testing-guide/README.md) - 测试策略和最佳实践

### 🔄 工作流程

- [开发流程](.agents-context/06-workflows/01.flow-development.md) - 日常开发工作流
- [提交流程](.agents-context/06-workflows/04.flow-commit.md) - Git 提交规范

### 📖 参考文档

- [项目结构](.agents-context/07-reference/03.ref-project-structure.md) - 目录结构说明
- [重要约束](.agents-context/07-reference/04.ref-constraints.md) - 强制性约束（已自动加载）

## 💡 常见任务

### 开发指南

- [创建新页面](.agents-context/04-development-patterns/01.dev-page-creation.md)
- [创建新组件](.agents-context/04-development-patterns/02.dev-component-patterns.md)
- [集成 API](.agents-context/04-development-patterns/04.dev-api-integration.md)

---

**最后更新**: {DATE}
"""

    def _get_frontend_template(self) -> str:
        """获取前端模板"""
        return """# Agent Coding Guidelines

## 📂 文件加载规则

遇到 `@` 引用时，**必须**使用 Read 工具按以下规则加载：

### 自动加载规则（强制性）

以下文件在**任何任务开始前**必须自动加载，因为它们包含强制性约束：

@.agents-context/07-reference/04.ref-constraints.md
@.agents-context/03-coding-standards/04.std-naming.md
@.agents-context/03-coding-standards/01.std-code-style.md

### 按需加载规则（场景触发）

以下文件**仅在相关任务时**加载：

**表单开发**：
@.agents-context/04-development-patterns/05.dev-form-patterns.md

**API 集成**：
@.agents-context/04-development-patterns/04.dev-api-integration.md

**创建页面**：
@.agents-context/04-development-patterns/01.dev-page-creation.md

**创建组件**：
@.agents-context/04-development-patterns/02.dev-component-patterns.md

**状态管理**：
@.agents-context/04-development-patterns/03.dev-state-management.md

## ⚠️ 核心约束摘要

> 以下内容已通过 `@` 引用自动加载，此处仅作快速参考

{CONSTRAINTS}

## 🔑 核心编码实践

> 以下规范已通过 `@` 引用自动加载，此处仅作快速参考

- **事件处理函数**: 使用 `onXXX` 格式（如 `onSubmit`, `onClick`）
- **方法定义**: 使用 `function` 关键字定义方法（不使用箭头函数）
- **注释规范**: 必须使用中文
- **文件命名**: 使用 kebab-case（如 `{FILE_EXAMPLE}`）
- **变量命名**: 使用 camelCase（如 `const userName = 'John'`）
- **组件命名**: 使用 PascalCase（如 `UserList`）
{COMPONENT_PREFIX}
- **禁止事项**: 禁止使用 `any` 类型、尾随空格、省略文件末尾空行

## 📚 参考文档索引

> 以下文档可通过 Read 工具手动加载

### 📦 项目概览

- [架构设计](.agents-context/01-project-overview/01.ref-architecture.md) - 应用架构和技术栈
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
{UI_LIBRARY_DOC}

### 🎨 开发模式

- [页面创建](.agents-context/04-development-patterns/01.dev-page-creation.md) - 创建新页面
- [组件开发](.agents-context/04-development-patterns/02.dev-component-patterns.md) - 组件开发模式
- [状态管理](.agents-context/04-development-patterns/03.dev-state-management.md) - 状态管理模式
- [API 集成](.agents-context/04-development-patterns/04.dev-api-integration.md) - API 调用模式
- [表单开发](.agents-context/04-development-patterns/05.dev-form-patterns.md) - 表单开发模式

### 🧪 测试指南

- [测试指南](.agents-context/05-testing-guide/README.md) - 测试策略和最佳实践

### 🔄 工作流程

- [开发流程](.agents-context/06-workflows/01.flow-development.md) - 日常开发工作流
- [AI 代码生成](.agents-context/06-workflows/02.flow-code-generation.md) - AI 辅助开发的 lint 工作流
- [提交流程](.agents-context/06-workflows/04.flow-commit.md) - Git 提交规范

### 📖 参考文档

- [组件库](.agents-context/07-reference/01.ref-component-library.md) - {UI_LIBRARY_NAME} 使用指南
- [自动导入](.agents-context/07-reference/02.ref-auto-imports.md) - 自动导入配置说明
- [项目结构](.agents-context/07-reference/03.ref-project-structure.md) - 目录结构说明
- [重要约束](.agents-context/07-reference/04.ref-constraints.md) - 强制性约束（已自动加载）

## 💡 常见任务

### 开发指南

- [创建新页面](.agents-context/04-development-patterns/01.dev-page-creation.md)
- [创建新组件](.agents-context/04-development-patterns/02.dev-component-patterns.md)
- [集成 API](.agents-context/04-development-patterns/04.dev-api-integration.md)
- [开发表单](.agents-context/04-development-patterns/05.dev-form-patterns.md)

---

**最后更新**: {DATE}
"""

    def _fill_template(self, template: str) -> str:
        """填充模板"""
        # 填充约束
        constraints = self._generate_constraints()
        template = template.replace("{CONSTRAINTS}", constraints)

        # 填充日期
        template = template.replace("{DATE}", datetime.now().strftime("%Y-%m-%d"))

        # 填充文件示例
        framework = self.analysis.get("framework")
        file_example = (
            "user-list.vue"
            if framework == "vue"
            else "user-list.tsx"
            if framework == "react"
            else "user-list.ts"
        )
        template = template.replace("{FILE_EXAMPLE}", file_example)

        # 填充组件前缀
        ui_library = self.analysis.get("uiLibrary")
        if ui_library:
            if "arco" in ui_library.lower():
                prefix = "- **组件前缀**: 使用 `A` 前缀（如 `<AButton />`）"
            elif "element" in ui_library.lower():
                prefix = "- **组件前缀**: 使用 `El` 前缀（如 `<ElButton />`）"
            elif "ant" in ui_library.lower():
                prefix = "- **组件前缀**: 使用 `A` 前缀（如 `<AButton />`）"
            else:
                prefix = ""
            template = template.replace("{COMPONENT_PREFIX}", prefix)
        else:
            template = template.replace("{COMPONENT_PREFIX}", "")

        # 填充 UI 库文档
        if ui_library:
            ui_doc = f"- [UI 组件库](.agents-context/03-coding-standards/11.std-component-library.md) - {self._get_ui_library_name()} 组件使用规范"
            template = template.replace("{UI_LIBRARY_DOC}", ui_doc)

            ui_name = self._get_ui_library_name()
            template = template.replace("{UI_LIBRARY_NAME}", ui_name)
        else:
            template = template.replace("{UI_LIBRARY_DOC}", "")
            template = template.replace("{UI_LIBRARY_NAME}", "UI 组件库")

        return template

    def _get_nuxt_template(self) -> str:
        """获取 Nuxt 模板"""
        return """# Agent Coding Guidelines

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

{CONSTRAINTS}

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
{COMPONENT_PREFIX}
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
{UI_LIBRARY_DOC}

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
"""

    def _get_next_template(self) -> str:
        """获取 Next.js 模板"""
        # 暂时返回基础模板，后续可以实现 Next.js 特定模板
        return self._get_frontend_template()

    def _generate_constraints(self) -> str:
        """生成核心约束"""
        constraints = []

        # 包管理器
        pm = self.analysis.get("packageManager", "npm")
        constraints.append(f"- **包管理器**: 必须使用 {pm}")

        # Node 版本
        node_version = self.analysis.get("nodeVersion")
        if node_version:
            constraints.append(f"- **Node 版本**: 需要 Node.js {node_version}")

        # 提交前检查
        scripts = self.analysis.get("scripts", {})
        lint_commands = []
        if "type-check" in scripts:
            lint_commands.append(
                f"{self.analysis.get('packageManager', 'npm')} type-check"
            )
        if "lint" in scripts or "lint:eslint" in scripts:
            lint_cmd = "lint:eslint" if "lint:eslint" in scripts else "lint"
            lint_commands.append(
                f"{self.analysis.get('packageManager', 'npm')} {lint_cmd}"
            )

        if lint_commands:
            constraints.append(
                f"- **提交前检查**: 必须运行 `{' && '.join(lint_commands)}`"
            )

        # 测试框架
        test_framework = self.analysis.get("testFramework")
        if test_framework:
            constraints.append(f"- **测试框架**: {test_framework}")
        else:
            constraints.append(
                "- **测试框架**: 当前项目未配置测试框架，**禁止**添加测试框架或编写测试"
            )

        # 构建工具
        build_tool = self.analysis.get("buildTool")
        if build_tool:
            constraints.append(f"- **构建工具**: {build_tool}")

        # UI 组件库
        ui_library = self.analysis.get("uiLibrary")
        if ui_library:
            constraints.append(f"- **UI 组件库**: {self._get_ui_library_name()}")

        return "\n".join(constraints)

    def _get_ui_library_name(self) -> str:
        """获取 UI 库名称"""
        ui_library = self.analysis.get("uiLibrary")
        if not ui_library:
            return ""

        name_map = {
            "arco-design-vue": "Arco Design Vue",
            "element-plus": "Element Plus",
            "ant-design-vue": "Ant Design Vue",
            "vant": "Vant",
            "antd": "Ant Design",
            "material-ui": "Material-UI",
            "chakra-ui": "Chakra UI",
        }

        return name_map.get(ui_library, ui_library)

    def save(self, output_path: Optional[str] = None):
        """保存 AGENTS.md 文件"""
        content = self.generate()

        if output_path:
            output_file = Path(output_path)
        else:
            output_file = self.project_path / "AGENTS.md"

        # 确保目录存在
        output_file.parent.mkdir(parents=True, exist_ok=True)

        # 写入文件
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(content)

        print(f"✅ AGENTS.md 已生成: {output_file}")


def main():
    """主函数"""
    if len(sys.argv) < 2:
        print(
            "Usage: python generate-agents-md.py <analysis-result.json> [--lang zh|en] [--output <path>]",
            file=sys.stderr,
        )
        sys.exit(1)

    analysis_file = sys.argv[1]
    language = "zh"
    output_path = None

    # 解析参数
    i = 2
    while i < len(sys.argv):
        if sys.argv[i] == "--lang" and i + 1 < len(sys.argv):
            language = sys.argv[i + 1]
            i += 2
        elif sys.argv[i] == "--output" and i + 1 < len(sys.argv):
            output_path = sys.argv[i + 1]
            i += 2
        else:
            i += 1

    # 加载分析结果
    try:
        with open(analysis_file, "r", encoding="utf-8") as f:
            analysis_result = json.load(f)
    except Exception as e:
        print(f"Error: Failed to load analysis result: {e}", file=sys.stderr)
        sys.exit(1)

    # 生成 AGENTS.md
    generator = AgentsMdGenerator(analysis_result, language)
    generator.save(output_path)


if __name__ == "__main__":
    main()
