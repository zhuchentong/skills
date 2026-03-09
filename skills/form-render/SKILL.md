---
name: form-render
description: 使用 @gopowerteam/form-render 组件库创建声明式表单。当需要创建表单、搜索表单、动态表单、表单验证、字段联动时使用。支持 Vue 3 Composition API 和 TypeScript，提供类型安全的表单配置。触发关键词：表单、form、搜索表单、动态表单、表单验证、defineForm、FormRender
---

# FormRender 使用指南

## 快速开始

### 基础用法

使用 `defineForm` 定义表单配置，`FormRender` 组件渲染表单：

```vue
<script setup lang="ts">
import { defineForm, FormRender } from '@gopowerteam/form-render'

interface UserForm {
  name: string
  email: string
  status: string
}

const form = defineForm<UserForm>([
  {
    key: 'name',
    title: '姓名',
    render: r => r.input({ placeholder: '请输入姓名', clearable: true })
  },
  {
    key: 'status',
    title: '状态',
    render: r => r.select({
      options: new Map([['1', '启用'], ['0', '禁用']]),
      clearable: true
    })
  }
])

const handleSubmit = (data: UserForm) => {
  console.log('表单数据:', data)
}
</script>

<template>
  <FormRender :form="form" searchable @submit="handleSubmit" />
</template>
```

## 核心概念

### defineForm 配置函数

`defineForm` 是类型安全的表单配置函数，支持泛型参数：

```typescript
interface User {
  name: string
  age: number
}

const form = defineForm<User>([
  {
    key: 'name',  // 自动推导为 'name' | 'age'
    title: '姓名',
    render: r => r.input()
  },
  {
    key: 'age',
    title: '年龄',
    render: r => r.input({ type: 'number' })
  }
])
```

### 字段类型

所有字段通过 `render` 函数配置，使用 `r` 对象的渲染方法：

| 类型 | 方法 | 常用场景 |
|------|------|----------|
| 输入框 | `r.input()` | 文本/数字输入 |
| 选择器 | `r.select()` | 单选/多选下拉 |
| 树选择 | `r.treeSelect()` | 树形数据选择 |
| 级联选择 | `r.cascader()` | 级联数据选择 |
| 单选框 | `r.radio()` | 单选按钮组 |
| 开关 | `r.switch()` | 布尔切换 |
| 日期 | `r.date()` | 日期/时间选择 |
| 日期范围 | `r.dateRange()` | 日期区间选择 |
| 金额 | `r.currency()` | 金额输入（支持单位转换） |
| 自定义 | `r.render()` | 完全自定义字段 |

### 获取 Render 方法类型

如需查看各 render 方法的详细参数类型，可访问：

```
node_modules/@gopowerteam/form-render/dist/es/form-items
```

该目录包含所有渲染器的 TypeScript 类型定义，例如：
- `render-input-item.d.ts` - 输入框参数类型
- `render-select-item.d.ts` - 选择器参数类型
- `render-tree-select-item.d.ts` - 树选择参数类型
- `render-cascader-item.d.ts` - 级联选择参数类型

### FormItemOptions 配置

每个表单字段支持以下配置：

```typescript
{
  key: 'fieldName',           // 字段键名（必填）
  title: '字段标签',           // 字段标签（必填）
  default: '',                // 默认值，支持函数
  render: r => r.input(),     // 渲染函数（必填）
  rule: [],                   // 验证规则
  visiable: true,             // 条件显隐
  collapsed: false,           // 折叠状态下隐藏
  span: 1,                    // 网格跨列数
  hideLabel: false,           // 隐藏字段标签
  group: [],                  // 分组（dialog 模式）
  mode: 'component'           // 显示模式
}
```

## 常用模式

### 搜索表单

使用 `searchable` 属性创建搜索表单：

```vue
<script setup lang="ts">
const form = defineForm([
  {
    key: 'keyword',
    title: '关键词',
    hideLabel: true,
    render: r => r.input({
      placeholder: '请输入关键词',
      clearable: true,
      autoSubmit: true  // 输入后自动提交
    })
  },
  {
    key: 'status',
    title: '状态',
    hideLabel: true,
    render: r => r.select({
      options: new Map([['1', '启用'], ['0', '禁用']]),
      clearable: true,
      autoSubmit: true
    })
  }
])
</script>

<template>
  <FormRender :form="form" searchable @submit="handleSearch" />
</template>
```

### 表单验证

使用 Arco Design 的 `FieldRule` 进行验证：

```typescript
const form = defineForm([
  {
    key: 'name',
    title: '姓名',
    rule: [{ required: true, message: '请输入姓名' }],
    render: r => r.input()
  },
  {
    key: 'email',
    title: '邮箱',
    rule: [
      { required: true, message: '请输入邮箱' },
      { type: 'email', message: '邮箱格式不正确' }
    ],
    render: r => r.input()
  }
])
```

### 动态显隐

基于表单数据动态控制字段显隐：

```typescript
const form = defineForm([
  {
    key: 'type',
    title: '类型',
    render: r => r.radio({
      type: 'button',
      options: new Map([['personal', '个人'], ['company', '企业']])
    })
  },
  {
    key: 'companyName',
    title: '公司名称',
    visiable: (data) => data.type === 'company',
    render: r => r.input()
  }
])
```

### 异步选项

支持 Promise 形式的异步选项加载：

```typescript
const fetchOptions = () => {
  return Promise.resolve(new Map([['a', '选项A'], ['b', '选项B']]))
}

const form = defineForm([
  {
    key: 'category',
    title: '分类',
    render: r => r.select({
      options: fetchOptions,
      cache: true  // 开启缓存
    })
  }
])
```

### 折叠模式

对于字段较多的表单，使用折叠模式提升用户体验：

```vue
<script setup lang="ts">
const form = defineForm([
  { key: 'keyword', title: '关键词', render: r => r.input() },
  { key: 'status', title: '状态', render: r => r.select({ options: new Map() }) },
  // 以下字段默认折叠
  { key: 'dateRange', title: '日期范围', collapsed: true, render: r => r.dateRange() }
])
</script>

<template>
  <!-- append 模式：在原位置展开 -->
  <FormRender :form="form" collapsed-mode="append" searchable />
  
  <!-- dialog 模式：在弹窗中显示 -->
  <FormRender :form="form" collapsed-mode="dialog" searchable />
</template>
```

### 使用 useForm Hook

通过 `useForm` 获取表单实例的引用：

```vue
<script setup lang="ts">
import { useForm } from '@gopowerteam/form-render'

const formRef = useForm('myForm')

const updateName = () => {
  formRef.value.updateFormField('name', '新值')
}

const getFormData = () => {
  console.log(formRef.value.formSource)
}

const validateForm = async () => {
  await formRef.value.validate()
}

const resetForm = () => {
  formRef.value.reset()
}
</script>

<template>
  <FormRender ref="myForm" :form="form" searchable />
  <AButton @click="updateName">更新姓名</AButton>
  <AButton @click="validateForm">验证</AButton>
  <AButton @click="resetForm">重置</AButton>
</template>
```

## 与 table-render 集成

作为表格的搜索表单使用：

```vue
<script setup lang="ts">
import { defineForm } from '@gopowerteam/form-render'
import { defineColumns, defineTableLoad, useTable, TableRender } from '@gopowerteam/table-render'

const form = defineForm([
  {
    key: 'keyword',
    title: '关键词',
    hideLabel: true,
    render: r => r.input({ placeholder: '请输入关键词', autoSubmit: true })
  },
  {
    key: 'status',
    title: '状态',
    hideLabel: true,
    render: r => r.select({
      options: new Map([['1', '启用'], ['0', '禁用']]),
      autoSubmit: true
    })
  }
])

const columns = defineColumns([
  { key: 'name', title: '名称' },
  { key: 'status', title: '状态' }
])

const table = useTable('tableRef')
const onTableLoad = defineTableLoad(async ({ form, update, page }) => {
  // 加载数据
})
</script>

<template>
  <TableRender
    ref="tableRef"
    :form="form"
    :columns="columns"
    :data-load="onTableLoad"
    searchable
    pageable
  />
</template>
```

## 与 modal-render 集成

FormRender 可以与 `@gopowerteam/modal-render` 配合使用，在弹窗中展示表单：

### 简单的表单创建

使用 `modal.open` 打开 FormRender，适合创建新数据的场景：

```vue
<script setup lang="ts">
import { useModal } from '@gopowerteam/modal-render'
import { defineForm, FormRender } from '@gopowerteam/form-render'

const modal = useModal()

const form = defineForm([
  {
    key: 'name',
    title: '姓名',
    rule: [{ required: true, message: '请输入姓名' }],
    render: r => r.input({ placeholder: '请输入姓名' })
  },
  {
    key: 'email',
    title: '邮箱',
    rule: [
      { required: true, message: '请输入邮箱' },
      { type: 'email', message: '邮箱格式不正确' }
    ],
    render: r => r.input({ placeholder: '请输入邮箱' })
  }
])

const handleCreate = () => {
  const formModal = modal.open(FormRender, {
    name: 'form',
    columns: 1,
    footer: true,
    form,
    onSubmit: (data) => {
      // data 为提交的表单数据
      // TODO: 执行创建操作
      Message.success('提交成功')
      formModal.close()
    }
  }, {
    title: '弹窗标题 - 创建',
    footer: true,
    form: 'form'
  })
}
</script>

<template>
  <AButton type="primary" @click="handleCreate">
    新建
  </AButton>
</template>
```

### 编辑表单

传入 `value` 属性初始化表单数据，适合编辑场景：

```vue
<script setup lang="ts">
import { useModal } from '@gopowerteam/modal-render'
import { defineForm, FormRender } from '@gopowerteam/form-render'
import type { EmployeeResponse } from '@/http/dso-service/models'

const modal = useModal()

const form = defineForm([
  {
    key: 'name',
    title: '姓名',
    rule: [{ required: true, message: '请输入姓名' }],
    render: r => r.input()
  },
  {
    key: 'email',
    title: '邮箱',
    rule: [
      { required: true, message: '请输入邮箱' },
      { type: 'email', message: '邮箱格式不正确' }
    ],
    render: r => r.input()
  }
])

const handleEdit = (record: EmployeeResponse) => {
  const formModal = modal.open(FormRender, {
    name: 'form',
    columns: 1,
    footer: true,
    form,
    value: record, // 待编辑的表单数据
    onSubmit: (data) => {
      // data 为提交的表单数据
      // TODO: 执行更新操作
      Message.success('提交成功')
      formModal.close()
    }
  }, {
    title: '弹窗标题 - 编辑',
    footer: true,
    form: 'form'
  })
}
</script>
```

### 关键配置说明

- **name**: FormRender 的表单名称，用于与 modal 的 `form` 属性关联
- **columns**: 表单列数（1-3）
- **footer**: FormRender 内部是否显示底部按钮
- **form**: 表单配置对象（defineForm 的返回值）
- **value**: 初始表单数据（编辑场景）
- **onSubmit**: 表单提交回调，接收表单数据
- **modal options**: 
  - `title`: 弹窗标题
  - `footer: true`: 显示弹窗底部按钮
  - `form: 'form'`: 关联 FormRender 的 name

> **重要**: modal options 的 `form` 属性必须与 FormRender 的 `name` 属性一致，才能正确触发表单提交。

## 详细参考

- **API 参考**: 查看 [api-reference.md](references/api-reference.md) 了解所有字段类型、配置选项和方法
- **使用示例**: 查看 [examples.md](references/examples.md) 了解更多实际使用场景和完整示例

## 最佳实践

1. **使用 TypeScript 泛型**: 始终使用泛型参数获得类型提示
2. **提取选项配置**: 将复杂的选项配置提取为常量
3. **合理使用 autoSubmit**: 在搜索表单中对常用筛选条件开启自动提交
4. **使用 hideLabel**: 搜索表单中可以隐藏标签以节省空间
5. **异步选项使用缓存**: 避免重复请求相同的选项数据
6. **合理使用折叠模式**: 对于字段较多的表单，使用折叠模式提升用户体验
