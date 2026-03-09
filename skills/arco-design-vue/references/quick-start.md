# Arco Design Vue 快速上手

本指南帮助你在项目中快速使用 Arco Design Vue 组件库。

## 前置条件

- Node.js >= 24.0.0
- pnpm >= 10.0.0
- Vue 3.x 项目

## 项目配置

你的项目已经配置好了 Arco Design Vue，包括：

- ✅ 组件自动导入
- ✅ 主题定制（@arco-themes/vue-tuboshi）
- ✅ UnoCSS 集成
- ✅ TypeScript 支持

## 第一个组件

### 1. Button 按钮

```vue
<template>
  <a-button type="primary" @click="handleClick">
    点击我
  </a-button>
</template>

<script setup lang="ts">
const handleClick = () => {
  console.log('按钮被点击')
}
</script>
```

### 2. Input 输入框

```vue
<template>
  <a-input 
    v-model="value" 
    placeholder="请输入内容"
    style="width: 300px"
  />
  <p>输入的值：{{ value }}</p>
</template>

<script setup lang="ts">
const value = ref('')
</script>
```

### 3. Form 表单

```vue
<template>
  <a-form :model="form" :style="{ width: '600px' }">
    <a-form-item field="name" label="姓名">
      <a-input v-model="form.name" placeholder="请输入姓名" />
    </a-form-item>
    
    <a-form-item field="email" label="邮箱">
      <a-input v-model="form.email" placeholder="请输入邮箱" />
    </a-form-item>
    
    <a-form-item>
      <a-button type="primary">提交</a-button>
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
const form = reactive({
  name: '',
  email: ''
})
</script>
```

### 4. Table 表格

```vue
<template>
  <a-table :data="tableData" :columns="columns" />
</template>

<script setup lang="ts">
const tableData = ref([
  { id: 1, name: '张三', age: 25 },
  { id: 2, name: '李四', age: 30 },
  { id: 3, name: '王五', age: 28 }
])

const columns = [
  {
    title: 'ID',
    dataIndex: 'id'
  },
  {
    title: '姓名',
    dataIndex: 'name'
  },
  {
    title: '年龄',
    dataIndex: 'age'
  }
]
</script>
```

### 5. Modal 对话框

```vue
<template>
  <a-button @click="visible = true">打开对话框</a-button>
  
  <a-modal v-model:visible="visible" title="提示">
    <p>这是一个对话框</p>
  </a-modal>
</template>

<script setup lang="ts">
const visible = ref(false)
</script>
```

## 常用组件模式

### 表单 + 验证

```vue
<template>
  <a-form 
    ref="formRef"
    :model="form" 
    :rules="rules"
    @submit-success="handleSubmit"
  >
    <a-form-item field="username" label="用户名">
      <a-input v-model="form.username" />
    </a-form-item>
    
    <a-form-item field="password" label="密码">
      <a-input-password v-model="form.password" />
    </a-form-item>
    
    <a-form-item>
      <a-button type="primary" html-type="submit">登录</a-button>
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
import type { FormInstance } from '@arco-design/web-vue'

const formRef = ref<FormInstance>()
const form = reactive({
  username: '',
  password: ''
})

const rules = {
  username: [
    { required: true, message: '请输入用户名' }
  ],
  password: [
    { required: true, message: '请输入密码' },
    { minLength: 6, message: '密码至少 6 位' }
  ]
}

const handleSubmit = async () => {
  try {
    const valid = await formRef.value?.validate()
    if (valid) {
      // 提交表单
      console.log('表单数据', form)
    }
  } catch (error) {
    console.error('验证失败', error)
  }
}
</script>
```

### 表格 + 分页

```vue
<template>
  <a-table
    :data="tableData"
    :columns="columns"
    :pagination="pagination"
    :loading="loading"
    @page-change="handlePageChange"
  />
</template>

<script setup lang="ts">
const loading = ref(false)
const tableData = ref([])

const columns = [
  { title: 'ID', dataIndex: 'id' },
  { title: '姓名', dataIndex: 'name' }
]

const pagination = reactive({
  current: 1,
  pageSize: 10,
  total: 0
})

const loadData = async () => {
  loading.value = true
  try {
    // 模拟 API 调用
    const res = await fetch(`/api/data?page=${pagination.current}`)
    const data = await res.json()
    tableData.value = data.list
    pagination.total = data.total
  } finally {
    loading.value = false
  }
}

const handlePageChange = (page: number) => {
  pagination.current = page
  loadData()
}

onMounted(() => {
  loadData()
})
</script>
```

### 操作确认

```vue
<template>
  <a-button status="danger" @click="handleDelete">
    删除
  </a-button>
</template>

<script setup lang="ts">
import { Modal } from '@arco-design/web-vue'

const handleDelete = () => {
  Modal.confirm({
    title: '确认删除',
    content: '确定要删除这条记录吗？此操作不可恢复。',
    okText: '确定',
    cancelText: '取消',
    onOk: async () => {
      try {
        // 执行删除操作
        await deleteRecord()
        Message.success('删除成功')
      } catch (error) {
        Message.error('删除失败')
        return false // 阻止关闭
      }
    }
  })
}
</script>
```

## 图标使用

### icon-park 图标

```vue
<template>
  <!-- 默认使用 icon-park 图标 -->
  <i class="icon-park-outline:home" />
  <i class="icon-park-outline:setting" />
  <i class="icon-park-outline:user" />
</template>
```

### tuboshi 图标

```vue
<template>
  <i class="icon-tuboshi:home" />
</template>
```

### Arco 内置图标

```vue
<template>
  <a-button>
    <template #icon>
      <icon-home />
    </template>
    首页
  </a-button>
</template>
```

## 布局示例

### 页面布局

```vue
<template>
  <a-layout class="layout">
    <a-layout-header class="header">
      <div class="logo">Logo</div>
      <a-menu
        mode="horizontal"
        :selected-keys="selectedKeys"
      >
        <a-menu-item key="home">首页</a-menu-item>
        <a-menu-item key="about">关于</a-menu-item>
      </a-menu>
    </a-layout-header>
    
    <a-layout-content class="content">
      <router-view />
    </a-layout-content>
    
    <a-layout-footer class="footer">
      Copyright © 2024
    </a-layout-footer>
  </a-layout>
</template>

<script setup lang="ts">
const selectedKeys = ref(['home'])
</script>

<style scoped>
.layout {
  min-height: 100vh;
}

.header {
  display: flex;
  align-items: center;
  background: #fff;
  padding: 0 20px;
}

.logo {
  margin-right: 20px;
}

.content {
  padding: 20px;
  background: #f0f2f5;
}

.footer {
  text-align: center;
  background: #fff;
}
</style>
```

### 栅格布局

```vue
<template>
  <a-row :gutter="16">
    <a-col :span="8">
      <div class="card">左侧内容</div>
    </a-col>
    <a-col :span="8">
      <div class="card">中间内容</div>
    </a-col>
    <a-col :span="8">
      <div class="card">右侧内容</div>
    </a-col>
  </a-row>
</template>

<style scoped>
.card {
  background: #fff;
  padding: 20px;
  border-radius: 4px;
}
</style>
```

## 主题定制

### 使用 CSS 变量

```css
/* 在全局样式中覆盖 CSS 变量 */
:root {
  --primary-color: #1890ff;
  --border-radius-small: 4px;
}
```

### 使用主题包

项目已使用 `@arco-themes/vue-tuboshi` 主题，直接使用即可。

## 下一步

- 查看 [组件索引](./component-index.md) 了解所有可用组件
- 查看 [最佳实践](./best-practices.md) 学习推荐用法
- 访问 [官方文档](https://arco.design/vue/docs/start) 获取完整文档
- 查看项目中 `src/pages/` 目录下的实际案例

## 常见问题

### 组件没有自动导入？

检查 `vite.config.ts` 中的配置：

```typescript
import Components from 'unplugin-vue-components/vite'
import { ArcoResolver } from 'unplugin-vue-components/resolvers'

export default defineConfig({
  plugins: [
    Components({
      resolvers: [
        ArcoResolver({
          sideEffect: true
        })
      ]
    })
  ]
})
```

### 样式没有生效？

确保导入了样式文件：

```typescript
// main.ts
import '@arco-design/web-vue/dist/arco.css'
```

### TypeScript 类型错误？

安装类型定义：

```bash
pnpm add -D @types/node
```

并在 `tsconfig.json` 中配置：

```json
{
  "compilerOptions": {
    "types": ["node"]
  }
}
```

### 图标显示不出来？

确保安装了图标包：

```bash
pnpm add -D @iconify-json/icon-park-outline
```

并在 UnoCSS 配置中添加：

```typescript
// uno.config.ts
import { defineConfig, presetIcons } from 'unocss'

export default defineConfig({
  presets: [
    presetIcons({
      extraProperties: {
        'display': 'inline-block',
        'vertical-align': 'middle'
      }
    })
  ]
})
```

## 获取帮助

- 📖 [官方文档](https://arco.design/vue/docs/start)
- 💬 [GitHub Issues](https://github.com/arco-design/arco-design-vue/issues)
- 🎨 [组件演示](https://arco.design/vue/component/button)
- 📚 [项目文档](../../../AGENTS.md)
