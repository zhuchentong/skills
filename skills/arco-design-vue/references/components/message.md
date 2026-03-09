# Message 全局提示组件

Message 是最常用的反馈组件，用于显示操作结果提示。

## 目录

- [基础用法](#基础用法)
- [不同类型](#不同类型)
- [自定义配置](#自定义配置)
- [最佳实践](#最佳实践)
- [常见问题](#常见问题)

## 基础用法

### 简单提示

```vue
<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const showMessage = () => {
  Message.info('这是一条消息提示')
}
</script>

<template>
  <a-button @click="showMessage">显示消息</a-button>
</template>
```

### 在操作中使用

```vue
<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const handleSave = async () => {
  try {
    await saveData()
    Message.success('保存成功')
  } catch (error) {
    Message.error('保存失败')
  }
}
</script>
```

## 不同类型

### 基础类型

```vue
<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const showInfo = () => {
  Message.info('这是一条信息提示')
}

const showSuccess = () => {
  Message.success('操作成功')
}

const showWarning = () => {
  Message.warning('这是一条警告信息')
}

const showError = () => {
  Message.error('操作失败')
}

const showLoading = () => {
  Message.loading('正在加载中...')
}
</script>

<template>
  <a-space>
    <a-button @click="showInfo">信息</a-button>
    <a-button @click="showSuccess" status="success">成功</a-button>
    <a-button @click="showWarning" status="warning">警告</a-button>
    <a-button @click="showError" status="danger">错误</a-button>
    <a-button @click="showLoading">加载</a-button>
  </a-space>
</template>
```

### 方法说明

| 方法 | 说明 | 用途 |
|------|------|------|
| `Message.info()` | 信息提示 | 普通信息提示 |
| `Message.success()` | 成功提示 | 操作成功时使用 |
| `Message.warning()` | 警告提示 | 需要注意的信息 |
| `Message.error()` | 错误提示 | 操作失败时使用 |
| `Message.loading()` | 加载提示 | 加载过程中使用 |

## 自定义配置

### 基础配置

```vue
<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const showCustomMessage = () => {
  Message.success({
    content: '操作成功',
    duration: 5000,        // 显示时长（毫秒）
    closable: true,        // 显示关闭按钮
    resetOnHover: true     // 鼠标悬停时重置计时器
  })
}
</script>
```

### 完整配置

```vue
<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const showMessage = () => {
  Message.info({
    content: '这是一条自定义消息',
    duration: 3000,           // 3秒后自动关闭
    closable: true,           // 显示关闭按钮
    resetOnHover: true,       // 悬停时重置计时
    showIcon: true,           // 显示图标
    icon: () => h(IconInfo),  // 自定义图标
    id: 'custom-message',     // 唯一ID，用于更新或关闭
    onClose: () => {          // 关闭回调
      console.log('消息已关闭')
    }
  })
}
</script>
```

### 全局配置

```typescript
// main.ts
import { createApp } from 'vue'
import App from './App.vue'
import ArcoVue from '@arco-design/web-vue'

const app = createApp(App)

app.use(ArcoVue, {
  // 全局配置 Message
  message: {
    maxCount: 3,          // 最多显示3条
    duration: 3000,       // 默认3秒关闭
    top: '50px'           // 距离顶部50px
  }
})
```

## 最佳实践

### 1. 操作反馈

```vue
<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

// 保存操作
const handleSave = async () => {
  try {
    await saveData()
    Message.success('保存成功')
  } catch (error) {
    Message.error('保存失败，请重试')
  }
}

// 删除操作
const handleDelete = async () => {
  try {
    await deleteData()
    Message.success('删除成功')
  } catch (error) {
    Message.error('删除失败，请重试')
  }
}

// 提交操作
const handleSubmit = async () => {
  try {
    await submitForm()
    Message.success('提交成功')
  } catch (error) {
    Message.error('提交失败，请检查表单')
  }
}
</script>
```

### 2. 异步操作

```vue
<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const handleAsyncOperation = async () => {
  // 显示加载提示
  const loadingMessage = Message.loading({
    content: '正在处理中...',
    duration: 0  // 不自动关闭
  })
  
  try {
    await asyncOperation()
    
    // 关闭加载提示
    loadingMessage.close()
    
    // 显示成功提示
    Message.success('处理完成')
  } catch (error) {
    // 关闭加载提示
    loadingMessage.close()
    
    // 显示错误提示
    Message.error('处理失败')
  }
}
</script>
```

### 3. 表单验证

```vue
<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const handleValidate = async () => {
  try {
    const valid = await formRef.value?.validate()
    if (valid) {
      Message.success('验证通过')
    }
  } catch (error) {
    Message.error('表单验证失败，请检查输入')
  }
}
</script>
```

### 4. 批量操作

```vue
<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const handleBatchOperation = async () => {
  const selectedItems = getSelectedItems()
  
  if (selectedItems.length === 0) {
    Message.warning('请至少选择一项')
    return
  }
  
  try {
    await batchProcess(selectedItems)
    Message.success(`成功处理 ${selectedItems.length} 项`)
  } catch (error) {
    Message.error('批量处理失败')
  }
}
</script>
```

### 5. 条件提示

```vue
<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const handleSave = async () => {
  if (!form.name) {
    Message.warning('请输入姓名')
    return
  }
  
  if (!form.email) {
    Message.warning('请输入邮箱')
    return
  }
  
  try {
    await saveData(form)
    Message.success('保存成功')
  } catch (error) {
    Message.error('保存失败')
  }
}
</script>
```

### 6. 防止重复提示

```vue
<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const handleSave = async () => {
  try {
    await saveData()
    
    // 使用唯一ID，防止重复提示
    Message.success({
      content: '保存成功',
      id: 'save-success'
    })
  } catch (error) {
    Message.error({
      content: '保存失败',
      id: 'save-error'
    })
  }
}
</script>
```

## 常见问题

### 1. 提示框位置不对

**问题**: Message 显示位置不正确

**解决**: 配置全局位置

```typescript
// main.ts
app.use(ArcoVue, {
  message: {
    top: '100px'  // 设置距离顶部的位置
  }
})
```

### 2. 提示框太多

**问题**: 同时显示太多提示框

**解决**: 限制最大显示数量

```typescript
// main.ts
app.use(ArcoVue, {
  message: {
    maxCount: 3  // 最多显示3条
  }
})
```

### 3. 提示框不关闭

**问题**: 设置了 duration: 0 后不知道如何关闭

**解决**: 使用返回的 close 方法

```vue
<script setup lang="ts">
const message = Message.loading({
  content: '加载中...',
  duration: 0
})

// 手动关闭
const closeMessage = () => {
  message.close()
}
</script>
```

### 4. 提示内容太长

**问题**: 提示内容过长显示不全

**解决**: 缩短内容或使用 Notification

```vue
<script setup lang="ts">
import { Notification } from '@arco-design/web-vue'

// 内容较长时使用 Notification
Notification.success({
  title: '操作成功',
  content: '这是一条很长的成功消息内容，使用 Notification 可以更好地展示...'
})
</script>
```

### 5. 提示框闪烁

**问题**: 快速操作导致提示框闪烁

**解决**: 使用唯一ID

```vue
<script setup lang="ts">
// 使用相同的ID，新的会替换旧的
Message.success({
  content: '操作成功',
  id: 'operation-message'
})
</script>
```

## 完整示例

```vue
<template>
  <div class="demo-container">
    <a-space direction="vertical" :size="16">
      <!-- 基础类型 -->
      <a-space>
        <a-button @click="showInfo">信息</a-button>
        <a-button @click="showSuccess">成功</a-button>
        <a-button @click="showWarning">警告</a-button>
        <a-button @click="showError">错误</a-button>
        <a-button @click="showLoading">加载</a-button>
      </a-space>
      
      <!-- 自定义配置 -->
      <a-space>
        <a-button @click="showClosable">可关闭</a-button>
        <a-button @click="showLongDuration">长时长</a-button>
        <a-button @click="showCustomIcon">自定义图标</a-button>
      </a-space>
      
      <!-- 实际应用 -->
      <a-space>
        <a-button type="primary" @click="handleSave">保存</a-button>
        <a-button @click="handleBatchDelete">批量删除</a-button>
        <a-button @click="handleExport">导出数据</a-button>
      </a-space>
    </a-space>
  </div>
</template>

<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

// 基础类型
const showInfo = () => Message.info('这是一条信息提示')
const showSuccess = () => Message.success('操作成功')
const showWarning = () => Message.warning('这是一条警告信息')
const showError = () => Message.error('操作失败')
const showLoading = () => Message.loading('加载中...')

// 自定义配置
const showClosable = () => {
  Message.info({
    content: '可以手动关闭的提示',
    closable: true,
    duration: 0
  })
}

const showLongDuration = () => {
  Message.success({
    content: '这条消息会显示10秒',
    duration: 10000
  })
}

const showCustomIcon = () => {
  Message.info({
    content: '自定义图标',
    icon: () => h('span', { style: { marginRight: '8px' } }, '🎉')
  })
}

// 实际应用
const handleSave = async () => {
  try {
    // 模拟保存
    await new Promise(resolve => setTimeout(resolve, 1000))
    Message.success('保存成功')
  } catch (error) {
    Message.error('保存失败，请重试')
  }
}

const handleBatchDelete = async () => {
  const selectedCount = 5
  
  if (selectedCount === 0) {
    Message.warning('请先选择要删除的数据')
    return
  }
  
  try {
    await new Promise(resolve => setTimeout(resolve, 1000))
    Message.success(`成功删除 ${selectedCount} 条数据`)
  } catch (error) {
    Message.error('批量删除失败')
  }
}

const handleExport = async () => {
  const loadingMessage = Message.loading({
    content: '正在导出数据...',
    duration: 0
  })
  
  try {
    await new Promise(resolve => setTimeout(resolve, 2000))
    loadingMessage.close()
    Message.success('导出成功')
  } catch (error) {
    loadingMessage.close()
    Message.error('导出失败')
  }
}
</script>

<style scoped>
.demo-container {
  padding: 20px;
}
</style>
```

## Message vs Notification

| 特性 | Message | Notification |
|------|---------|--------------|
| 位置 | 顶部居中 | 右上角 |
| 用途 | 简短提示 | 详细通知 |
| 内容 | 单行文本 | 可包含标题和内容 |
| 图标 | 支持 | 支持 |
| 关闭 | 自动/手动 | 自动/手动 |
| 示例 | "保存成功" | "您有一条新消息" |

## 相关资源

- [官方文档](https://arco.design/vue/component/message)
- [Message API](https://arco.design/vue/component/message#API)
- [类型定义](../../../node_modules/@arco-design/web-vue/es/message/interface.d.ts)
