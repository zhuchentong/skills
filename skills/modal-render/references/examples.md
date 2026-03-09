# 完整示例

本文档包含所有 modal-render 的完整示例代码。

## 目录

- [示例 1: 基础对话框](#示例-1-基础对话框)
- [示例 2: 抽屉模式](#示例-2-抽屉模式)
- [示例 3: 表单提交](#示例-3-表单提交)
- [示例 4: 确认对话框](#示例-4-确认对话框)
- [示例 5: 自定义底部按钮](#示例-5-自定义底部按钮)
- [示例 6: Loading 状态](#示例-6-loading-状态)
- [示例 7: 嵌套模态框](#示例-7-嵌套模态框)
- [示例 8: 图片预览](#示例-8-图片预览)
- [示例 9: 底部操作面板](#示例-9-底部操作面板)

---

## 示例 1: 基础对话框

```vue
<!-- ParentComponent.vue -->
<script setup lang="ts">
const modal = useModal()

function openDialog() {
  const instance = modal.open(
    MyDialogContent,
    { content: 'Hello World' },
    {
      mode: 'dialog',
      title: '基础对话框',
      footer: true,
      submitText: '提交',
      onOk({ close }) {
        console.log('确认')
        close()
      },
      onCancel() {
        console.log('取消')
      },
      bodyStyle: {
        padding: '20px',
      },
    },
  )

  instance.then((data) => {
    console.log('返回数据:', data)
  })
}
</script>

<template>
  <AButton @click="openDialog">打开对话框</AButton>
</template>
```

---

## 示例 2: 抽屉模式

```vue
<script setup lang="ts">
const modal = useModal()

function openDrawer() {
  modal.open(
    MyDrawerContent,
    {},
    {
      mode: 'drawer',
      position: 'right',
      title: '右侧抽屉',
      footer: true,
      width: 600,
    },
  )
}
</script>

<template>
  <AButton @click="openDrawer">打开抽屉</AButton>
</template>
```

---

## 示例 3: 表单提交

### 调用方

```vue
<!-- ParentComponent.vue -->
<script setup lang="ts">
const modal = useModal()

function openUserForm() {
  modal.open(
    UserForm,
    {},
    {
      title: '编辑用户',
      footer: true,
      form: 'userForm',
      width: 600,
      onOk({ close }) {
        // 触发 form 提交,会调用 onSubmit 回调
        // 实际关闭在 onSubmit 中处理
      },
    },
  )
}
</script>

<template>
  <AButton @click="openUserForm">编辑用户</AButton>
</template>
```

### 表单组件

```vue
<!-- UserForm.vue -->
<script setup lang="ts">
import type { FieldRule } from '@arco-design/web-vue'
import { onSubmit } from '@gopowerteam/modal-render'
import { reactive } from 'vue'

const formModel = reactive({
  name: '',
  email: '',
})

const formRules: Record<string, FieldRule> = {
  name: { required: true, message: '姓名不能为空' },
  email: [
    { required: true, message: '邮箱不能为空' },
    { type: 'email', message: '请输入正确的邮箱格式' },
  ],
}

// 监听提交事件
onSubmit((modal) => {
  modal.showLoading()
  // 模拟提交
  setTimeout(() => {
    modal.close(formModel)
  }, 1000)
})
</script>

<template>
  <AForm :model="formModel" name="userForm" :rules="formRules">
    <AFormItem field="name" label="姓名">
      <AInput v-model="formModel.name" />
    </AFormItem>
    <AFormItem field="email" label="邮箱">
      <AInput v-model="formModel.email" />
    </AFormItem>
  </AForm>
</template>
```

---

## 示例 4: 确认对话框

```vue
<script setup lang="ts">
const modal = useModal()

async function handleDelete() {
  const confirmed = await modal.confirm({
    title: '删除确认',
    content: '确定要删除此项目吗? 此操作不可恢复。',
    async onOk() {
      await deleteItem()
    },
  })

  if (confirmed) {
    console.log('已删除')
  }
}
</script>

<template>
  <AButton status="danger" @click="handleDelete">删除</AButton>
</template>
```

---

## 示例 5: 自定义底部按钮

### 调用方

```vue
<script setup lang="ts">
const modal = useModal()

function openCustomFooter() {
  modal.open(
    CustomFooterContent,
    {},
    {
      title: '自定义底部',
      footer: false, // 隐藏默认底部
    },
  )
}
</script>
```

### 自定义底部组件

```vue
<!-- CustomFooterContent.vue -->
<script setup lang="ts">
const modal = useModal()

function handleSave() {
  // 保存逻辑
  modal.close({ saved: true })
}

function handleCancel() {
  modal.close()
}
</script>

<template>
  <div>
    <p>内容区域</p>
    <ModalFooter>
      <AButton @click="handleCancel">取消</AButton>
      <AButton type="primary" @click="handleSave">保存</AButton>
    </ModalFooter>
  </div>
</template>
```

---

## 示例 6: Loading 状态

```vue
<script setup lang="ts">
const modal = useModal()

async function openWithLoading() {
  const hideLoading = modal.showLoading({ text: '加载中...' })

  try {
    await fetchData()
    modal.open(MyComponent, {}, { title: '数据已加载' })
  }
  finally {
    hideLoading()
  }
}
</script>
```

---

## 示例 7: 嵌套模态框

### 第一层模态框

```vue
<!-- FirstModal.vue -->
<script setup lang="ts">
const modal = useModal()

function openNested() {
  modal.open(SecondModal, {}, { title: '嵌套弹窗' })
}
</script>

<template>
  <div>
    <p>第一个模态框</p>
    <AButton @click="openNested">打开嵌套</AButton>
  </div>
</template>
```

---

## 示例 8: 图片预览

项目实际用法示例:

```vue
<script setup lang="ts">
const modal = useModal()

function openImagePreview() {
  modal.open(
    ImagePreview,
    {
      current: imageUrl,
      files: [{ url: imageUrl, thumbnailUrl: thumbnailUrl }],
    },
    {
      title: '预览',
      mode: 'dialog',
      footer: false,
      fullscreen: true,
      bodyStyle: {
        padding: 0,
      },
    },
  )
}
</script>
```

---

## 示例 9: 底部操作面板

移动端常用的底部操作面板 (Action Sheet):

```vue
<script setup lang="ts">
const modal = useModal()

async function showActionSheet() {
  const selected = await modal.open(
    ActionSheetComponent,
    {
      actions: [
        { label: '拍照', value: 'camera' },
        { label: '从相册选择', value: 'gallery' },
        { label: '取消', value: 'cancel' },
      ],
    },
    {
      mode: 'drawer',
      position: 'bottom',
      header: false,
      footer: false,
      maskClosable: true,
      bodyStyle: { padding: 0 },
    },
  )

  console.log('选择:', selected)
}
</script>
```

### ActionSheetComponent 实现

```tsx
import type { FunctionalComponent } from 'vue'

interface ActionSheetActionItem {
  label: string
  value: string | number
  description?: string
}

const ActionSheetComponent: FunctionalComponent<{ actions: ActionSheetActionItem[] }> = (props) => {
  const modal = useModal()

  function onClick(item: ActionSheetActionItem) {
    modal.close(item.value)
  }

  return (
    <div class="bg-gray-100 space-y-2">
      <div class="actions space-y-1">
        {props.actions.map(item => (
          <div
            class="bg-#fff py-15px text-center space-y-1 active:bg-gray-100"
            onClick={() => onClick(item)}
          >
            <div class="text-#333">{item.label}</div>
            {item.description && <div class="text-10px text-#999">{item.description}</div>}
          </div>
        ))}
      </div>
    </div>
  )
}
```

---

## 示例 10: TSX 调用方式

### 场景 1: 简单成功提示

```vue
<script setup lang="ts">
const modal = useModal()

function showSuccess() {
  modal.open(
    <div class="text-center py-8">
      <div class="text-green-500 text-48px mb-4">✓</div>
      <div class="text-lg font-bold mb-2">操作成功</div>
      <div class="text-gray-500">您的请求已成功处理</div>
    </div>,
    {},
    {
      title: '成功',
      footer: false,
      width: 400
    }
  )
}
</script>

<template>
  <AButton type="primary" @click="showSuccess">显示成功提示</AButton>
</template>
```

### 场景 2: 确认对话框

```vue
<script setup lang="ts">
const modal = useModal()

function confirmDelete(itemName: string) {
  const instance = modal.open(
    <div class="p-4">
      <div class="flex items-start space-x-3">
        <div class="text-orange-500 text-24px">⚠️</div>
        <div>
          <div class="font-bold mb-2">确认删除</div>
          <div class="text-gray-600">
            您确定要删除 "<span class="text-primary">{itemName}</span>" 吗？此操作不可撤销。
          </div>
        </div>
      </div>
    </div>,
    {},
    {
      title: '删除确认',
      footer: true,
      submitText: '确认删除',
      cancelText: '取消',
      width: 450,
      onOk({ close }) {
        close(true)
      }
    }
  )

  instance.then((confirmed) => {
    if (confirmed) {
      // 执行删除操作
      console.log('删除:', itemName)
    }
  })
}
</script>
```

### 场景 3: 简单详情展示

```vue
<script setup lang="ts">
import type { EmployeeResponse } from '@/http/dso-service/models'

const modal = useModal()

function showEmployeeDetail(record: EmployeeResponse) {
  modal.open(
    <div class="p-4 space-y-3">
      <div class="flex items-center space-x-3 mb-4">
        <AAvatar size={40}>{record.name[0]}</AAvatar>
        <div>
          <div class="font-bold text-lg">{record.name}</div>
          <div class="text-gray-500">{record.jobNumber}</div>
        </div>
      </div>
      <ADivider />
      <ASpace direction="vertical" fill>
        <div class="flex justify-between">
          <span class="text-gray-600">邮箱：</span>
          <span>{record.email}</span>
        </div>
        <div class="flex justify-between">
          <span class="text-gray-600">手机号：</span>
          <span>{record.phone}</span>
        </div>
        <div class="flex justify-between">
          <span class="text-gray-600">部门：</span>
          <span>{record.department}</span>
        </div>
        <div class="flex justify-between">
          <span class="text-gray-600">状态：</span>
          <ATag color={record.status === '1' ? 'green' : 'red'}>
            {record.status === '1' ? '在职' : '离职'}
          </ATag>
        </div>
      </ASpace>
    </div>,
    {},
    {
      title: '员工详情',
      footer: true,
      width: 500
    }
  )
}
</script>
```

### 场景 4: 结合表格操作（推荐创建独立组件）

当内容较复杂时，建议创建独立的组件文件：

**创建组件文件**：

```vue
<!-- src/components/EmployeeDetail.vue -->
<script setup lang="ts">
import type { EmployeeResponse } from '@/http/dso-service/models'

interface Props {
  employee: EmployeeResponse
}

const props = defineProps<Props>()
const modal = useModal()
</script>

<template>
  <div class="p-4 space-y-3">
    <div class="flex items-center space-x-3 mb-4">
      <AAvatar :size="48">{{ employee.name[0] }}</AAvatar>
      <div>
        <div class="font-bold text-lg">{{ employee.name }}</div>
        <div class="text-gray-500 text-sm">{{ employee.jobNumber }}</div>
      </div>
    </div>
    <ADivider />
    <ASpace direction="vertical" fill class="w-full">
      <div class="flex justify-between">
        <span class="text-gray-600">邮箱</span>
        <span>{{ employee.email }}</span>
      </div>
      <div class="flex justify-between">
        <span class="text-gray-600">手机号</span>
        <span>{{ employee.phone }}</span>
      </div>
      <div class="flex justify-between">
        <span class="text-gray-600">部门</span>
        <span>{{ employee.department }}</span>
      </div>
      <div class="flex justify-between">
        <span class="text-gray-600">入职日期</span>
        <span>{{ employee.joinDate }}</span>
      </div>
    </ASpace>
    <div class="flex justify-end space-x-2 mt-4">
      <AButton @click="modal.close()">关闭</AButton>
      <AButton type="primary" @click="modal.close({ action: 'edit', employee })">
        编辑
      </AButton>
    </div>
  </div>
</template>
```

**在页面中使用**：

```vue
<script setup lang="ts">
import EmployeeDetail from '@/components/EmployeeDetail.vue'
import { defineColumns, defineTableLoad, useTable, TableRender } from '@gopowerteam/table-render'

const modal = useModal()
const table = useTable('employee-table')

const columns = defineColumns([
  { key: 'name', title: '姓名' },
  { key: 'email', title: '邮箱' },
  { key: 'phone', title: '手机号' },
  {
    key: 'actions',
    title: '操作',
    render: r => r.button([
      { content: '查看', onClick: record => handleView(record) },
      { content: '删除', confirm: true, onClick: record => handleDelete(record) }
    ])
  }
])

function handleView(record: EmployeeResponse) {
  const instance = modal.open(
    EmployeeDetail,
    { employee: record },
    { title: '员工详情', width: 500 }
  )

  instance.then((result) => {
    if (result?.action === 'edit') {
      handleEdit(result.employee)
    }
  })
}

async function handleDelete(record: EmployeeResponse) {
  const confirmed = await modal.open(
    <div class="p-4">
      <div class="flex items-start space-x-3">
        <div class="text-red-500 text-24px">🗑️</div>
        <div>
          <div class="font-bold mb-2">确认删除</div>
          <div class="text-gray-600">
            确定要删除员工 "<span class="text-primary font-bold">{record.name}</span>" 吗？
          </div>
        </div>
      </div>
    </div>,
    {},
    {
      title: '删除确认',
      footer: true,
      submitText: '确认删除',
      submitTextProps: { status: 'danger' },
      width: 450,
      onOk({ close }) {
        close(true)
      }
    }
  )

  if (confirmed) {
    await employeeService.deleteEmployee([record.id])
    Message.success('删除成功')
    table.value.reload()
  }
}
</script>

<template>
  <PageContainer>
    <TableRender
      row-key="id"
      :columns="columns"
      :data-load="dataLoad"
      pageable
    />
  </PageContainer>
</template>
```

### 最佳实践总结

1. **简单提示**：直接使用 JSX，代码简洁
2. **简单确认**：直接使用 JSX，快速实现
3. **简单详情**：直接使用 JSX，但注意行数控制
4. **复杂内容**：创建独立的 .vue 或 .tsx 组件
5. **可复用组件**：始终创建独立组件文件
6. **表单操作**：使用 FormRender 组件
