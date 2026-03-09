# FormRender 使用示例

## 目录

- [基础示例](#基础示例)
  - [简单表单](#简单表单)
  - [带验证的表单](#带验证的表单)
  - [搜索表单](#搜索表单)
- [高级功能](#高级功能)
  - [动态显隐](#动态显隐)
  - [异步选项加载](#异步选项加载)
  - [自动提交](#自动提交)
  - [折叠模式](#折叠模式)
- [与 table-render 集成](#与-table-render-集成)
- [完整示例](#完整示例)

## 基础示例

### 简单表单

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
    key: 'email',
    title: '邮箱',
    render: r => r.input({ placeholder: '请输入邮箱' })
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
  <FormRender
    :form="form"
    searchable
    @submit="handleSubmit"
  />
</template>
```

### 带验证的表单

```vue
<script setup lang="ts">
import { defineForm, FormRender } from '@gopowerteam/form-render'
import type { FieldRule } from '@arco-design/web-vue'

interface RegisterForm {
  name: string
  email: string
  password: string
  confirmPassword: string
}

const form = defineForm<RegisterForm>([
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
  },
  {
    key: 'password',
    title: '密码',
    rule: [
      { required: true, message: '请输入密码' },
      { minLength: 6, message: '密码至少6位' }
    ],
    render: r => r.input({ type: 'password', placeholder: '请输入密码' })
  },
  {
    key: 'confirmPassword',
    title: '确认密码',
    rule: [
      { required: true, message: '请确认密码' },
      {
        validator: (value, callback) => {
          // 需要通过 formRef 访问表单数据
          if (value !== formData.value.password) {
            callback('两次密码不一致')
          } else {
            callback()
          }
        }
      }
    ],
    render: r => r.input({ type: 'password', placeholder: '请确认密码' })
  }
])

const formData = ref({})

const handleSubmit = (data: RegisterForm) => {
  console.log('提交数据:', data)
}
</script>

<template>
  <FormRender
    v-model="formData"
    :form="form"
    submitable
    @submit="handleSubmit"
  />
</template>
```

### 搜索表单

```vue
<script setup lang="ts">
import { defineForm, FormRender } from '@gopowerteam/form-render'

const STATUS_OPTIONS = new Map([
  ['1', '启用'],
  ['0', '禁用']
])

const form = defineForm([
  {
    key: 'keyword',
    title: '关键词',
    hideLabel: true,
    render: r => r.input({
      placeholder: '请输入关键词',
      clearable: true,
      autoSubmit: true
    })
  },
  {
    key: 'status',
    title: '状态',
    hideLabel: true,
    render: r => r.select({
      options: STATUS_OPTIONS,
      clearable: true,
      autoSubmit: true
    })
  },
  {
    key: 'dateRange',
    title: '日期范围',
    hideLabel: true,
    collapsed: true,
    render: r => r.dateRange()
  }
])

const handleSearch = (data: any) => {
  console.log('搜索条件:', data)
  // 执行搜索逻辑
}
</script>

<template>
  <FormRender
    :form="form"
    submitable
    @submit="handleSubmit"
  />
</template>
```

## 与 modal-render 集成

### 创建表单弹窗

```vue
<script setup lang="ts">
import { useModal } from '@gopowerteam/modal-render'
import { defineForm, FormRender } from '@gopowerteam/form-render'
import { useRequest } from 'virtual:request'
import type { CreateEmployeeRequest } from '@/http/dso-service/models'

const modal = useModal()
const employeeService = useRequest(({ DsoService }) => DsoService.EmployeeService)

const form = defineForm<CreateEmployeeRequest>([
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
  },
  {
    key: 'phone',
    title: '手机号',
    rule: [
      { required: true, message: '请输入手机号' },
      { match: /^1[3-9]\d{9}$/, message: '手机号格式不正确' }
    ],
    render: r => r.input({ placeholder: '请输入手机号' })
  }
])

const handleCreate = () => {
  const formModal = modal.open(FormRender, {
    name: 'form',
    columns: 1,
    footer: true,
    form,
    onSubmit: async (data) => {
      try {
        await employeeService.createEmployee(data)
        Message.success('创建成功')
        formModal.close()
      } catch (error) {
        Message.error(error instanceof Error ? error.message : '创建失败')
      }
    }
  }, {
    title: '创建员工',
    footer: true,
    form: 'form'
  })
}
</script>

<template>
  <AButton type="primary" @click="handleCreate">
    新建员工
  </AButton>
</template>
```

### 编辑表单弹窗

```vue
<script setup lang="ts">
import { useModal } from '@gopowerteam/modal-render'
import { defineForm, FormRender } from '@gopowerteam/form-render'
import { useRequest } from 'virtual:request'
import type { EmployeeResponse, UpdateEmployeeRequest } from '@/http/dso-service/models'

const modal = useModal()
const employeeService = useRequest(({ DsoService }) => DsoService.EmployeeService)

const form = defineForm<UpdateEmployeeRequest>([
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
  },
  {
    key: 'phone',
    title: '手机号',
    render: r => r.input()
  }
])

const handleEdit = (record: EmployeeResponse) => {
  const formModal = modal.open(FormRender, {
    name: 'form',
    columns: 1,
    footer: true,
    form,
    value: record, // 传入待编辑的数据
    onSubmit: async (data) => {
      try {
        await employeeService.updateEmployee(data)
        Message.success('更新成功')
        formModal.close()
      } catch (error) {
        Message.error(error instanceof Error ? error.message : '更新失败')
      }
    }
  }, {
    title: '编辑员工',
    footer: true,
    form: 'form'
  })
}
</script>
```

### 结合 table-render 使用

在表格操作中使用 modal + FormRender：

```vue
<script setup lang="ts">
import { useModal } from '@gopowerteam/modal-render'
import { defineForm, FormRender } from '@gopowerteam/form-render'
import { defineColumns, defineTableLoad, useTable, TableRender } from '@gopowerteam/table-render'
import { useRequest } from 'virtual:request'
import type { EmployeeResponse, CreateEmployeeRequest, UpdateEmployeeRequest } from '@/http/dso-service/models'

const modal = useModal()
const employeeService = useRequest(({ DsoService }) => DsoService.EmployeeService)
const table = useTable('employee-table')

// 搜索表单
const searchForm = defineForm([
  {
    key: 'keyword',
    title: '关键词',
    hideLabel: true,
    render: r => r.input({ placeholder: '搜索员工', autoSubmit: true })
  }
])

// 编辑表单
const editForm = defineForm<UpdateEmployeeRequest>([
  { key: 'name', title: '姓名', rule: [{ required: true }], render: r => r.input() },
  { key: 'email', title: '邮箱', render: r => r.input() },
  { key: 'phone', title: '手机号', render: r => r.input() }
])

// 表格列
const columns = defineColumns([
  { key: 'name', title: '姓名' },
  { key: 'email', title: '邮箱' },
  { key: 'phone', title: '手机号' },
  {
    key: 'actions',
    title: '操作',
    render: r => r.button([
      { content: '编辑', onClick: record => handleEdit(record) },
      { content: '删除', confirm: true, onClick: record => handleDelete(record) }
    ])
  }
])

// 数据加载
const dataLoad = defineTableLoad(({ form, page, sort, update }) =>
  employeeService.queryEmployee(form, [page!, sort!].filter(Boolean))
    .then(({ content }) => update(content!))
)

// 新建
const handleCreate = () => {
  const formModal = modal.open(FormRender, {
    name: 'form',
    columns: 1,
    footer: true,
    form: editForm,
    onSubmit: async (data) => {
      await employeeService.createEmployee(data as CreateEmployeeRequest)
      Message.success('创建成功')
      table.value.reload()
      formModal.close()
    }
  }, {
    title: '创建员工',
    footer: true,
    form: 'form'
  })
}

// 编辑
const handleEdit = (record: EmployeeResponse) => {
  const formModal = modal.open(FormRender, {
    name: 'form',
    columns: 1,
    footer: true,
    form: editForm,
    value: record,
    onSubmit: async (data) => {
      await employeeService.updateEmployee(data)
      Message.success('更新成功')
      table.value.reload()
      formModal.close()
    }
  }, {
    title: '编辑员工',
    footer: true,
    form: 'form'
  })
}

// 删除
const handleDelete = async (record: EmployeeResponse) => {
  await employeeService.deleteEmployee([record.id])
  Message.success('删除成功')
  table.value.reload()
}
</script>

<template>
  <PageContainer>
    <div class="p-4">
      <div class="mb-4">
        <AButton type="primary" @click="handleCreate">
          新建员工
        </AButton>
      </div>

      <TableRender
        row-key="id"
        :form="searchForm"
        :columns="columns"
        :data-load="dataLoad"
        searchable
        pageable
      />
    </div>
  </PageContainer>
</template>
```

```

## 高级功能

### 动态显隐

基于表单数据动态控制字段显隐：

```vue
<script setup lang="ts">
import { defineForm, FormRender } from '@gopowerteam/form-render'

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
    rule: [{ required: true, message: '请输入公司名称' }],
    render: r => r.input()
  },
  {
    key: 'idCard',
    title: '身份证号',
    visiable: (data) => data.type === 'personal',
    render: r => r.input()
  }
])

const handleSubmit = (data: any) => {
  console.log('表单数据:', data)
}
</script>

<template>
  <FormRender
    :form="form"
    submitable
    @submit="handleSubmit"
  />
</template>
```

### 异步选项加载

支持 Promise 形式的异步选项：

```vue
<script setup lang="ts">
import { defineForm, FormRender } from '@gopowerteam/form-render'

// 模拟 API 请求
const fetchOptions = () => {
  return new Promise<Map<string, string>>((resolve) => {
    setTimeout(() => {
      resolve(new Map([
        ['1', '选项1'],
        ['2', '选项2'],
        ['3', '选项3']
      ]))
    }, 1000)
  })
}

const form = defineForm([
  {
    key: 'category',
    title: '分类',
    render: r => r.select({
      options: fetchOptions,
      cache: true  // 开启缓存，避免重复请求
    })
  }
])

const handleSubmit = (data: any) => {
  console.log('表单数据:', data)
}
</script>

<template>
  <FormRender
    :form="form"
    submitable
    @submit="handleSubmit"
  />
</template>
```

### 自动提交

字段值变化后自动触发表单提交：

```vue
<script setup lang="ts">
import { defineForm, FormRender } from '@gopowerteam/form-render'

const form = defineForm([
  {
    key: 'keyword',
    title: '关键词',
    render: r => r.input({ autoSubmit: true })
  },
  {
    key: 'status',
    title: '状态',
    render: r => r.select({
      options: new Map([['1', '启用'], ['0', '禁用']]),
      autoSubmit: true  // 选择后立即提交
    })
  },
  {
    key: 'dateRange',
    title: '日期范围',
    render: r => r.dateRange({ autoSubmit: true })
  }
])

const handleSubmit = (data: any) => {
  console.log('自动提交:', data)
  // 执行搜索或其他逻辑
}
</script>

<template>
  <FormRender
    :form="form"
    searchable
    @submit="handleSubmit"
  />
</template>
```

### 折叠模式

#### append 模式（默认）

```vue
<script setup lang="ts">
import { defineForm, FormRender } from '@gopowerteam/form-render'

const form = defineForm([
  { key: 'keyword', title: '关键词', render: r => r.input() },
  { key: 'status', title: '状态', render: r => r.select({ options: new Map() }) },
  // 以下字段默认折叠
  { key: 'dateRange', title: '日期范围', collapsed: true, render: r => r.dateRange() },
  { key: 'category', title: '分类', collapsed: true, render: r => r.select({ options: new Map() }) }
])

const handleSubmit = (data: any) => {
  console.log('表单数据:', data)
}
</script>

<template>
  <FormRender
    :form="form"
    collapsed-mode="append"
    searchable
    @submit="handleSubmit"
  />
</template>
```

#### dialog 模式

```vue
<script setup lang="ts">
import { defineForm, FormRender } from '@gopowerteam/form-render'

const form = defineForm([
  { key: 'keyword', title: '关键词', render: r => r.input() },
  { key: 'status', title: '状态', render: r => r.select({ options: new Map() }) },
  // 以下字段在弹窗中显示
  {
    key: 'dateRange',
    title: '日期范围',
    collapsed: true,
    group: ['时间筛选'],
    render: r => r.dateRange()
  },
  {
    key: 'category',
    title: '分类',
    collapsed: true,
    group: ['分类筛选'],
    render: r => r.select({ options: new Map() })
  }
])

const handleSubmit = (data: any) => {
  console.log('表单数据:', data)
}
</script>

<template>
  <FormRender
    :form="form"
    collapsed-mode="dialog"
    :collapsed-dialog-columns="2"
    :show-form-result="true"
    searchable
    @submit="handleSubmit"
  />
</template>
```

## 与 table-render 集成

`form-render` 可以与 `@gopowerteam/table-render` 配合使用，作为表格的搜索表单：

```vue
<script setup lang="ts">
import { defineForm } from '@gopowerteam/form-render'
import { defineColumns, defineTableLoad, useTable, TableRender } from '@gopowerteam/table-render'

// 定义搜索表单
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
      clearable: true,
      autoSubmit: true
    })
  },
  {
    key: 'dateRange',
    title: '日期',
    hideLabel: true,
    collapsed: true,
    render: r => r.dateRange()
  }
])

// 定义表格列
const columns = defineColumns([
  { key: 'name', title: '名称' },
  { key: 'status', title: '状态' },
  { key: 'createdAt', title: '创建时间' }
])

// 定义数据加载
const table = useTable('tableRef')
const onTableLoad = defineTableLoad(async ({ form, update, page }) => {
  const res = await fetch('/api/list', {
    method: 'POST',
    body: JSON.stringify({ ...form, page })
  })
  const data = await res.json()
  update(data.list)
  page.total = data.total
})
</script>

<template>
  <TableRender
    ref="tableRef"
    :form="form"
    :form-options="{ minWidth: 300 }"
    :columns="columns"
    :data-load="onTableLoad"
    collapsable
    pageable
    searchable
  />
</template>
```

## 完整示例

### 使用 useForm 获取表单实例

```vue
<script setup lang="ts">
import { defineForm, FormRender, useForm } from '@gopowerteam/form-render'

const form = defineForm([
  { key: 'name', title: '姓名', render: r => r.input() },
  { key: 'status', title: '状态', render: r => r.select({ options: new Map() }) }
])

const formRef = useForm('myForm')

const updateName = () => {
  formRef.value.updateFormField('name', '新名字')
}

const getFormData = () => {
  console.log(formRef.value.formSource)
}

const validateForm = async () => {
  try {
    await formRef.value.validate()
    console.log('验证通过')
  } catch (errors) {
    console.log('验证失败:', errors)
  }
}

const resetForm = () => {
  formRef.value.reset()
}
</script>

<template>
  <div>
    <FormRender ref="myForm" :form="form" searchable />
    <div class="mt-4 flex gap-2">
      <AButton @click="updateName">更新姓名</AButton>
      <AButton @click="getFormData">获取数据</AButton>
      <AButton @click="validateForm">验证表单</AButton>
      <AButton @click="resetForm">重置表单</AButton>
    </div>
  </div>
</template>
```

### 使用 TypeScript 泛型

```vue
<script setup lang="ts">
import { defineForm, FormRender } from '@gopowerteam/form-render'

interface UserFormData {
  name: string
  email: string
  age: number
  status: string
}

// 使用泛型获得完整的类型提示
const form = defineForm<UserFormData>([
  {
    key: 'name',  // 类型为 'name' | 'email' | 'age' | 'status'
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
  },
  {
    key: 'age',
    title: '年龄',
    render: r => r.input({ type: 'number' })
  },
  {
    key: 'status',
    title: '状态',
    render: r => r.select({
      options: new Map([['1', '启用'], ['0', '禁用']])
    })
  }
])

const handleSubmit = (data: UserFormData) => {
  // data 类型为 UserFormData
  console.log('表单数据:', data)
}
</script>

<template>
  <FormRender
    :form="form"
    submitable
    @submit="handleSubmit"
  />
</template>
```
