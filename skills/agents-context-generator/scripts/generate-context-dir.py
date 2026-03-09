#!/usr/bin/env python3
"""
.agents-context 目录生成脚本
根据项目分析报告生成完整的 .agents-context 目录结构
"""

import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional


class ContextDirGenerator:
    """.agents-context 目录生成器"""

    def __init__(self, analysis_result: Dict[str, Any], language: str = "zh"):
        self.analysis = analysis_result
        self.language = language
        self.project_path = Path(analysis_result.get("projectPath", "."))
        self.context_path = self.project_path / ".agents-context"

    def generate(self):
        """生成 .agents-context 目录"""
        # 创建目录结构
        self._create_directories()

        # 生成文档文件
        self._generate_all_documents()

        print(f"✅ .agents-context 目录已生成: {self.context_path}")

    def _create_directories(self):
        """创建目录结构"""
        directories = [
            "01-project-overview",
            "02-commands-reference",
            "03-coding-standards",
            "04-development-patterns",
            "05-testing-guide",
            "06-workflows",
            "07-reference",
        ]

        for dir_name in directories:
            dir_path = self.context_path / dir_name
            dir_path.mkdir(parents=True, exist_ok=True)

    def _generate_all_documents(self):
        """生成所有文档"""
        # 01-project-overview
        self._generate_architecture()
        self._generate_environment()
        self._generate_readme(
            "01-project-overview",
            "项目概览",
            [
                ("01.ref-architecture.md", "架构设计 - 应用架构和技术栈"),
                ("02.ref-environment.md", "环境要求 - Node.js 和包管理器版本"),
            ],
        )

        # 02-commands-reference
        self._generate_dev_commands()
        self._generate_build_commands()
        self._generate_lint_commands()
        self._generate_other_commands()
        self._generate_environment_vars()
        self._generate_readme(
            "02-commands-reference",
            "命令参考",
            [
                ("01.cmd-dev.md", "开发命令 - 开发服务器和预览"),
                ("02.cmd-build.md", "构建命令 - 构建和部署"),
                ("03.cmd-lint.md", "代码质量 - 类型检查和代码检查"),
                ("04.cmd-other.md", "其他命令 - 其他常用命令"),
                ("05.cmd-environment.md", "环境变量 - 环境变量配置"),
            ],
        )

        # 03-coding-standards
        self._generate_code_style()
        self._generate_imports()
        self._generate_naming()
        self._generate_typescript()
        self._generate_ui_library_std()
        self._generate_readme(
            "03-coding-standards",
            "编码规范",
            [
                ("01.std-code-style.md", "代码风格 - 格式化、注释、换行符"),
                ("02.std-imports.md", "导入规范 - 导入顺序和组织"),
                ("03.std-typescript.md", "TypeScript - TypeScript 使用规范"),
                ("04.std-naming.md", "命名约定 - 文件和变量命名规范"),
                ("11.std-component-library.md", "UI 组件库 - 组件使用规范"),
            ],
        )

        # 04-development-patterns
        self._generate_page_creation()
        self._generate_component_patterns()
        self._generate_state_management()
        self._generate_api_integration()
        self._generate_form_patterns()
        self._generate_readme(
            "04-development-patterns",
            "开发模式",
            [
                ("01.dev-page-creation.md", "页面创建 - 创建新页面"),
                ("02.dev-component-patterns.md", "组件开发 - 组件开发模式"),
                ("03.dev-state-management.md", "状态管理 - 状态管理模式"),
                ("04.dev-api-integration.md", "API 集成 - API 调用模式"),
                ("05.dev-form-patterns.md", "表单开发 - 表单开发模式"),
            ],
        )

        # 05-testing-guide
        self._generate_testing_guide()

        # 06-workflows
        self._generate_development_workflow()
        self._generate_commit_workflow()
        self._generate_readme(
            "06-workflows",
            "工作流程",
            [
                ("01.flow-development.md", "开发流程 - 日常开发工作流"),
                ("04.flow-commit.md", "提交流程 - Git 提交规范"),
            ],
        )

        # 07-reference
        self._generate_project_structure()
        self._generate_constraints()
        self._generate_component_library()
        self._generate_auto_imports()
        self._generate_readme(
            "07-reference",
            "参考文档",
            [
                ("01.ref-component-library.md", "组件库 - UI 组件库使用指南"),
                ("02.ref-auto-imports.md", "自动导入 - 自动导入配置说明"),
                ("03.ref-project-structure.md", "项目结构 - 目录结构说明"),
                ("04.ref-constraints.md", "重要约束 - 强制性约束"),
            ],
        )

    def _generate_readme(self, dir_name: str, title: str, items: List[tuple]):
        """生成 README.md"""
        content = f"# {title}\n\n## 文档列表\n\n"
        for filename, description in items:
            content += f"- [{filename}]({filename}) - {description}\n"

        self._write_file(dir_name, "README.md", content)

    def _write_file(self, dir_name: str, filename: str, content: str):
        """写入文件"""
        file_path = self.context_path / dir_name / filename
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)

    # 01-project-overview
    def _generate_architecture(self):
        """生成架构文档"""
        framework = self.analysis.get("framework", "")
        framework_version = self.analysis.get("frameworkVersion", "")
        build_tool = self.analysis.get("buildTool", "")
        ui_library = self._get_ui_library_name()

        content = f"""# 架构设计

## 技术栈

"""
        if framework:
            content += f"- **框架**: {framework.upper()} {framework_version}\n"
        if build_tool:
            content += f"- **构建工具**: {build_tool.capitalize()}\n"
        if self.analysis.get("language"):
            content += f"- **语言**: {self.analysis.get('language').capitalize()}\n"
        if ui_library:
            content += f"- **UI 组件库**: {ui_library}\n"

        content += """
## 架构层次

```
┌─────────────────────────────────────┐
│           Pages (页面层)             │
├─────────────────────────────────────┤
│      Components (组件层)             │
├─────────────────────────────────────┤
│    Composables/Hooks (组合式函数层)  │
├─────────────────────────────────────┤
│   HTTP Services (API 服务层)        │
├─────────────────────────────────────┤
│        Store (状态管理层)            │
└─────────────────────────────────────┘
```

## 目录结构

```
src/
├── components/    # 组件
├── pages/         # 页面
├── api/           # API 服务
├── store/         # 状态管理
├── utils/         # 工具函数
└── assets/        # 静态资源
```

---

**最后更新**: {datetime.now().strftime("%Y-%m-%d")}
"""
        self._write_file("01-project-overview", "01.ref-architecture.md", content)

    def _generate_environment(self):
        """生成环境文档"""
        pm = self.analysis.get("packageManager", "npm")
        node_version = self.analysis.get("nodeVersion", ">= 18.0.0")

        content = f"""# 环境要求

## 必需软件

- **Node.js**: {node_version if node_version else ">= 18.0.0"}
- **包管理器**: {pm}

## 安装依赖

```bash
{pm} install
```

## 启动开发

```bash
{pm} dev
```

"""

        if node_version:
            content += f"""## 常见问题

### Node 版本不匹配

使用 nvm 切换 Node 版本：

```bash
nvm install {node_version.replace(">= ", "").replace(">=", "")}
nvm use {node_version.replace(">= ", "").replace(">=", "")}
```

"""

        content += f"""---

**最后更新**: {datetime.now().strftime("%Y-%m-%d")}
"""
        self._write_file("01-project-overview", "02.ref-environment.md", content)

    # 02-commands-reference
    def _generate_dev_commands(self):
        """生成开发命令文档"""
        pm = self.analysis.get("packageManager", "npm")
        scripts = self.analysis.get("scripts", {})

        content = f"""# 开发命令

## 启动开发服务器

```bash
{pm} dev
```

"""
        if "preview" in scripts:
            content += f"""## 预览生产构建

```bash
{pm} preview
```

"""

        content += f"""## 开发工具

- **热重载**: 代码修改后自动刷新浏览器
- **Source Map**: 便于调试源代码

---

**最后更新**: {datetime.now().strftime("%Y-%m-%d")}
"""
        self._write_file("02-commands-reference", "01.cmd-dev.md", content)

    def _generate_build_commands(self):
        """生成构建命令文档"""
        pm = self.analysis.get("packageManager", "npm")

        content = f"""# 构建命令

## 生产构建

```bash
{pm} build
```

## 构建产物

- 输出目录: `dist/`
- 静态资源: `dist/assets/`

## 构建优化

- 代码分割
- Tree Shaking
- 压缩混淆

---

**最后更新**: {datetime.now().strftime("%Y-%m-%d")}
"""
        self._write_file("02-commands-reference", "02.cmd-build.md", content)

    def _generate_lint_commands(self):
        """生成代码检查命令文档"""
        pm = self.analysis.get("packageManager", "npm")
        scripts = self.analysis.get("scripts", {})

        content = "# 代码质量\n\n"

        if "type-check" in scripts:
            content += f"""## 类型检查

```bash
{pm} type-check
```

"""

        if "lint" in scripts or "lint:eslint" in scripts:
            lint_cmd = "lint:eslint" if "lint:eslint" in scripts else "lint"
            content += f"""## 代码检查

```bash
{pm} {lint_cmd}
```

## 自动修复

```bash
{pm} {lint_cmd} --fix
```

"""

        content += f"""## 提交前检查

在提交代码前，请确保：

1. 类型检查通过
2. 代码检查通过
3. 没有控制台错误

---

**最后更新**: {datetime.now().strftime("%Y-%m-%d")}
"""
        self._write_file("02-commands-reference", "03.cmd-lint.md", content)

    def _generate_other_commands(self):
        """生成其他命令文档"""
        pm = self.analysis.get("packageManager", "npm")

        content = f"""# 其他命令

## 安装依赖

```bash
{pm} install
```

## 添加依赖

```bash
{pm} add package-name
{pm} add -D package-name
```

## 更新依赖

```bash
{pm} update
```

---

**最后更新**: {datetime.now().strftime("%Y-%m-%d")}
"""
        self._write_file("02-commands-reference", "04.cmd-other.md", content)

    def _generate_environment_vars(self):
        """生成环境变量文档"""
        content = """# 环境变量

## 环境文件

- `.env` - 所有环境
- `.env.local` - 本地环境（不提交）
- `.env.development` - 开发环境
- `.env.production` - 生产环境

## 常用变量

```bash
# API 地址
VITE_API_BASE_URL=https://api.example.com

# 应用标题
VITE_APP_TITLE=My App
```

## 使用环境变量

```typescript
const apiUrl = import.meta.env.VITE_API_BASE_URL
```

---

**最后更新**: {datetime.now().strftime("%Y-%m-%d")}
"""
        self._write_file("02-commands-reference", "05.cmd-environment.md", content)

    # 03-coding-standards
    def _generate_code_style(self):
        """生成代码风格文档"""
        content = """# 代码风格

## 格式化

- 使用 Prettier 进行代码格式化
- 配置文件: `.prettierrc`

## 注释

- 必须使用中文注释
- 函数和类必须有文档注释

## 换行符

- 使用 LF (Unix 风格)
- 禁止 CRLF (Windows 风格)

## 代码格式

### 缩进

- 使用 2 空格缩进
- 不使用 Tab

### 引号

- 使用单引号
- JSX 中使用双引号

### 分号

- 不使用分号（根据项目配置）

---

**最后更新**: {datetime.now().strftime("%Y-%m-%d")}
"""
        self._write_file("03-coding-standards", "01.std-code-style.md", content)

    def _generate_imports(self):
        """生成导入规范文档"""
        content = """# 导入规范

## 导入顺序

1. 外部依赖
2. 内部模块
3. 类型导入
4. 样式文件

## 示例

```typescript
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
```

## 最佳实践

- 使用绝对路径导入
- 避免循环依赖
- 及时移除未使用的导入

---

**最后更新**: {datetime.now().strftime("%Y-%m-%d")}
"""
        self._write_file("03-coding-standards", "02.std-imports.md", content)

    def _generate_naming(self):
        """生成命名规范文档"""
        content = """# 命名约定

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

## 函数命名

使用 camelCase:

- `function fetchData()`
- `function handleSubmit()`

## 事件处理函数

使用 `on` 前缀:

- `onClick`
- `onSubmit`
- `handleChange`

---

**最后更新**: {datetime.now().strftime("%Y-%m-%d")}
"""
        self._write_file("03-coding-standards", "04.std-naming.md", content)

    def _generate_typescript(self):
        """生成 TypeScript 规范文档"""
        if self.analysis.get("language") != "typescript":
            return

        content = """# TypeScript 使用规范

## 类型定义

### 优先使用 interface

```typescript
// ✅ 推荐
interface User {
  id: number
  name: string
}

// ❌ 避免
type User = {
  id: number
  name: string
}
```

### 使用 type 用于联合类型

```typescript
type Status = 'pending' | 'success' | 'error'
```

## 类型导入

使用 `import type`:

```typescript
import type { User } from '@/types'
```

## 禁止使用 any

```typescript
// ❌ 禁止
const data: any = fetchData()

// ✅ 正确
const data: User = fetchData()
```

## 泛型使用

```typescript
function getData<T>(url: string): Promise<T> {
  return fetch(url).then(res => res.json())
}
```

---

**最后更新**: {datetime.now().strftime("%Y-%m-%d")}
"""
        self._write_file("03-coding-standards", "03.std-typescript.md", content)

    def _generate_ui_library_std(self):
        """生成 UI 组件库规范文档"""
        ui_library = self.analysis.get("uiLibrary")
        if not ui_library:
            return

        ui_name = self._get_ui_library_name()

        content = f"""# {ui_name} 使用规范

## 组件导入

```typescript
import {{ AButton, AInput }} from '@arco-design/web-vue'
```

## 组件前缀

使用 `{self._get_component_prefix()}` 前缀:

```vue
<{self._get_component_prefix()}Button type="primary">按钮</{self._get_component_prefix()}Button>
<{self._get_component_prefix()}Input v-model="value" />
```

## 常用组件

- Button - 按钮
- Input - 输入框
- Form - 表单
- Table - 表格
- Modal - 弹窗

## 最佳实践

- 按需导入组件
- 使用组件的 TypeScript 类型
- 遵循组件库的设计规范

---

**最后更新**: {datetime.now().strftime("%Y-%m-%d")}
"""
        self._write_file("03-coding-standards", "11.std-component-library.md", content)

    # 04-development-patterns
    def _generate_page_creation(self):
        """生成页面创建文档"""
        framework = self.analysis.get("framework", "")

        content = """# 页面创建

## 基本结构

"""
        if framework == "vue":
            content += """```vue
<script setup lang="ts">
import { ref, onMounted } from 'vue'

let loading = ref(false)
let data = ref([])

const fetchData = async () => {
  loading.value = true
  try {
    // 获取数据
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchData()
})
</script>

<template>
  <div>
    <!-- 页面内容 -->
  </div>
</template>

<style scoped>
/* 样式 */
</style>
```

"""
        elif framework == "react":
            content += """```tsx
import { useState, useEffect } from 'react'

export default function MyPage() {
  const [loading, setLoading] = useState(false)
  const [data, setData] = useState([])

  const fetchData = async () => {
    setLoading(true)
    try {
      // 获取数据
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchData()
  }, [])

  return (
    <div>
      {/* 页面内容 */}
    </div>
  )
}
```

"""

        content += """## 最佳实践

- 组件职责单一
- 合理拆分子组件
- 使用组合式函数复用逻辑

---

**最后更新**: {datetime.now().strftime("%Y-%m-%d")}
"""
        self._write_file("04-development-patterns", "01.dev-page-creation.md", content)

    def _generate_component_patterns(self):
        """生成组件开发模式文档"""
        content = """# 组件开发模式

## 组件分类

- **页面组件**: 路由级组件
- **业务组件**: 可复用的业务逻辑组件
- **基础组件**: 通用的 UI 组件

## 组件结构

```vue
<script setup lang="ts">
// Props
interface Props {
  title: string
  disabled?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  disabled: false
})

// Emits
const emit = defineEmits<{
  click: [value: string]
}>()

// 响应式数据
let count = ref(0)

// 方法
const handleClick = () => {
  emit('click', 'value')
}
</script>

<template>
  <div>
    <!-- 模板内容 -->
  </div>
</template>

<style scoped>
/* 样式 */
</style>
```

## 最佳实践

- Props 使用 TypeScript 类型
- 使用 `defineEmits` 定义事件
- 样式使用 `scoped`

---

**最后更新**: {datetime.now().strftime("%Y-%m-%d")}
"""
        self._write_file(
            "04-development-patterns", "02.dev-component-patterns.md", content
        )

    def _generate_state_management(self):
        """生成状态管理文档"""
        state_mgmt = self.analysis.get("stateManagement")

        content = """# 状态管理模式

"""
        if state_mgmt == "pinia":
            content += """## Pinia Store

```typescript
import { defineStore } from 'pinia'

export const useUserStore = defineStore('user', () => {
  // State
  const user = ref<User | null>(null)
  
  // Getters
  const isLoggedIn = computed(() => !!user.value)
  
  // Actions
  const setUser = (newUser: User) => {
    user.value = newUser
  }
  
  return {
    user,
    isLoggedIn,
    setUser
  }
})
```

"""
        elif state_mgmt in ["redux", "zustand"]:
            content += """## 状态管理

使用现代状态管理方案，保持状态的可预测性和可维护性。

"""

        content += """## 最佳实践

- 单一数据源
- 状态不可变
- 异步操作使用 Actions

---

**最后更新**: {datetime.now().strftime("%Y-%m-%d")}
"""
        self._write_file(
            "04-development-patterns", "03.dev-state-management.md", content
        )

    def _generate_api_integration(self):
        """生成 API 集成文档"""
        content = """# API 集成

## API 调用

```typescript
// 定义 API 函数
export const fetchUserList = async (params: QueryParams) => {
  const response = await fetch('/api/users', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify(params)
  })
  return response.json()
}
```

## 错误处理

```typescript
const fetchData = async () => {
  try {
    const data = await fetchUserList({})
    // 处理数据
  } catch (error) {
    console.error('获取数据失败:', error)
    // 显示错误提示
  }
}
```

## 最佳实践

- 统一的错误处理
- 请求取消
- 加载状态管理

---

**最后更新**: {datetime.now().strftime("%Y-%m-%d")}
"""
        self._write_file(
            "04-development-patterns", "04.dev-api-integration.md", content
        )

    def _generate_form_patterns(self):
        """生成表单开发文档"""
        content = """# 表单开发模式

## 表单结构

```vue
<script setup lang="ts">
import { reactive } from 'vue'

const form = reactive({
  username: '',
  email: '',
  password: ''
})

const rules = {
  username: [
    { required: true, message: '请输入用户名' }
  ],
  email: [
    { required: true, message: '请输入邮箱' },
    { type: 'email', message: '邮箱格式不正确' }
  ]
}

const handleSubmit = () => {
  // 提交表单
}
</script>

<template>
  <form @submit.prevent="handleSubmit">
    <!-- 表单字段 -->
  </form>
</template>
```

## 表单验证

- 必填验证
- 格式验证
- 自定义验证

## 最佳实践

- 使用响应式数据
- 统一的验证规则
- 友好的错误提示

---

**最后更新**: {datetime.now().strftime("%Y-%m-%d")}
"""
        self._write_file("04-development-patterns", "05.dev-form-patterns.md", content)

    # 05-testing-guide
    def _generate_testing_guide(self):
        """生成测试指南"""
        test_framework = self.analysis.get("testFramework")

        if test_framework:
            content = f"""# 测试指南

## 测试框架

当前项目使用 **{test_framework}** 作为测试框架。

## 测试策略

- 单元测试: 测试独立函数和组件
- 集成测试: 测试模块间的交互
- E2E 测试: 测试完整的用户流程

## 运行测试

```bash
npm test
```

## 最佳实践

- 测试命名清晰
- 测试覆盖关键路径
- 及时更新测试

---

**最后更新**: {datetime.now().strftime("%Y-%m-%d")}
"""
        else:
            content = """# 测试指南

⚠️ **当前项目未配置测试框架**

## 注意事项

- **禁止**添加测试框架或编写测试
- 如需添加测试，请先与团队讨论并更新本文档

---

**最后更新**: {datetime.now().strftime("%Y-%m-%d")}
"""

        self._write_file("05-testing-guide", "README.md", content)

    # 06-workflows
    def _generate_development_workflow(self):
        """生成开发流程文档"""
        pm = self.analysis.get("packageManager", "npm")

        content = f"""# 开发流程

## 1. 创建功能分支

```bash
git checkout -b feature/my-feature
```

## 2. 开发和测试

```bash
{pm} dev
```

## 3. 代码检查

```bash
{pm} type-check
{pm} lint
```

## 4. 提交代码

```bash
git add .
git commit -m "feat: 添加新功能"
```

## 5. 推送代码

```bash
git push origin feature/my-feature
```

## 6. 创建 Pull Request

在代码仓库中创建 PR，等待代码审查。

---

**最后更新**: {datetime.now().strftime("%Y-%m-%d")}
"""
        self._write_file("06-workflows", "01.flow-development.md", content)

    def _generate_commit_workflow(self):
        """生成提交流程文档"""
        content = """# 提交流程

## 提交前检查

1. 运行类型检查
2. 运行代码检查
3. 确保没有 console.log 等调试代码
4. 确保代码格式正确

## 提交信息格式

使用约定式提交格式：

```
<type>(<scope>): <subject>

<body>

<footer>
```

## 类型说明

- `feat`: 新功能
- `fix`: 修复 Bug
- `docs`: 文档更新
- `style`: 代码格式
- `refactor`: 代码重构
- `test`: 测试相关
- `chore`: 构建/工具

## 示例

```
feat: 添加用户列表页面

- 实现用户列表展示
- 添加搜索功能
- 添加分页功能
```

---

**最后更新**: {datetime.now().strftime("%Y-%m-%d")}
"""
        self._write_file("06-workflows", "04.flow-commit.md", content)

    # 07-reference
    def _generate_project_structure(self):
        """生成项目结构文档"""
        content = """# 项目结构

## 目录说明

```
project/
├── src/                  # 源代码
│   ├── components/       # 组件
│   ├── pages/            # 页面
│   ├── api/              # API 服务
│   ├── store/            # 状态管理
│   ├── utils/            # 工具函数
│   └── assets/           # 静态资源
├── public/               # 公共资源
├── tests/                # 测试文件
├── .agents-context/      # AI 文档
├── AGENTS.md             # AI 入口文档
├── package.json          # 项目配置
└── README.md             # 项目说明
```

## 文件说明

- `src/`: 主要源代码目录
- `public/`: 不经过构建的静态资源
- `.agents-context/`: AI 辅助开发文档
- `AGENTS.md`: AI 理解项目的入口文档

---

**最后更新**: {datetime.now().strftime("%Y-%m-%d")}
"""
        self._write_file("07-reference", "03.ref-project-structure.md", content)

    def _generate_constraints(self):
        """生成约束文档"""
        pm = self.analysis.get("packageManager", "npm")
        node_version = self.analysis.get("nodeVersion", ">= 18.0.0")
        test_framework = self.analysis.get("testFramework")

        content = f"""# 重要约束

> 本文档是项目中所有重要约束的**唯一权威来源**

## 1. 包管理器

**必须使用 {pm}**

## 2. Node 版本

**需要 Node.js {node_version}**

## 3. 提交前检查

**必须运行以下命令**：

```bash
"""

        scripts = self.analysis.get("scripts", {})
        if "type-check" in scripts:
            content += f"{pm} type-check\n"
        if "lint" in scripts or "lint:eslint" in scripts:
            lint_cmd = "lint:eslint" if "lint:eslint" in scripts else "lint"
            content += f"{pm} {lint_cmd}\n"

        content += """```

## 4. 测试

"""
        if test_framework:
            content += f"当前项目使用 **{test_framework}** 作为测试框架。\n"
        else:
            content += """⚠️ 当前项目未配置测试框架，**禁止**添加测试框架或编写测试

"""

        content += """## 5. 编码规范

### 必须遵守

- **注释和文档**：必须使用中文
- **代码风格**：遵循 ESLint 配置
- **命名规范**：遵循命名约定

### 禁止事项

- **禁止尾随空格**
- **禁止省略文件末尾的空行**
- **禁止使用 var 声明变量**
- **禁止使用 any 类型**

---

**最后更新**: {datetime.now().strftime("%Y-%m-%d")}
"""
        self._write_file("07-reference", "04.ref-constraints.md", content)

    def _generate_component_library(self):
        """生成组件库文档"""
        ui_library = self.analysis.get("uiLibrary")
        if not ui_library:
            return

        ui_name = self._get_ui_library_name()

        content = f"""# {ui_name} 使用指南

## 安装

```bash
{self.analysis.get("packageManager", "npm")} add {self._get_ui_package_name()}
```

## 快速开始

```typescript
import {{ createApp }} from 'vue'
import ArcoVue from '@arco-design/web-vue'
import '@arco-design/web-vue/dist/arco.css'
import App from './App.vue'

const app = createApp(App)
app.use(ArcoVue)
app.mount('#app')
```

## 常用组件

### Button 按钮

```vue
<{self._get_component_prefix()}Button type="primary">主要按钮</{self._get_component_prefix()}Button>
```

### Input 输入框

```vue
<{self._get_component_prefix()}Input v-model="value" placeholder="请输入" />
```

### Form 表单

```vue
<{self._get_component_prefix()}Form :model="form" :rules="rules">
  <{self._get_component_prefix()}FormItem field="name" label="姓名">
    <{self._get_component_prefix()}Input v-model="form.name" />
  </{self._get_component_prefix()}FormItem>
</{self._get_component_prefix()}Form>
```

## 最佳实践

- 按需导入组件
- 使用 TypeScript 类型
- 遵循设计规范

---

**最后更新**: {datetime.now().strftime("%Y-%m-%d")}
"""
        self._write_file("07-reference", "01.ref-component-library.md", content)

    def _generate_auto_imports(self):
        """生成自动导入文档"""
        if "auto-import" not in self.analysis.get("features", []):
            return

        content = """# 自动导入配置

以下内容已配置自动导入，**无需手动 import**：

## Vue 3 Composition API

```typescript
// 无需导入
ref, reactive, computed, watch, onMounted
```

## Vue Router

```typescript
// 无需导入
useRouter, useRoute
```

## Pinia

```typescript
// 无需导入
defineStore, storeToRefs
```

## 自定义 Hooks

项目中的自定义 hooks 也已配置自动导入。

## 使用示例

```vue
<script setup lang="ts">
// ✅ 直接使用，无需导入
let count = ref(0)
const router = useRouter()

onMounted(() => {
  console.log('mounted')
})
</script>
```

---

**最后更新**: {datetime.now().strftime("%Y-%m-%d")}
"""
        self._write_file("07-reference", "02.ref-auto-imports.md", content)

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

    def _get_component_prefix(self) -> str:
        """获取组件前缀"""
        ui_library = self.analysis.get("uiLibrary")
        if not ui_library:
            return ""

        prefix_map = {
            "arco-design-vue": "A",
            "element-plus": "El",
            "ant-design-vue": "A",
            "antd": "A",
        }

        return prefix_map.get(ui_library, "")

    def _get_ui_package_name(self) -> str:
        """获取 UI 库包名"""
        ui_library = self.analysis.get("uiLibrary")
        if not ui_library:
            return ""

        package_map = {
            "arco-design-vue": "@arco-design/web-vue",
            "element-plus": "element-plus",
            "ant-design-vue": "ant-design-vue",
            "antd": "antd",
        }

        return package_map.get(ui_library, ui_library)


def main():
    """主函数"""
    if len(sys.argv) < 2:
        print(
            "Usage: python generate-context-dir.py <analysis-result.json> [--lang zh|en]",
            file=sys.stderr,
        )
        sys.exit(1)

    analysis_file = sys.argv[1]
    language = "zh"

    # 解析参数
    i = 2
    while i < len(sys.argv):
        if sys.argv[i] == "--lang" and i + 1 < len(sys.argv):
            language = sys.argv[i + 1]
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

    # 生成 .agents-context 目录
    generator = ContextDirGenerator(analysis_result, language)
    generator.generate()


if __name__ == "__main__":
    main()
