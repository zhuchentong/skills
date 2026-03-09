# Modal 对话框组件

Modal 是最常用的反馈组件，用于展示需要用户确认或输入的信息。

## 目录

- [基础用法](#基础用法)
- [确认对话框](#确认对话框)
- [自定义内容](#自定义内容)
- [异步关闭](#异步关闭)
- [最佳实践](#最佳实践)
- [常见问题](#常见问题)

## 基础用法

### 简单对话框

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

### 带按钮的对话框

```vue
<template>
  <a-button @click="visible = true">打开对话框</a-button>
  
  <a-modal 
    v-model:visible="visible" 
    title="提示"
    @ok="handleOk"
    @cancel="handleCancel"
  >
    <p>确定要执行此操作吗？</p>
  </a-modal>
</template>

<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const visible = ref(false)

const handleOk = () => {
  Message.success('点击了确定')
}

const handleCancel = () => {
  Message.info('点击了取消')
}
</script>
```

## 确认对话框

### 基础确认

```vue
<script setup lang="ts">
import { Modal } from '@arco-design/web-vue'

const handleDelete = () => {
  Modal.confirm({
    title: '确认删除',
    content: '确定要删除这条记录吗？此操作不可恢复。',
    okText: '确定',
    cancelText: '取消',
    onOk: () => {
      // 执行删除操作
      console.log('删除成功')
    },
    onCancel: () => {
      console.log('取消删除')
    }
  })
}
</script>

<template>
  <a-button status="danger" @click="handleDelete">删除</a-button>
</template>
```

### 不同类型的确认

```vue
<script setup lang="ts">
import { Modal } from '@arco-design/web-vue'

// 信息提示
const showInfo = () => {
  Modal.info({
    title: '信息',
    content: '这是一条信息提示'
  })
}

// 成功提示
const showSuccess = () => {
  Modal.success({
    title: '成功',
    content: '操作成功'
  })
}

// 警告提示
const showWarning = () => {
  Modal.warning({
    title: '警告',
    content: '这是一条警告信息'
  })
}

// 错误提示
const showError = () => {
  Modal.error({
    title: '错误',
    content: '操作失败'
  })
}

// 确认对话框
const showConfirm = () => {
  Modal.confirm({
    title: '确认',
    content: '确定要执行此操作吗？',
    onOk: () => {
      console.log('确认')
    }
  })
}
</script>

<template>
  <a-space>
    <a-button @click="showInfo">信息</a-button>
    <a-button @click="showSuccess" status="success">成功</a-button>
    <a-button @click="showWarning" status="warning">警告</a-button>
    <a-button @click="showError" status="danger">错误</a-button>
    <a-button @click="showConfirm">确认</a-button>
  </a-space>
</template>
```

## 自定义内容

### 表单对话框

```vue
<template>
  <a-button @click="visible = true">添加用户</a-button>
  
  <a-modal 
    v-model:visible="visible" 
    title="添加用户"
    :width="600"
    @ok="handleOk"
    @cancel="handleCancel"
  >
    <a-form ref="formRef" :model="form" :rules="rules">
      <a-form-item field="name" label="姓名">
        <a-input v-model="form.name" placeholder="请输入姓名" />
      </a-form-item>
      
      <a-form-item field="email" label="邮箱">
        <a-input v-model="form.email" placeholder="请输入邮箱" />
      </a-form-item>
    </a-form>
  </a-modal>
</template>

<script setup lang="ts">
import type { FormInstance } from '@arco-design/web-vue'
import { Message } from '@arco-design/web-vue'

const visible = ref(false)
const formRef = ref<FormInstance>()

const form = reactive({
  name: '',
  email: ''
})

const rules = {
  name: [{ required: true, message: '请输入姓名' }],
  email: [
    { required: true, message: '请输入邮箱' },
    { type: 'email', message: '邮箱格式不正确' }
  ]
}

const handleOk = async () => {
  try {
    const valid = await formRef.value?.validate()
    if (valid) {
      // 提交数据
      console.log('提交数据', form)
      Message.success('添加成功')
      visible.value = false
      // 重置表单
      formRef.value?.resetFields()
    }
  } catch (error) {
    return false  // 阻止关闭
  }
}

const handleCancel = () => {
  formRef.value?.resetFields()
}
</script>
```

### 自定义底部

```vue
<template>
  <a-button @click="visible = true">打开对话框</a-button>
  
  <a-modal v-model:visible="visible" title="自定义底部">
    <p>对话框内容</p>
    
    <template #footer>
      <a-button @click="visible = false">取消</a-button>
      <a-button type="primary" @click="handleSave">保存草稿</a-button>
      <a-button type="primary" status="success" @click="handlePublish">
        发布
      </a-button>
    </template>
  </a-modal>
</template>

<script setup lang="ts">
const visible = ref(false)

const handleSave = () => {
  console.log('保存草稿')
  visible.value = false
}

const handlePublish = () => {
  console.log('发布')
  visible.value = false
}
</script>
```

## 异步关闭

### 异步操作

```vue
<template>
  <a-button @click="visible = true">提交</a-button>
  
  <a-modal 
    v-model:visible="visible" 
    title="提交确认"
    :ok-loading="loading"
    @ok="handleOk"
  >
    <p>确定要提交吗？</p>
  </a-modal>
</template>

<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const visible = ref(false)
const loading = ref(false)

const handleOk = async () => {
  loading.value = true
  try {
    // 模拟异步操作
    await new Promise(resolve => setTimeout(resolve, 2000))
    Message.success('提交成功')
    visible.value = false
  } catch (error) {
    Message.error('提交失败')
    return false  // 阻止关闭
  } finally {
    loading.value = false
  }
}
</script>
```

### 确认关闭

```vue
<template>
  <a-button @click="visible = true">编辑</a-button>
  
  <a-modal 
    v-model:visible="visible" 
    title="编辑信息"
    @before-close="handleBeforeClose"
  >
    <a-form :model="form">
      <a-form-item label="姓名">
        <a-input v-model="form.name" />
      </a-form-item>
    </a-form>
  </a-modal>
</template>

<script setup lang="ts">
import { Modal } from '@arco-design/web-vue'

const visible = ref(false)
const form = reactive({
  name: ''
})

const handleBeforeClose = (done: (closed: boolean) => void) => {
  // 如果有未保存的更改
  if (form.name) {
    Modal.confirm({
      title: '提示',
      content: '有未保存的更改，确定要关闭吗？',
      onOk: () => {
        done(true)  // 关闭对话框
      },
      onCancel: () => {
        done(false)  // 取消关闭
      }
    })
  } else {
    done(true)  // 直接关闭
  }
}
</script>
```

## 最佳实践

### 1. 使用 v-model:visible

```vue
<!-- ✅ 推荐 -->
<a-modal v-model:visible="visible">
  内容
</a-modal>

<!-- ❌ 避免 -->
<a-modal :visible="visible" @update:visible="visible = $event">
  内容
</a-modal>
```

### 2. 防止误关闭

```vue
<template>
  <a-modal 
    v-model:visible="visible"
    :mask-closable="false"  <!-- 点击遮罩不关闭 -->
    :closable="false"        <!-- 隐藏关闭按钮 -->
  >
    <p>重要操作，请仔细确认</p>
    
    <template #footer>
      <a-button @click="visible = false">取消</a-button>
      <a-button type="primary" @click="handleConfirm">确认</a-button>
    </template>
  </a-modal>
</template>
```

### 3. 表单对话框重置

```vue
<script setup lang="ts">
const visible = ref(false)
const form = reactive({ name: '' })

// 监听对话框打开
watch(visible, (val) => {
  if (val) {
    // 对话框打开时重置表单
    Object.assign(form, { name: '' })
    formRef.value?.clearValidate()
  }
})
</script>
```

### 4. 全屏对话框

```vue
<template>
  <a-modal 
    v-model:visible="visible"
    title="全屏对话框"
    fullscreen
  >
    <div style="height: 100vh; overflow: auto;">
      <!-- 大量内容 -->
    </div>
  </a-modal>
</template>
```

### 5. 居中显示

```vue
<template>
  <a-modal 
    v-model:visible="visible"
    title="居中对话框"
    :align-center="true"
  >
    <p>对话框会垂直居中显示</p>
  </a-modal>
</template>
```

## 常见问题

### 1. 对话框不居中

**问题**: 对话框显示在顶部

**解决**: 设置 align-center

```vue
<a-modal v-model:visible="visible" :align-center="true">
  内容
</a-modal>
```

### 2. 遮罩层无法点击

**问题**: 点击遮罩层对话框不关闭

**解决**: 设置 mask-closable

```vue
<a-modal v-model:visible="visible" :mask-closable="true">
  内容
</a-modal>
```

### 3. 表单验证后关闭

**问题**: 表单验证失败但对话框关闭了

**解决**: 在 onOk 中返回 false

```vue
<script setup lang="ts">
const handleOk = async () => {
  try {
    const valid = await formRef.value?.validate()
    if (valid) {
      // 验证通过
      visible.value = false
    } else {
      return false  // 阻止关闭
    }
  } catch (error) {
    return false  // 验证失败，阻止关闭
  }
}
</script>
```

### 4. 对话框数据残留

**问题**: 打开对话框显示上次的数据

**解决**: 在打开时重置数据

```vue
<script setup lang="ts">
const openModal = () => {
  // 重置数据
  Object.assign(form, initialForm)
  formRef.value?.clearValidate()
  visible.value = true
}
</script>
```

### 5. 动态内容高度变化

**问题**: 内容动态变化导致对话框位置不对

**解决**: 手动触发重绘

```vue
<script setup lang="ts">
const modalRef = ref()

watch(form, () => {
  // 内容变化后触发重绘
  nextTick(() => {
    modalRef.value?.resetPosition()
  })
})
</script>

<template>
  <a-modal ref="modalRef" v-model:visible="visible">
    <!-- 动态内容 -->
  </a-modal>
</template>
```

## 完整示例

```vue
<template>
  <a-space>
    <a-button type="primary" @click="handleAdd">添加</a-button>
    <a-button @click="handleEdit(selectedRow)" :disabled="!selectedRow">
      编辑
    </a-button>
    <a-button status="danger" @click="handleDelete(selectedRow)" 
              :disabled="!selectedRow">
      删除
    </a-button>
  </a-space>
  
  <a-modal
    v-model:visible="modalVisible"
    :title="modalTitle"
    :width="600"
    :ok-loading="loading"
    @ok="handleModalOk"
    @cancel="handleModalCancel"
  >
    <a-form
      ref="formRef"
      :model="form"
      :rules="rules"
      :label-col-props="{ span: 6 }"
      :wrapper-col-props="{ span: 18 }"
    >
      <a-form-item field="name" label="姓名">
        <a-input v-model="form.name" placeholder="请输入姓名" />
      </a-form-item>
      
      <a-form-item field="email" label="邮箱">
        <a-input v-model="form.email" placeholder="请输入邮箱" />
      </a-form-item>
      
      <a-form-item field="phone" label="手机号">
        <a-input v-model="form.phone" placeholder="请输入手机号" />
      </a-form-item>
      
      <a-form-item field="status" label="状态">
        <a-radio-group v-model="form.status">
          <a-radio :value="1">启用</a-radio>
          <a-radio :value="0">禁用</a-radio>
        </a-radio-group>
      </a-form-item>
    </a-form>
  </a-modal>
</template>

<script setup lang="ts">
import type { FormInstance } from '@arco-design/web-vue'
import { Message, Modal } from '@arco-design/web-vue'

interface User {
  id?: number
  name: string
  email: string
  phone: string
  status: number
}

const selectedRow = ref<User | null>(null)
const modalVisible = ref(false)
const modalTitle = ref('')
const loading = ref(false)
const formRef = ref<FormInstance>()

const initialForm: User = {
  name: '',
  email: '',
  phone: '',
  status: 1
}

const form = reactive<User>({ ...initialForm })

const rules = {
  name: [{ required: true, message: '请输入姓名' }],
  email: [
    { required: true, message: '请输入邮箱' },
    { type: 'email', message: '邮箱格式不正确' }
  ],
  phone: [
    { required: true, message: '请输入手机号' },
    { pattern: /^1[3-9]\d{9}$/, message: '手机号格式不正确' }
  ]
}

// 添加
const handleAdd = () => {
  modalTitle.value = '添加用户'
  Object.assign(form, initialForm)
  modalVisible.value = true
}

// 编辑
const handleEdit = (row: User | null) => {
  if (!row) return
  modalTitle.value = '编辑用户'
  Object.assign(form, row)
  modalVisible.value = true
}

// 删除
const handleDelete = (row: User | null) => {
  if (!row) return
  
  Modal.confirm({
    title: '确认删除',
    content: `确定要删除用户"${row.name}"吗？`,
    okText: '确定',
    cancelText: '取消',
    onOk: async () => {
      try {
        await api.deleteUser(row.id)
        Message.success('删除成功')
        selectedRow.value = null
        // 刷新列表
      } catch (error) {
        Message.error('删除失败')
      }
    }
  })
}

// 确认提交
const handleModalOk = async () => {
  try {
    const valid = await formRef.value?.validate()
    if (valid) {
      loading.value = true
      
      if (form.id) {
        // 编辑
        await api.updateUser(form)
        Message.success('更新成功')
      } else {
        // 添加
        await api.createUser(form)
        Message.success('添加成功')
      }
      
      modalVisible.value = false
      // 刷新列表
    }
  } catch (error) {
    Message.error('操作失败')
    return false
  } finally {
    loading.value = false
  }
}

// 取消
const handleModalCancel = () => {
  formRef.value?.resetFields()
}
</script>
```

## 相关资源

- [官方文档](https://arco.design/vue/component/modal)
- [Modal API](https://arco.design/vue/component/modal#API)
- [类型定义](../../../node_modules/@arco-design/web-vue/es/modal/interface.d.ts)
