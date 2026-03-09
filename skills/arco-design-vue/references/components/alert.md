# Alert 警告提示

警告提示，展现需要关注的信息。

## 何时使用

- 当某个页面需要向用户显示警告的信息时。
- 非浮层的静态展现形式，始终展现，不会自动消失，用户可以点击关闭。

## 代码示例

### 基础用法

包含标题、描述信息和操作。

```vue
<template>
  <a-space direction="vertical" fill>
    <a-alert>这是一个信息提示</a-alert>
    <a-alert type="success">这是一个成功提示</a-alert>
    <a-alert type="warning">这是一个警告提示</a-alert>
    <a-alert type="error">这是一个错误提示</a-alert>
  </a-space>
</template>
```

### 带标题的警告

显示标题的警告。

```vue
<template>
  <a-space direction="vertical" fill>
    <a-alert title="信息提示">这里是信息提示的详细内容</a-alert>
    <a-alert type="success" title="成功提示">这里是成功提示的详细内容</a-alert>
    <a-alert type="warning" title="警告提示">这里是警告提示的详细内容</a-alert>
    <a-alert type="error" title="错误提示">这里是错误提示的详细内容</a-alert>
  </a-space>
</template>
```

### 可关闭的警告

显示关闭按钮的警告。

```vue
<template>
  <a-space direction="vertical" fill>
    <a-alert closable>这是一个可关闭的提示</a-alert>
    <a-alert type="success" closable>这是一个可关闭的成功提示</a-alert>
    <a-alert type="warning" closable>这是一个可关闭的警告提示</a-alert>
    <a-alert type="error" closable>这是一个可关闭的错误提示</a-alert>
  </a-space>
</template>
```

### 关闭时的回调

点击关闭按钮时的回调。

```vue
<template>
  <a-alert closable @close="handleClose">这是一个可关闭的提示</a-alert>
</template>

<script setup lang="ts">
function handleClose() {
  Message.info('点击了关闭按钮')
}
</script>
```

### 图标

自定义图标。

```vue
<template>
  <a-space direction="vertical" fill>
    <a-alert type="success" title="成功提示">
      <template #icon><i class="icon-park-outline:check-one" /></template>
      操作成功完成
    </a-alert>
    <a-alert type="warning" title="警告提示">
      <template #icon><i class="icon-park-outline:caution" /></template>
      请注意检查输入
    </a-alert>
    <a-alert type="error" title="错误提示">
      <template #icon><i class="icon-park-outline:close-one" /></template>
      操作失败，请重试
    </a-alert>
  </a-space>
</template>
```

### 隐藏图标

不显示图标的警告。

```vue
<template>
  <a-alert :show-icon="false">这是一个没有图标的提示</a-alert>
</template>
```

### 操作按钮

在警告中添加操作按钮。

```vue
<template>
  <a-alert title="警告提示" closable>
    <template #action>
      <a-button type="text" size="small">详情</a-button>
      <a-button type="text" size="small">忽略</a-button>
    </template>
    当前服务器负载过高，可能会影响系统性能。
  </a-alert>
</template>
```

### 居中

文字居中显示。

```vue
<template>
  <a-alert center>这是一个居中的提示</a-alert>
</template>
```

### 不同尺寸

提供小、中、大三种尺寸。

```vue
<template>
  <a-space direction="vertical" fill>
    <a-alert size="small">小尺寸提示</a-alert>
    <a-alert size="medium">中等尺寸提示</a-alert>
    <a-alert size="large">大尺寸提示</a-alert>
  </a-space>
</template>
```

### 横幅样式

顶部公告形式。

```vue
<template>
  <a-alert banner type="warning">
    系统将于今晚 22:00 进行维护，届时将暂停服务，请提前保存工作内容。
  </a-alert>
</template>
```

## API

### Alert Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| type | 类型 | `'info' \| 'success' \| 'warning' \| 'error'` | `'info'` |
| title | 标题 | `string` | `-` |
| closable | 是否可关闭 | `boolean` | `false` |
| show-icon | 是否显示图标 | `boolean` | `true` |
| banner | 是否为顶部公告 | `boolean` | `false` |
| center | 文字是否居中 | `boolean` | `false` |
| size | 尺寸 | `'small' \| 'medium' \| 'large'` | `'medium'` |
| action | 操作项 | `string \| VNode` | `-` |

### Alert Events

| 事件名 | 说明 | 回调参数 |
|--------|------|----------|
| close | 点击关闭按钮时触发 | - |
| after-close | 关闭动画结束后触发 | - |

### Alert Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| title | 标题 | - |
| icon | 图标 | - |
| action | 操作项 | - |
| default | 内容 | - |

## 最佳实践

### 1. 明确的类型选择

```vue
<!-- ✅ 信息提示：使用 info -->
<a-alert type="info">这是一条普通信息</a-alert>

<!-- ✅ 操作成功：使用 success -->
<a-alert type="success">操作已成功完成</a-alert>

<!-- ✅ 警告用户：使用 warning -->
<a-alert type="warning">请注意检查输入内容</a-alert>

<!-- ✅ 错误提示：使用 error -->
<a-alert type="error">操作失败，请检查网络连接</a-alert>
```

### 2. 合理的内容长度

```vue
<!-- ✅ 推荐：简洁明了 -->
<a-alert title="系统维护" type="warning">
  系统将于今晚 22:00 进行维护，预计持续 2 小时。
</a-alert>

<!-- ❌ 不推荐：内容过长 -->
<a-alert type="info">
  这是一段非常长的内容，详细描述了系统的各种情况和细节...
  <!-- 如果需要展示大量内容，考虑使用其他组件如 Modal -->
</a-alert>
```

### 3. 适当的关闭行为

```vue
<script setup lang="ts">
const alerts = $ref([
  { id: 1, message: '提示 1', visible: true },
  { id: 2, message: '提示 2', visible: true },
])

function handleClose(id: number) {
  const alert = alerts.find(a => a.id === id)
  if (alert) {
    alert.visible = false
  }
}
</script>

<template>
  <template v-for="alert in alerts" :key="alert.id">
    <a-alert
      v-if="alert.visible"
      closable
      @close="handleClose(alert.id)"
    >
      {{ alert.message }}
    </a-alert>
  </template>
</template>
```

### 4. 页面顶部的横幅提示

```vue
<script setup lang="ts">
import { useRoute } from 'vue-router'

const route = useRoute()

// 根据路由判断是否显示提示
const showBanner = computed(() => {
  return route.meta.showMaintenanceBanner === true
})
</script>

<template>
  <a-alert
    v-if="showBanner"
    banner
    closable
    type="warning"
  >
    系统维护中，部分功能可能暂时不可用
  </a-alert>
  <!-- 页面内容 -->
</template>
```

## 常见问题

### 1. 如何让 Alert 自动消失？

使用 `v-if` 和定时器：

```vue
<script setup lang="ts">
let visible = $ref(true)

onMounted(() => {
  setTimeout(() => {
    visible = false
  }, 3000)
})
</script>

<template>
  <a-alert v-if="visible" closable>3 秒后自动关闭</a-alert>
</template>
```

### 2. 如何在 Alert 中显示列表？

```vue
<template>
  <a-alert type="error" title="表单验证失败">
    <ul style="margin: 8px 0 0 0; padding-left: 20px;">
      <li>用户名不能为空</li>
      <li>密码长度至少 6 位</li>
      <li>邮箱格式不正确</li>
    </ul>
  </a-alert>
</template>
```

### 3. 如何自定义关闭图标？

```vue
<template>
  <a-alert closable>
    自定义关闭图标
    <template #close-element>
      <i class="icon-park-outline:close-small" />
    </template>
  </a-alert>
</template>
```

### 4. 如何动态切换 Alert 类型？

```vue
<script setup lang="ts">
let type = $ref<'info' | 'success' | 'warning' | 'error'>('info')

const types = ['info', 'success', 'warning', 'error'] as const
</script>

<template>
  <a-space direction="vertical">
    <a-button-group>
      <a-button
        v-for="t in types"
        :key="t"
        :type="type === t ? 'primary' : 'secondary'"
        @click="type = t"
      >
        {{ t }}
      </a-button>
    </a-button-group>
    <a-alert :type="type">当前类型：{{ type }}</a-alert>
  </a-space>
</template>
```

## 与其他组件的配合

### 配合表单使用

```vue
<script setup lang="ts">
const form = reactive({
  username: '',
  password: '',
})

const errors = $ref<string[]>([])

function handleSubmit() {
  errors.length = 0
  
  if (!form.username) {
    errors.push('用户名不能为空')
  }
  if (form.password.length < 6) {
    errors.push('密码长度至少 6 位')
  }
  
  if (errors.length === 0) {
    // 提交表单
  }
}
</script>

<template>
  <a-form :model="form">
    <a-alert
      v-if="errors.length > 0"
      type="error"
      title="表单验证失败"
      closable
    >
      <ul style="margin: 4px 0 0 0; padding-left: 20px;">
        <li v-for="(error, index) in errors" :key="index">{{ error }}</li>
      </ul>
    </a-alert>
    
    <a-form-item label="用户名">
      <a-input v-model="form.username" />
    </a-form-item>
    
    <a-form-item label="密码">
      <a-input-password v-model="form.password" />
    </a-form-item>
    
    <a-form-item>
      <a-button type="primary" @click="handleSubmit">提交</a-button>
    </a-form-item>
  </a-form>
</template>
```

### 配合结果页使用

```vue
<template>
  <div>
    <a-alert
      v-if="status === 'success'"
      type="success"
      title="操作成功"
    >
      数据已成功保存
    </a-alert>
    
    <a-result
      :status="status"
      :title="status === 'success' ? '提交成功' : '提交失败'"
    >
      <template #extra>
        <a-button type="primary">返回列表</a-button>
      </template>
    </a-result>
  </div>
</template>

<script setup lang="ts">
const status = $ref<'success' | 'error'>('success')
</script>
```

### 页面级提示

```vue
<template>
  <div class="page">
    <a-alert
      v-if="showTip"
      banner
      closable
      type="info"
      @close="showTip = false"
    >
      <template #action>
        <a-button type="text" size="small">查看详情</a-button>
      </template>
      新功能上线：支持批量导出数据
    </a-alert>
    
    <!-- 页面内容 -->
  </div>
</template>

<script setup lang="ts">
let showTip = $ref(true)
</script>
```
