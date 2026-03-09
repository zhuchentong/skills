# Arco Design Vue 最佳实践

本文档提供使用 Arco Design Vue 组件库的最佳实践和推荐用法。

## 目录

- [通用原则](#通用原则)
- [组件使用](#组件使用)
- [性能优化](#性能优化)
- [类型安全](#类型安全)
- [样式定制](#样式定制)
- [常见陷阱](#常见陷阱)

## 通用原则

### 1. 使用自动导入

项目已配置组件自动导入，无需手动 import：

```vue
<!-- ✅ 推荐 -->
<script setup lang="ts">
// 组件自动导入，无需 import
</script>

<template>
  <a-button type="primary">按钮</a-button>
</template>

<!-- ❌ 避免 -->
<script setup>
import { Button } from '@arco-design/web-vue' // 不需要
</script>
```

### 2. 使用 TypeScript 类型

充分利用 TypeScript 类型检查：

```vue
<script setup lang="ts">
import type { TableColumnData } from '@arco-design/web-vue'

const columns: TableColumnData[] = [
  {
    title: '姓名',
    dataIndex: 'name'
  }
]
</script>
```

### 3. 组件命名规范

```vue
<!-- ✅ 推荐：使用 A 前缀的 PascalCase -->
<AButton type="primary">按钮</AButton>
<ATable :data="tableData" />

<!-- ✅ 也可以：使用 a- 前缀的 kebab-case -->
<a-button type="primary">按钮</a-button>
<a-table :data="tableData" />

<!-- ❌ 避免：混用 -->
<AButton type="primary">按钮</AButton>
<a-table :data="tableData" /> <!-- 不一致 -->
```

### 4. 使用组合式 API

```vue
<!-- ✅ 推荐：使用 <script setup> -->
<script setup lang="ts">
import { ref } from 'vue'

const count = ref(0)
</script>

<!-- ❌ 避免：选项式 API -->
<script>
export default {
  data() {
    return {
      count: 0
    }
  }
}
</script>
```

## 组件使用

### Button 按钮

```vue
<!-- ✅ 推荐：明确的按钮类型和状态 -->
<AButton type="primary" @click="handleSave">保存</AButton>
<AButton type="outline" status="danger" @click="handleDelete">删除</AButton>

<!-- ✅ 按钮组 -->
<ASpace>
  <AButton type="primary">确定</AButton>
  <AButton>取消</AButton>
</ASpace>

<!-- ✅ 加载状态 -->
<AButton type="primary" :loading="loading">提交</AButton>

<!-- ❌ 避免：不确定的按钮类型 -->
<AButton @click="handleSave">保存</AButton> <!-- 缺少 type -->
```

### Form 表单

```vue
<script setup lang="ts">
import type { FormInstance } from '@arco-design/web-vue'

const formRef = ref<FormInstance>()
const form = reactive({
  name: '',
  email: ''
})

const rules = {
  name: [
    { required: true, message: '请输入姓名' }
  ],
  email: [
    { required: true, message: '请输入邮箱' },
    { type: 'email', message: '邮箱格式不正确' }
  ]
}

const handleSubmit = async () => {
  try {
    const valid = await formRef.value?.validate()
    if (valid) {
      // 提交表单
    }
  } catch (error) {
    console.error('表单验证失败', error)
  }
}
</script>

<template>
  <!-- ✅ 推荐：完整的表单结构 -->
  <a-form 
    ref="formRef"
    :model="form" 
    :rules="rules"
    @submit-success="handleSubmit"
  >
    <a-form-item field="name" label="姓名">
      <a-input v-model="form.name" placeholder="请输入姓名" />
    </a-form-item>
    
    <a-form-item field="email" label="邮箱">
      <a-input v-model="form.email" placeholder="请输入邮箱" />
    </a-form-item>
    
    <a-form-item>
      <a-button type="primary" html-type="submit">提交</a-button>
    </a-form-item>
  </a-form>
</template>
```

**最佳实践**:
- ✅ 始终使用 `field` 属性绑定字段
- ✅ 为每个字段提供 `label`
- ✅ 使用 `ref` 获取表单实例以调用方法
- ✅ 使用 `try-catch` 处理验证错误
- ❌ 不要忘记设置 `rules`

### Table 表格

```vue
<script setup lang="ts">
import type { TableColumnData } from '@arco-design/web-vue'

interface TableData {
  id: number
  name: string
  age: number
}

const tableData = ref<TableData[]>([])

const columns: TableColumnData[] = [
  {
    title: 'ID',
    dataIndex: 'id',
    width: 100
  },
  {
    title: '姓名',
    dataIndex: 'name'
  },
  {
    title: '年龄',
    dataIndex: 'age',
    sorter: (a, b) => a.age - b.age
  },
  {
    title: '操作',
    slotName: 'action',
    width: 150
  }
]

const pagination = reactive({
  current: 1,
  pageSize: 10,
  total: 0
})

const handlePageChange = (page: number) => {
  pagination.current = page
  // 重新加载数据
}
</script>

<template>
  <!-- ✅ 推荐：完整的表格配置 -->
  <a-table
    :data="tableData"
    :columns="columns"
    :pagination="pagination"
    :row-key="(record: TableData) => record.id"
    :loading="loading"
    :stripe="true"
    :bordered="{ wrapper: true, cell: true }"
    @page-change="handlePageChange"
  >
    <template #action="{ record }">
      <a-button type="text" size="small">编辑</a-button>
      <a-button type="text" size="small" status="danger">删除</a-button>
    </template>
  </a-table>
</template>
```

**最佳实践**:
- ✅ 使用 TypeScript 定义列配置和数据类型
- ✅ 设置 `row-key` 以优化性能
- ✅ 使用插槽自定义复杂单元格
- ✅ 使用 `loading` 状态提升用户体验
- ✅ 分页改变时重新加载数据
- ❌ 不要在模板中定义 `columns`，应在 script 中定义

### Modal 对话框

```vue
<script setup lang="ts">
const visible = ref(false)
const formData = reactive({})

const handleOpen = () => {
  visible.value = true
}

const handleOk = async () => {
  try {
    // 执行操作
    visible.value = false
    Message.success('操作成功')
  } catch (error) {
    Message.error('操作失败')
    return false // 阻止关闭
  }
}

const handleCancel = () => {
  visible.value = false
}

// 确认对话框
const handleDelete = () => {
  Modal.confirm({
    title: '确认删除',
    content: '确定要删除这条记录吗？',
    okText: '确定',
    cancelText: '取消',
    onOk: async () => {
      // 执行删除
    }
  })
}
</script>

<template>
  <!-- ✅ 推荐：完整的 Modal 配置 -->
  <a-button @click="handleOpen">打开对话框</a-button>
  
  <a-modal
    v-model:visible="visible"
    title="编辑信息"
    :width="600"
    :mask-closable="false"
    @ok="handleOk"
    @cancel="handleCancel"
  >
    <a-form :model="formData">
      <!-- 表单内容 -->
    </a-form>
  </a-modal>
</template>
```

**最佳实践**:
- ✅ 使用 `v-model:visible` 控制显示
- ✅ 设置 `mask-closable="false"` 防止误关闭
- ✅ 在 `onOk` 中返回 `false` 阻止关闭
- ✅ 使用 `Modal.confirm` 等静态方法进行确认
- ✅ 操作成功后显示提示消息
- ❌ 不要忘记处理取消事件

### Message 和 Notification

```typescript
// ✅ 推荐：使用全局方法
import { Message, Notification } from '@arco-design/web-vue'

// Message
Message.success('操作成功')
Message.error('操作失败')
Message.warning('警告信息')
Message.info('提示信息')

// 带配置的 Message
Message.success({
  content: '操作成功',
  duration: 3000,
  closable: true
})

// Notification
Notification.success({
  title: '成功',
  content: '操作已成功完成',
  duration: 3000,
  closable: true
})

// ❌ 避免：过度使用
Message.success('成功') // 每个操作都提示
Message.success('成功') // 重复提示
```

**最佳实践**:
- ✅ 操作成功/失败时提供反馈
- ✅ 设置合适的 `duration`
- ✅ 重要信息使用 `Notification`
- ✅ 简单提示使用 `Message`
- ❌ 不要过度使用，避免干扰用户

## 性能优化

### 1. 表格性能

```vue
<!-- ✅ 大数据量使用虚拟滚动 -->
<a-table
  :data="largeData"
  :virtual-list-props="{ height: 400 }"
/>

<!-- ✅ 分页加载 -->
<a-table
  :data="tableData"
  :pagination="pagination"
  @page-change="handlePageChange"
/>

<!-- ❌ 避免：一次性加载所有数据 -->
<a-table :data="allData" /> <!-- 数据量大时性能差 -->
```

### 2. 按需加载

```typescript
// ✅ 推荐：自动导入已配置，无需手动按需加载
// vite 会自动处理 tree-shaking

// ❌ 避免：手动全局注册所有组件
import ArcoVue from '@arco-design/web-vue'
app.use(ArcoVue) // 不推荐
```

### 3. 表单优化

```vue
<script setup lang="ts">
// ✅ 使用 shallowRef 优化大表单
const form = shallowRef({
  field1: '',
  field2: '',
  // ... 很多字段
})

// ✅ 分步表单
const currentStep = ref(0)
</script>

<template>
  <a-steps :current="currentStep">
    <a-step>基本信息</a-step>
    <a-step>详细信息</a-step>
    <a-step>确认提交</a-step>
  </a-steps>
  
  <!-- 根据步骤显示不同表单 -->
</template>
```

## 类型安全

### 1. 导入类型

```typescript
// ✅ 推荐：使用 type 导入
import type { 
  TableColumnData, 
  FormInstance,
  SelectOption 
} from '@arco-design/web-vue'

// ✅ 定义接口
interface UserData {
  id: number
  name: string
  email: string
}

const columns: TableColumnData[] = [
  {
    title: '姓名',
    dataIndex: 'name'
  }
]

const options: SelectOption[] = [
  { label: '选项1', value: '1' },
  { label: '选项2', value: '2' }
]
```

### 2. 组件实例类型

```vue
<script setup lang="ts">
import type { FormInstance, TableInstance } from '@arco-design/web-vue'

const formRef = ref<FormInstance>()
const tableRef = ref<TableInstance>()

const handleValidate = async () => {
  const valid = await formRef.value?.validate()
  return valid
}

const handleReload = () => {
  tableRef.value?.reload()
}
</script>
```

## 样式定制

### 1. 使用主题

```typescript
// 项目已使用 @arco-themes/vue-tuboshi 主题
// 直接使用即可
```

### 2. CSS 变量

```css
/* ✅ 推荐：使用 CSS 变量 */
.custom-button {
  background-color: var(--primary-color);
  color: var(--color-text-1);
}

/* ✅ 覆盖组件样式 */
:deep(.arco-btn-primary) {
  background-color: #1890ff;
}
```

### 3. 使用 UnoCSS

```vue
<!-- ✅ 推荐：使用 UnoCSS 原子化样式 -->
<template>
  <div class="flex items-center justify-between p-4">
    <span class="text-lg font-bold">标题</span>
    <a-button type="primary">按钮</a-button>
  </div>
</template>
```

## 常见陷阱

### 1. 表单验证

```vue
<script setup lang="ts">
// ❌ 错误：忘记 await
const handleSubmit = () => {
  formRef.value?.validate() // 缺少 await
  // 直接提交，验证未生效
}

// ✅ 正确：
const handleSubmit = async () => {
  try {
    await formRef.value?.validate()
    // 验证通过，提交表单
  } catch (error) {
    // 验证失败
  }
}
</script>
```

### 2. v-model 绑定

```vue
<!-- ❌ 错误：直接修改 props -->
<a-input :model-value="props.value" @update:model-value="props.value = $event" />

<!-- ✅ 正确：使用 v-model 或 emit -->
<a-input v-model="localValue" />

<script setup lang="ts">
const props = defineProps<{ value: string }>()
const emit = defineEmits<{ 'update:value': [value: string] }>()

const localValue = computed({
  get: () => props.value,
  set: (val) => emit('update:value', val)
})
</script>
```

### 3. 表格 row-key

```vue
<!-- ❌ 错误：缺少 row-key -->
<a-table :data="tableData" />

<!-- ✅ 正确：设置 row-key -->
<a-table 
  :data="tableData" 
  :row-key="(record) => record.id"
/>
```

### 4. 异步加载

```vue
<script setup lang="ts">
// ❌ 错误：忘记处理加载状态
const loadData = async () => {
  const res = await api.getData()
  tableData.value = res.data
}

// ✅ 正确：处理加载状态
const loading = ref(false)
const loadData = async () => {
  loading.value = true
  try {
    const res = await api.getData()
    tableData.value = res.data
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <a-table :data="tableData" :loading="loading" />
</template>
```

### 5. 事件处理

```vue
<!-- ❌ 错误：忘记传递参数 -->
<a-table @page-change="handlePageChange" />

<script setup lang="ts">
const handlePageChange = () => {
  // 缺少 page 参数
}
</script>

<!-- ✅ 正确：正确传递参数 -->
<a-table @page-change="handlePageChange" />

<script setup lang="ts">
const handlePageChange = (page: number) => {
  pagination.current = page
  loadData()
}
</script>
```

## 总结

1. ✅ 使用自动导入，无需手动 import
2. ✅ 使用 TypeScript 类型确保类型安全
3. ✅ 遵循组件使用最佳实践
4. ✅ 处理加载状态和错误状态
5. ✅ 提供用户反馈（Message/Notification）
6. ✅ 注意性能优化
7. ❌ 避免常见陷阱

更多详细信息，请查看：
- [组件索引](./component-index.md)
- [官方文档](https://arco.design/vue/docs/start)
- [项目 AGENTS.md](../../../AGENTS.md)
