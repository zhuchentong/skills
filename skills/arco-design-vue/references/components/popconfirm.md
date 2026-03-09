# Popconfirm 气泡确认框

点击元素，弹出气泡确认框。

## 何时使用

需要用户确认操作时使用，承载内容和交互相对简单。

## 代码示例

### 基础用法

基础的确认用法。

```vue
<template>
  <a-popconfirm content="确定要删除吗？" @ok="handleOk">
    <a-button status="danger">删除</a-button>
  </a-popconfirm>
</template>

<script setup lang="ts">
function handleOk() {
  Message.success('点击了确定')
}
</script>
```

### 自定义按钮

自定义按钮文案和样式。

```vue
<template>
  <a-space>
    <a-popconfirm
      content="确定要删除吗？"
      ok-text="删除"
      cancel-text="取消"
      @ok="handleDelete"
    >
      <a-button status="danger">删除</a-button>
    </a-popconfirm>

    <a-popconfirm
      content="确定要提交吗？"
      ok-text="提交"
      cancel-text="再想想"
      type="success"
      @ok="handleSubmit"
    >
      <a-button type="primary">提交</a-button>
    </a-popconfirm>
  </a-space>
</template>
```

### 位置

支持多个弹出位置。

```vue
<template>
  <a-space>
    <a-popconfirm content="上方弹出" position="top">
      <a-button>Top</a-button>
    </a-popconfirm>

    <a-popconfirm content="下方弹出" position="bottom">
      <a-button>Bottom</a-button>
    </a-popconfirm>

    <a-popconfirm content="左侧弹出" position="left">
      <a-button>Left</a-button>
    </a-popconfirm>

    <a-popconfirm content="右侧弹出" position="right">
      <a-button>Right</a-button>
    </a-popconfirm>
  </a-space>
</template>
```

### 图标和类型

不同类型的确认框。

```vue
<template>
  <a-space>
    <a-popconfirm content="确定要删除吗？" type="warning">
      <a-button status="warning">警告</a-button>
    </a-popconfirm>

    <a-popconfirm content="操作成功！" type="success">
      <a-button status="success">成功</a-button>
    </a-popconfirm>

    <a-popconfirm content="确定要继续吗？" type="info">
      <a-button type="primary">信息</a-button>
    </a-popconfirm>

    <a-popconfirm content="这是一个危险操作！" type="error">
      <a-button status="danger">错误</a-button>
    </a-popconfirm>
  </a-space>
</template>
```

### 自定义内容

使用插槽自定义内容。

```vue
<template>
  <a-popconfirm>
    <a-button status="danger">删除</a-button>
    <template #content>
      <div>
        <p style="font-weight: 500; margin-bottom: 8px;">确定要删除此项吗？</p>
        <p style="color: var(--color-text-3); font-size: 12px;">删除后将无法恢复</p>
      </div>
    </template>
    <template #icon>
      <i class="icon-park-outline:close" style="color: rgb(var(--danger-6))" />
    </template>
  </a-popconfirm>
</template>
```

### 异步关闭

异步操作时显示加载状态。

```vue
<template>
  <a-popconfirm
    content="确定要提交吗？"
    :ok-loading="loading"
    @ok="handleOk"
    @cancel="handleCancel"
  >
    <a-button type="primary">提交</a-button>
  </a-popconfirm>
</template>

<script setup lang="ts">
let loading = $ref(false)

async function handleOk() {
  loading = true
  try {
    await new Promise(resolve => setTimeout(resolve, 2000))
    Message.success('提交成功')
  }
  finally {
    loading = false
  }
}

function handleCancel() {
  Message.info('已取消')
}
</script>
```

### 确认前验证

在确认前执行验证。

```vue
<template>
  <a-popconfirm
    content="确定要删除吗？"
    :on-before-ok="handleBeforeOk"
    @ok="handleOk"
  >
    <a-button status="danger">删除</a-button>
  </a-popconfirm>
</template>

<script setup lang="ts">
async function handleBeforeOk() {
  // 返回 false 阻止关闭
  // 返回 true 允许关闭
  const confirmed = await new Promise(resolve => {
    Modal.confirm({
      title: '二次确认',
      content: '此操作不可逆，确定继续？',
      onOk: () => resolve(true),
      onCancel: () => resolve(false),
    })
  })
  return confirmed
}

function handleOk() {
  Message.success('已删除')
}
</script>
```

## API

### Popconfirm Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| popup-visible / v-model:popup-visible | 是否显示 | `boolean` | `-` |
| default-popup-visible | 默认是否显示 | `boolean` | `false` |
| content | 内容 | `string` | `-` |
| position | 弹出位置 | `'top' \| 'tl' \| 'tr' \| 'bottom' \| 'bl' \| 'br' \| 'left' \| 'lt' \| 'lb' \| 'right' \| 'rt' \| 'rb'` | `'top'` |
| type | 类型 | `'info' \| 'success' \| 'warning' \| 'error'` | `'info'` |
| ok-text | 确认按钮文字 | `string` | `'确定'` |
| cancel-text | 取消按钮文字 | `string` | `'取消'` |
| ok-loading | 确认按钮加载状态 | `boolean` | `false` |
| ok-button-props | 确认按钮属性 | `ButtonProps` | `-` |
| cancel-button-props | 取消按钮属性 | `ButtonProps` | `-` |
| disabled | 是否禁用 | `boolean` | `false` |
| popup-container | 弹出层挂载的容器 | `string \| HTMLElement` | `-` |
| on-before-ok | 确认前的回调，返回 false 阻止关闭 | `() => boolean \| Promise<boolean>` | `-` |
| on-before-cancel | 取消前的回调，返回 false 阻止关闭 | `() => boolean \| Promise<boolean>` | `-` |

### Popconfirm Events

| 事件名 | 说明 | 回调参数 |
|--------|------|----------|
| ok | 点击确定按钮时触发 | - |
| cancel | 点击取消按钮时触发 | - |
| popup-visible-change | 显示状态改变时触发 | visible: `boolean` |

### Popconfirm Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| content | 内容 | - |
| icon | 图标 | - |
| default | 触发元素 | - |

## 最佳实践

### 1. 明确的确认文案

```vue
<!-- ✅ 推荐：明确告知后果 -->
<a-popconfirm content="删除后将无法恢复，确定要删除吗？">
  <a-button status="danger">删除</a-button>
</a-popconfirm>

<!-- ❌ 不推荐：模糊的文案 -->
<a-popconfirm content="确定吗？">
  <a-button status="danger">删除</a-button>
</a-popconfirm>
```

### 2. 合适的类型

```vue
<!-- ✅ 删除操作：使用 warning 或 error 类型 -->
<a-popconfirm content="确定要删除吗？" type="warning">
  <a-button status="danger">删除</a-button>
</a-popconfirm>

<!-- ✅ 提交操作：使用 success 类型 -->
<a-popconfirm content="确定要提交吗？" type="success">
  <a-button type="primary">提交</a-button>
</a-popconfirm>
```

### 3. 异步操作

```vue
<script setup lang="ts">
let loading = $ref(false)

async function handleOk() {
  loading = true
  try {
    await deleteItem()
    Message.success('删除成功')
  }
  catch (error) {
    Message.error('删除失败')
    return false // 阻止关闭
  }
  finally {
    loading = false
  }
}
</script>

<template>
  <a-popconfirm
    content="确定要删除吗？"
    :ok-loading="loading"
    @ok="handleOk"
  >
    <a-button status="danger">删除</a-button>
  </a-popconfirm>
</template>
```

### 4. 批量操作确认

```vue
<script setup lang="ts">
const selectedKeys = $ref<string[]>([])

function handleBatchDelete() {
  // 执行批量删除
}
</script>

<template>
  <a-popconfirm
    :content="`确定要删除选中的 ${selectedKeys.length} 项吗？`"
    @ok="handleBatchDelete"
  >
    <a-button
      status="danger"
      :disabled="selectedKeys.length === 0"
    >
      批量删除
    </a-button>
  </a-popconfirm>
</template>
```

## 常见问题

### 1. 如何在确认后执行异步操作？

```vue
<script setup lang="ts">
let loading = $ref(false)

async function handleOk() {
  loading = true
  try {
    await fetchData()
    Message.success('操作成功')
  }
  catch (error) {
    Message.error('操作失败')
  }
  finally {
    loading = false
  }
}
</script>

<template>
  <a-popconfirm
    content="确定执行操作吗？"
    :ok-loading="loading"
    @ok="handleOk"
  >
    <a-button>操作</a-button>
  </a-popconfirm>
</template>
```

### 2. 如何在确认前进行验证？

使用 `on-before-ok` 回调：

```vue
<script setup lang="ts">
async function handleBeforeOk() {
  // 执行验证逻辑
  const valid = await validateForm()
  if (!valid) {
    Message.error('验证失败')
    return false
  }
  return true
}
</script>

<template>
  <a-popconfirm
    content="确定要提交吗？"
    :on-before-ok="handleBeforeOk"
  >
    <a-button type="primary">提交</a-button>
  </a-popconfirm>
</template>
```

### 3. 如何手动控制显示/隐藏？

```vue
<script setup lang="ts">
let visible = $ref(false)

function showConfirm() {
  visible = true
}

function handleOk() {
  visible = false
}
</script>

<template>
  <a-button @click="showConfirm">显示确认</a-button>
  <a-popconfirm
    v-model:popup-visible="visible"
    content="确定吗？"
    @ok="handleOk"
  >
    <span></span>
  </a-popconfirm>
</template>
```

### 4. 如何自定义按钮样式？

```vue
<template>
  <a-popconfirm
    content="确定要删除吗？"
    type="error"
    :ok-button-props="{ status: 'danger' }"
    :cancel-button-props="{ type: 'outline' }"
  >
    <a-button status="danger">删除</a-button>
  </a-popconfirm>
</template>
```

## 与其他组件的配合

### 配合表格使用

```vue
<template>
  <a-table :data="data">
    <template #operation="{ record }">
      <a-space>
        <a-button type="text" size="small" @click="handleEdit(record)">
          编辑
        </a-button>
        <a-popconfirm
          content="确定要删除此记录吗？"
          type="warning"
          @ok="handleDelete(record)"
        >
          <a-button type="text" size="small" status="danger">删除</a-button>
        </a-popconfirm>
      </a-space>
    </template>
  </a-table>
</template>
```

### 配合下拉菜单使用

```vue
<template>
  <a-dropdown>
    <a-button>
      操作
      <i class="icon-park-outline:down" />
    </a-button>
    <template #content>
      <a-doption @click="handleEdit">编辑</a-doption>
      <a-popconfirm content="确定要删除吗？" @ok="handleDelete">
        <a-doption>删除</a-doption>
      </a-popconfirm>
    </template>
  </a-dropdown>
</template>
```

### 配合卡片使用

```vue
<template>
  <a-card title="项目名称">
    <template #extra>
      <a-space>
        <a-button type="text" size="small">编辑</a-button>
        <a-popconfirm content="确定要删除此项目吗？" type="warning">
          <a-button type="text" size="small" status="danger">删除</a-button>
        </a-popconfirm>
      </a-space>
    </template>
    <!-- 卡片内容 -->
  </a-card>
</template>
```
