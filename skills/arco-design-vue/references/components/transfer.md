# Transfer 数据穿梭框

双栏穿梭选择框。

## 何时使用

- 需要在两个栏之间移动元素，完成选择。

## 代码示例

### 基础用法

基础穿梭框。

```vue
<script setup lang="ts">
const data = Array.from({ length: 20 }, (_, i) => ({
  value: `${i + 1}`,
  label: `选项 ${i + 1}`,
}))

const value = $ref(['1', '2', '3'])
</script>

<template>
  <a-transfer v-model="value" :data="data" />
</template>
```

### 搜索

支持搜索。

```vue
<script setup lang="ts">
const data = Array.from({ length: 20 }, (_, i) => ({
  value: `${i + 1}`,
  label: `选项 ${i + 1}`,
}))

const value = $ref([])

function filter(inputValue: string, option: any) {
  return option.label.includes(inputValue)
}
</script>

<template>
  <a-transfer
    v-model="value"
    :data="data"
    :show-search="true"
    :filter="filter"
  />
</template>
```

### 自定义标题

自定义标题。

```vue
<script setup lang="ts">
const data = [
  { value: '1', label: '选项 1' },
  { value: '2', label: '选项 2' },
]

const value = $ref([])
</script>

<template>
  <a-transfer
    v-model="value"
    :data="data"
    :title="['源列表', '目标列表']"
  />
</template>
```

### 单向

单向移动。

```vue
<script setup lang="ts">
const data = [
  { value: '1', label: '选项 1' },
  { value: '2', label: '选项 2' },
]

const value = $ref([])
</script>

<template>
  <a-transfer v-model="value" :data="data" one-way />
</template>
```

### 简单模式

简单模式。

```vue
<script setup lang="ts">
const data = [
  { value: '1', label: '选项 1' },
  { value: '2', label: '选项 2' },
]

const value = $ref([])
</script>

<template>
  <a-transfer v-model="value" :data="data" simple />
</template>
```

### 自定义渲染

自定义渲染项目。

```vue
<script setup lang="ts">
const data = [
  { value: '1', label: '选项 1', description: '描述 1' },
  { value: '2', label: '选项 2', description: '描述 2' },
]

const value = $ref([])
</script>

<template>
  <a-transfer v-model="value" :data="data">
    <template #item="{ label, description }">
      <div>
        <div>{{ label }}</div>
        <div class="text-sm text-gray-500">{{ description }}</div>
      </div>
    </template>
  </a-transfer>
</template>
```

## API

### Transfer Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| model-value / v-model | 绑定值 | `string[]` | `[]` |
| data | 数据源 | `TransferItem[]` | `[]` |
| disabled | 是否禁用 | `boolean` | `false` |
| simple | 是否开启简单模式 | `boolean` | `false` |
| one-way | 是否开启单向模式 | `boolean` | `false` |
| show-search | 是否显示搜索框 | `boolean` | `false` |
| show-select-all | 是否显示全选按钮 | `boolean` | `true` |
| title | 标题 | `string[]` | `['源列表', '目标列表']` |
| placeholder | 搜索框占位符 | `string[]` | `-` |
| not-found-content | 列表为空时显示的内容 | `string[]` | `-` |
| list-style | 列表样式 | `CSSProperties` | `-` |
| filter | 筛选函数 | `(inputValue: string, option: TransferItem) => boolean` | `-` |

### Transfer Events

| 事件名 | 说明 | 回调参数 |
|--------|------|----------|
| change | 选项改变时触发 | value: `string[]` |
| search | 搜索时触发 | direction: `'source' \| 'target'`, value: `string` |
| select | 选择时触发 | direction: `'source' \| 'target'`, selectedKeys: `string[]` |

### TransferItem

```typescript
interface TransferItem {
  value: string
  label: string
  disabled?: boolean
}
```

### Transfer Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| source-title | 源列表标题 | - |
| target-title | 目标列表标题 | - |
| item | 列表项 | item: `TransferItem` |
| empty | 空列表 | - |

## 最佳实践

### 1. 角色分配

```vue
<script setup lang="ts">
const users = [
  { value: '1', label: '张三' },
  { value: '2', label: '李四' },
  { value: '3', label: '王五' },
]

const selectedUsers = $ref([])

function handleSave() {
  console.log('已分配用户:', selectedUsers)
  Message.success('保存成功')
}
</script>

<template>
  <div>
    <a-transfer
      v-model="selectedUsers"
      :data="users"
      :title="['可选用户', '已分配用户']"
      show-search
    />
    <a-button type="primary" class="mt-4" @click="handleSave">保存</a-button>
  </div>
</template>
```

### 2. 权限分配

```vue
<script setup lang="ts">
const permissions = [
  { value: 'read', label: '读取权限' },
  { value: 'write', label: '写入权限' },
  { value: 'delete', label: '删除权限' },
  { value: 'admin', label: '管理员权限' },
]

const selectedPermissions = $ref(['read'])
</script>

<template>
  <a-form-item label="权限分配">
    <a-transfer
      v-model="selectedPermissions"
      :data="permissions"
      :title="['可分配权限', '已分配权限']"
    />
  </a-form-item>
</template>
```

### 3. 标签选择

```vue
<script setup lang="ts">
const tags = [
  { value: '1', label: '标签 1' },
  { value: '2', label: '标签 2' },
  { value: '3', label: '标签 3' },
]

const selectedTags = $ref([])

function filter(inputValue: string, option: any) {
  return option.label.toLowerCase().includes(inputValue.toLowerCase())
}
</script>

<template>
  <a-form-item label="选择标签">
    <a-transfer
      v-model="selectedTags"
      :data="tags"
      show-search
      :filter="filter"
      :title="['可选标签', '已选标签']"
    />
  </a-form-item>
</template>
```

### 4. 部门成员

```vue
<script setup lang="ts">
const members = [
  { value: '1', label: '张三', department: '技术部' },
  { value: '2', label: '李四', department: '产品部' },
  { value: '3', label: '王五', department: '技术部' },
]

const selectedMembers = $ref([])
</script>

<template>
  <a-transfer v-model="selectedMembers" :data="members" :title="['所有成员', '项目成员']">
    <template #item="{ label, department }">
      <div>
        <div>{{ label }}</div>
        <div class="text-sm text-gray-500">{{ department }}</div>
      </div>
    </template>
  </a-transfer>
</template>
```

## 常见问题

### 1. 如何限制最大选择数量？

```vue
<script setup lang="ts">
const value = $ref([])

function handleChange(newValue: string[]) {
  if (newValue.length > 5) {
    Message.warning('最多只能选择 5 项')
    return
  }
  value.value = newValue
}
</script>

<template>
  <a-transfer :model-value="value" @change="handleChange" />
</template>
```

### 2. 如何自定义空状态？

```vue
<template>
  <a-transfer>
    <template #empty>
      <a-empty description="暂无数据" />
    </template>
  </a-transfer>
</template>
```

### 3. 如何禁用某个选项？

```vue
<script setup lang="ts">
const data = [
  { value: '1', label: '可用选项' },
  { value: '2', label: '禁用选项', disabled: true },
]
</script>

<template>
  <a-transfer :data="data" />
</template>
```

### 4. 如何自定义搜索逻辑？

```vue
<script setup lang="ts">
function filter(inputValue: string, option: any) {
  return option.label.includes(inputValue) || option.value.includes(inputValue)
}
</script>

<template>
  <a-transfer :filter="filter" show-search />
</template>
```

## 与其他组件的配合

### 配合表单使用

```vue
<script setup lang="ts">
const form = $ref({
  users: [],
  permissions: [],
})

const users = [
  { value: '1', label: '用户 1' },
  { value: '2', label: '用户 2' },
]

const permissions = [
  { value: 'read', label: '读取' },
  { value: 'write', label: '写入' },
]

function handleSubmit() {
  console.log('提交:', form)
  Message.success('提交成功')
}
</script>

<template>
  <a-form :model="form" layout="vertical">
    <a-form-item label="选择用户">
      <a-transfer v-model="form.users" :data="users" />
    </a-form-item>
    <a-form-item label="分配权限">
      <a-transfer v-model="form.permissions" :data="permissions" />
    </a-form-item>
    <a-form-item>
      <a-button type="primary" @click="handleSubmit">提交</a-button>
    </a-form-item>
  </a-form>
</template>
```

### 配合卡片使用

```vue
<script setup lang="ts">
const data = [
  { value: '1', label: '选项 1' },
  { value: '2', label: '选项 2' },
]

const value = $ref([])
</script>

<template>
  <a-card title="数据穿梭">
    <a-transfer v-model="value" :data="data" />
  </a-card>
</template>
```

### 配合模态框使用

```vue
<script setup lang="ts">
let visible = $ref(false)
const selectedItems = $ref([])

const data = [
  { value: '1', label: '选项 1' },
  { value: '2', label: '选项 2' },
]

function handleOk() {
  Message.success(`已选择 ${selectedItems.length} 项`)
  visible.value = false
}
</script>

<template>
  <a-button @click="visible = true">选择项目</a-button>
  
  <a-modal v-model:visible="visible" title="选择项目" @ok="handleOk" width="800px">
    <a-transfer v-model="selectedItems" :data="data" />
  </a-modal>
</template>
```
