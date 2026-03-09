# Nuxt 项目模板

本文档提供 Nuxt 项目的文档生成指南，Nuxt 是基于 Vue 的全栈框架，支持 SSR、SSG、SPA 等多种渲染模式。

## 项目特征识别

### 关键文件

| 文件 | 说明 | 检测内容 |
|------|------|----------|
| `nuxt.config.ts` | Nuxt 配置 | 模块、路由、渲染模式 |
| `package.json` | 项目配置 | Nuxt 版本、模块依赖 |
| `app.config.ts` | 应用配置 | 运行时配置 |
| `pages/` | 页面目录 | 自动路由 |
| `server/` | 服务端目录 | API 路由、中间件 |
| `composables/` | 组合式函数 | 自动导入的 composables |
| `components/` | 组件目录 | 自动导入的组件 |
| `layouts/` | 布局目录 | 页面布局 |
| `middleware/` | 中间件目录 | 路由中间件 |
| `plugins/` | 插件目录 | Vue 插件 |
| `modules/` | 模块目录 | Nuxt 模块 |

### Nuxt 版本检测

**Nuxt 3** (推荐):
- `nuxt` 依赖版本 >= 3.0.0
- 支持 Vue 3
- 支持 Nitro 引擎
- 支持 Auto-imports

**Nuxt 2** (旧版):
- `nuxt` 依赖版本 < 3.0.0
- 支持 Vue 2
- 传统构建方式

## AGENTS.md 模板

### 文件加载规则

```markdown
## 📂 文件加载规则

遇到 `@` 引用时，**必须**使用 Read 工具按以下规则加载：

### 自动加载规则（强制性）

以下文件在**任何任务开始前**必须自动加载：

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
```

### 核心约束

```markdown
## ⚠️ 核心约束摘要

> 以下内容已通过 `@` 引用自动加载，此处仅作快速参考

- **包管理器**: 必须使用 {包管理器} {版本要求}
- **Node 版本**: 需要 Node.js {版本要求}
- **Nuxt 版本**: {Nuxt 版本}
- **Vue 版本**: {Vue 版本}
- **提交前检查**: 必须运行 `{命令}`
- **测试框架**: {测试框架或未配置}
- **渲染模式**: {SSR/SSG/SPA/Hybrid}
- **UI 组件库**: {UI 库名称}
```

### 核心编码实践

```markdown
## 🔑 核心编码实践

> 以下规范已通过 `@` 引用自动加载，此处仅作快速参考

- **事件处理函数**: 使用 `onXXX` 格式（如 `onSubmit`, `onSearch`, `onClick`）
- **方法定义**: 使用 `function` 关键字定义方法（不使用箭头函数）
- **注释规范**: 必须使用中文
- **响应式数据**: 使用 `ref()` 或 `reactive()`（Nuxt 3）
- **组件前缀**: 使用 `A` 前缀（如 `<AButton />`, `<AModal />`）
- **Composables**: 使用 `use` 前缀（如 `useFetch`, `useState`）
- **文件命名**: 使用 kebab-case（如 `user-list.vue`）
- **变量命名**: 使用 camelCase（如 `const userName = 'John'`）
- **禁止事项**: 禁止使用 `any` 类型、尾随空格、省略文件末尾空行
```

## .agents-context 结构

### 01-project-overview/

#### 01.ref-architecture.md

```markdown
# 架构设计

## 技术栈

- **框架**: Nuxt {版本}
- **Vue**: {Vue 版本}
- **渲染引擎**: Nitro
- **包管理器**: {包管理器}

## 渲染模式

{根据 nuxt.config.ts 配置说明渲染模式}

## 架构层次

\`\`\`
┌─────────────────────────────────────┐
│           Pages (页面层)             │
├─────────────────────────────────────┤
│      Components (组件层)             │
├─────────────────────────────────────┤
│    Composables (组合式函数层)        │
├─────────────────────────────────────┤
│      Server API (服务端 API)         │
├─────────────────────────────────────┤
│   State (状态管理 - useState)        │
├─────────────────────────────────────┤
│      Modules (Nuxt 模块)             │
└─────────────────────────────────────┘
\`\`\`

## 目录结构

\`\`\`
nuxt-project/
├── .nuxt/           # Nuxt 生成的临时文件
├── app/             # 应用代码
│   ├── components/  # 组件（自动导入）
│   ├── composables/ # 组合式函数（自动导入）
│   ├── layouts/     # 布局
│   ├── pages/       # 页面（自动路由）
│   ├── plugins/     # 插件
│   └── app.vue      # 根组件
├── assets/          # 需要构建的静态资源
├── public/          # 静态文件
├── server/          # 服务端代码
│   ├── api/         # API 路由
│   ├── middleware/  # 服务端中间件
│   └── plugins/     # 服务端插件
├── modules/         # Nuxt 模块
├── nuxt.config.ts   # Nuxt 配置
└── app.config.ts    # 运行时配置
\`\`\`

## 自动导入

Nuxt 3 自动导入以下内容：

- Vue 3 Composition API
- Nuxt 3 Composables（`useRouter`, `useState`, `useFetch` 等）
- `components/` 目录中的组件
- `composables/` 目录中的组合式函数
- `utils/` 目录中的工具函数
```

#### 02.ref-environment.md

```markdown
# 环境要求

## 必需软件

- **Node.js**: {版本要求}
- **包管理器**: {包管理器} {版本要求}
- **IDE**: 推荐 VSCode + Volar

## 安装依赖

\`\`\`bash
{包管理器} install
\`\`\`

## 启动开发

\`\`\`bash
{包管理器} run dev
\`\`\`

## 构建生产

\`\`\`bash
{包管理器} run build
\`\`\`

## 环境变量

Nuxt 使用 `.env` 文件管理环境变量：

\`\`\`bash
# .env
NUXT_PUBLIC_API_BASE=https://api.example.com
NUXT_API_SECRET=secret-key
\`\`\`

使用环境变量：

\`\`\`typescript
// 运行时配置
const config = useRuntimeConfig()
const apiBase = config.public.apiBase
\`\`\`
```

### 03-coding-standards/

#### 05.std-vue.md (增强版)

```markdown
# Vue 组件规范

## 组件结构

Nuxt 3 推荐 `<script setup>` 语法：

\`\`\`vue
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
\`\`\`

## 自动导入

Nuxt 3 自动导入的 Vue API：

\`\`\`typescript
// ✅ 无需导入
ref, reactive, computed, watch, onMounted
defineProps, defineEmits, defineExpose
\`\`\`

## 组件命名

- **文件名**: kebab-case（`user-list.vue`）
- **组件名**: PascalCase（`UserList`）
- **自动导入**: 组件会根据文件名自动导入

## 最佳实践

- 使用 `<script setup>` 语法
- 使用 TypeScript 类型定义 Props 和 Emits
- 样式使用 `scoped`
- 合理使用 Composables
```

### 04-development-patterns/

#### 01.dev-page-creation.md (Nuxt 版本)

```markdown
# 页面创建

## 路由系统

Nuxt 3 使用基于文件的路由系统：

\`\`\`
pages/
├── index.vue          → /
├── about.vue          → /about
├── users/
│   ├── index.vue      → /users
│   └── [id].vue       → /users/:id
└── posts/
    └── [slug].vue     → /posts/:slug
\`\`\`

## 页面组件

\`\`\`vue
<script setup lang="ts">
// 路由参数
const route = useRoute()
const id = route.params.id

// 数据获取
const { data, pending, error } = await useFetch(`/api/users/${id}`)

// SEO
useHead({
  title: '用户详情',
  meta: [
    { name: 'description', content: '用户详情页面' }
  ]
})
</script>

<template>
  <div v-if="pending">
    加载中...
  </div>
  <div v-else-if="error">
    加载失败: {{ error.message }}
  </div>
  <div v-else>
    <h1>{{ data.name }}</h1>
    <!-- 页面内容 -->
  </div>
</template>
\`\`\`

## 动态路由

\`\`\`vue
<!-- pages/users/[id].vue -->
<script setup lang="ts">
const route = useRoute()
const id = computed(() => route.params.id as string)

// 监听路由变化
watch(id, (newId) => {
  console.log('ID changed:', newId)
})
</script>
\`\`\`

## 布局系统

\`\`\`vue
<!-- layouts/default.vue -->
<template>
  <div>
    <header>
      <!-- 头部内容 -->
    </header>
    <slot />
    <footer>
      <!-- 底部内容 -->
    </footer>
  </div>
</template>
\`\`\`

使用布局：

\`\`\`vue
<script setup>
definePageMeta({
  layout: 'custom'
})
</script>
\`\`\`

## 最佳实践

- 使用 `useFetch` 进行数据获取
- 使用 `useHead` 管理 SEO
- 使用 `definePageMeta` 配置页面
- 合理使用布局系统
```

#### 09.dev-composables.md

```markdown
# Composables 开发

## 什么是 Composables

Composables 是可复用的组合式函数，Nuxt 3 自动导入 `composables/` 目录中的文件。

## 创建 Composable

\`\`\`typescript
// composables/useUser.ts
export const useUser = () => {
  const user = useState<User | null>('user', () => null)
  
  const fetchUser = async (id: string) => {
    const { data } = await useFetch(`/api/users/${id}`)
    user.value = data.value
  }
  
  const clearUser = () => {
    user.value = null
  }
  
  return {
    user: readonly(user),
    fetchUser,
    clearUser
  }
}
\`\`\`

## 使用 Composable

\`\`\`vue
<script setup lang="ts">
// 自动导入，无需 import
const { user, fetchUser } = useUser()

onMounted(() => {
  fetchUser('123')
})
</script>
\`\`\`

## 内置 Composables

Nuxt 3 提供了许多内置的 Composables：

- `useRouter` - 路由
- `useRoute` - 当前路由
- `useState` - 跨组件状态
- `useFetch` - 数据获取
- `useAsyncData` - 异步数据
- `useHead` - SEO 管理
- `useRuntimeConfig` - 运行时配置
- `useCookie` - Cookie 管理
- `useRequestHeaders` - 请求头
- `useRequestEvent` - 请求事件

## 最佳实践

- 使用 `use` 前缀命名
- 返回响应式引用
- 使用 TypeScript 类型
- 保持 Composable 职责单一
```

#### 10.dev-plugins.md

```markdown
# 插件开发

## 创建插件

\`\`\`typescript
// plugins/my-plugin.ts
export default defineNuxtPlugin((nuxtApp) => {
  // 提供全局方法
  return {
    provide: {
      myMethod: (value: string) => {
        console.log('My method:', value)
      }
    }
  }
})
\`\`\`

## 使用插件

\`\`\`vue
<script setup>
const { $myMethod } = useNuxtApp()
$myMethod('hello')
</script>
\`\`\`

## 注入 Vue 插件

\`\`\`typescript
// plugins/vue-plugin.ts
import MyPlugin from 'my-plugin'

export default defineNuxtPlugin((nuxtApp) => {
  nuxtApp.vueApp.use(MyPlugin)
})
\`\`\`

## 插件执行顺序

使用数字前缀控制执行顺序：

\`\`\`
plugins/
├── 01.first-plugin.ts
├── 02.second-plugin.ts
└── 99.last-plugin.ts
\`\`\`

## 最佳实践

- 使用 `defineNuxtPlugin` 定义插件
- 合理使用 `provide` 提供全局方法
- 控制插件执行顺序
```

#### 11.dev-middleware.md

```markdown
# 中间件开发

## 路由中间件

\`\`\`typescript
// middleware/auth.ts
export default defineNuxtRouteMiddleware((to, from) => {
  const isAuthenticated = useState('isAuthenticated')
  
  if (!isAuthenticated.value) {
    return navigateTo('/login')
  }
})
\`\`\`

## 使用中间件

\`\`\`vue
<script setup>
definePageMeta({
  middleware: 'auth'
})
</script>
\`\`\`

## 全局中间件

\`\`\`typescript
// middleware/auth.global.ts
export default defineNuxtRouteMiddleware((to, from) => {
  // 每个路由都会执行
})
\`\`\`

## 服务端中间件

\`\`\`typescript
// server/middleware/log.ts
export default defineEventHandler((event) => {
  console.log('Request:', event.node.req.url)
})
\`\`\`

## 最佳实践

- 路由守卫使用命名中间件
- 全局中间件谨慎使用
- 服务端中间件处理通用逻辑
```

### 07-reference/

#### 01.ref-component-library.md (Nuxt UI)

如果项目使用 Nuxt UI：

```markdown
# Nuxt UI 使用指南

## 安装

\`\`\`bash
{包管理器} add @nuxt/ui
\`\`\`

## 配置

\`\`\`typescript
// nuxt.config.ts
export default defineNuxtConfig({
  modules: ['@nuxt/ui']
})
\`\`\`

## 常用组件

### Button 按钮

\`\`\`vue
<UButton>按钮</UButton>
<UButton color="primary">主要按钮</UButton>
\`\`\`

### Input 输入框

\`\`\`vue
<UInput v-model="value" placeholder="请输入" />
\`\`\`

## 最佳实践

- 使用 Nuxt UI 的组件
- 遵循设计规范
- 合理使用主题定制
```

## 特殊功能

### SSR 相关

```markdown
# SSR 开发指南

## 客户端 vs 服务端

\`\`\`vue
<script setup>
// 仅在客户端执行
onMounted(() => {
  console.log('Client side')
})

// 仅在服务端执行
if (process.server) {
  console.log('Server side')
}

// 使用 ClientOnly 组件
</script>

<template>
  <ClientOnly>
    <!-- 仅在客户端渲染 -->
  </ClientOnly>
</template>
\`\`\`

## 数据获取

\`\`\`typescript
// 服务端渲染时获取数据
const { data } = await useFetch('/api/users')

// 客户端获取数据
const { data } = await useLazyFetch('/api/users')

// 使用 useAsyncData
const { data } = await useAsyncData('users', () => {
  return $fetch('/api/users')
})
\`\`\`

## 最佳实践

- 理解 SSR 渲染流程
- 正确使用 ClientOnly
- 合理选择数据获取方式
```

## 生成检查清单

生成 Nuxt 项目文档后，确保：

- [ ] 识别 Nuxt 版本（2 或 3）
- [ ] 识别渲染模式（SSR/SSG/SPA/Hybrid）
- [ ] 包含 Nuxt 特定的文档（Composables、Plugins、Middleware）
- [ ] 包含自动导入说明
- [ ] 包含 SSR 相关注意事项
- [ ] 所有路径正确
- [ ] 所有命令可以执行
