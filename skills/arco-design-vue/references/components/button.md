# Button 按钮组件

Button 是最基础也是最常见的交互组件，用于触发操作或提交表单。

## 目录

- [基础用法](#基础用法)
- [按钮类型](#按钮类型)
- [按钮状态](#按钮状态)
- [按钮尺寸](#按钮尺寸)
- [按钮组](#按钮组)
- [加载状态](#加载状态)
- [图标按钮](#图标按钮)
- [最佳实践](#最佳实践)

## 基础用法

### 简单按钮

```vue
<template>
  <a-button>默认按钮</a-button>
  <a-button type="primary">主要按钮</a-button>
</template>
```

### 不同类型

```vue
<template>
  <a-space>
    <a-button type="primary">主要按钮</a-button>
    <a-button type="secondary">次要按钮</a-button>
    <a-button type="dashed">虚线按钮</a-button>
    <a-button type="outline">线形按钮</a-button>
    <a-button type="text">文字按钮</a-button>
  </a-space>
</template>
```

## 按钮类型

### Primary 主要按钮

```vue
<template>
  <!-- 用于主要操作 -->
  <a-button type="primary">保存</a-button>
  <a-button type="primary">提交</a-button>
  <a-button type="primary">确认</a-button>
</template>
```

### Secondary 次要按钮

```vue
<template>
  <!-- 用于次要操作 -->
  <a-button type="secondary">取消</a-button>
  <a-button type="secondary">重置</a-button>
</template>
```

### Dashed 虚线按钮

```vue
<template>
  <!-- 用于添加操作 -->
  <a-button type="dashed">
    <template #icon><icon-plus /></template>
    添加
  </a-button>
</template>
```

### Outline 线形按钮

```vue
<template>
  <!-- 用于辅助操作 -->
  <a-button type="outline">导出</a-button>
  <a-button type="outline">导入</a-button>
</template>
```

### Text 文字按钮

```vue
<template>
  <!-- 用于轻量操作 -->
  <a-button type="text">查看详情</a-button>
  <a-button type="text">了解更多</a-button>
</template>
```

## 按钮状态

### 不同状态

```vue
<template>
  <a-space direction="vertical">
    <a-space>
      <a-button status="normal">正常</a-button>
      <a-button status="warning">警告</a-button>
      <a-button status="success">成功</a-button>
      <a-button status="danger">危险</a-button>
    </a-space>
    
    <a-space>
      <a-button type="primary" status="normal">正常</a-button>
      <a-button type="primary" status="warning">警告</a-button>
      <a-button type="primary" status="success">成功</a-button>
      <a-button type="primary" status="danger">危险</a-button>
    </a-space>
  </a-space>
</template>
```

### 禁用状态

```vue
<template>
  <a-space>
    <a-button disabled>禁用按钮</a-button>
    <a-button type="primary" disabled>禁用主要按钮</a-button>
    <a-button type="outline" disabled>禁用线形按钮</a-button>
  </a-space>
</template>
```

## 按钮尺寸

### 四种尺寸

```vue
<template>
  <a-space align="center">
    <a-button size="mini">迷你按钮</a-button>
    <a-button size="small">小型按钮</a-button>
    <a-button size="medium">中型按钮</a-button>
    <a-button size="large">大型按钮</a-button>
  </a-space>
</template>
```

### 不同形状

```vue
<template>
  <a-space>
    <!-- 方形按钮（默认） -->
    <a-button type="primary">方形</a-button>
    
    <!-- 圆形按钮 -->
    <a-button type="primary" shape="circle">
      <icon-plus />
    </a-button>
    
    <!-- 圆角按钮 -->
    <a-button type="primary" shape="round">圆角</a-button>
  </a-space>
</template>
```

## 按钮组

### 基础按钮组

```vue
<template>
  <a-button-group>
    <a-button>左</a-button>
    <a-button>中</a-button>
    <a-button>右</a-button>
  </a-button-group>
</template>
```

### 带图标的按钮组

```vue
<template>
  <a-button-group>
    <a-button>
      <template #icon><icon-left /></template>
      上一页
    </a-button>
    <a-button>
      下一页
      <template #icon><icon-right /></template>
    </a-button>
  </a-button-group>
</template>
```

## 加载状态

### 基础加载

```vue
<template>
  <a-button type="primary" :loading="loading" @click="handleClick">
    提交
  </a-button>
</template>

<script setup lang="ts">
const loading = ref(false)

const handleClick = async () => {
  loading.value = true
  try {
    await submitData()
  } finally {
    loading.value = false
  }
}
</script>
```

### 加载状态变体

```vue
<template>
  <a-space>
    <!-- 固定宽度加载 -->
    <a-button type="primary" :loading="loading" loading-fixed-width>
      提交
    </a-button>
    
    <!-- 加载中显示文字 -->
    <a-button type="primary" :loading="loading">
      {{ loading ? '提交中...' : '提交' }}
    </a-button>
  </a-space>
</template>
```

## 图标按钮

### 图标位置

```vue
<template>
  <a-space>
    <!-- 左侧图标 -->
    <a-button type="primary">
      <template #icon><icon-plus /></template>
      添加
    </a-button>
    
    <!-- 右侧图标 -->
    <a-button type="primary">
      下载
      <template #icon><icon-download /></template>
    </a-button>
    
    <!-- 纯图标按钮 -->
    <a-button type="primary" shape="circle">
      <icon-plus />
    </a-button>
  </a-space>
</template>
```

### 常见图标按钮

```vue
<template>
  <a-space>
    <!-- 添加 -->
    <a-button type="primary">
      <template #icon><icon-plus /></template>
      添加
    </a-button>
    
    <!-- 编辑 -->
    <a-button type="text">
      <template #icon><icon-edit /></template>
      编辑
    </a-button>
    
    <!-- 删除 -->
    <a-button type="text" status="danger">
      <template #icon><icon-delete /></template>
      删除
    </a-button>
    
    <!-- 搜索 -->
    <a-button type="primary">
      <template #icon><icon-search /></template>
      搜索
    </a-button>
  </a-space>
</template>
```

## 最佳实践

### 1. 按钮层级

```vue
<template>
  <!-- ✅ 推荐：清晰的层级关系 -->
  <a-space>
    <a-button type="primary">主要操作</a-button>
    <a-button>次要操作</a-button>
    <a-button type="text">辅助操作</a-button>
  </a-space>
  
  <!-- ❌ 避免：所有按钮都是主要按钮 -->
  <a-space>
    <a-button type="primary">操作1</a-button>
    <a-button type="primary">操作2</a-button>
    <a-button type="primary">操作3</a-button>
  </a-space>
</template>
```

### 2. 操作确认

```vue
<template>
  <!-- ✅ 危险操作使用红色 -->
  <a-button status="danger" @click="handleDelete">删除</a-button>
  
  <!-- ✅ 使用确认对话框 -->
  <a-button status="danger" @click="handleDeleteWithConfirm">
    删除
  </a-button>
</template>

<script setup lang="ts">
import { Modal } from '@arco-design/web-vue'

const handleDeleteWithConfirm = () => {
  Modal.confirm({
    title: '确认删除',
    content: '确定要删除吗？',
    onOk: () => {
      // 执行删除
    }
  })
}
</script>
```

### 3. 提交按钮

```vue
<template>
  <a-form :model="form" @submit-success="handleSubmit">
    <!-- 表单内容 -->
    <a-form-item>
      <!-- ✅ 使用 html-type="submit" -->
      <a-button type="primary" html-type="submit" :loading="loading">
        提交
      </a-button>
      <a-button @click="handleReset">重置</a-button>
    </a-form-item>
  </a-form>
</template>
```

### 4. 按钮组使用

```vue
<template>
  <!-- ✅ 相关操作使用按钮组 -->
  <a-button-group>
    <a-button @click="handleSave">保存</a-button>
    <a-button @click="handleSaveAs">另存为</a-button>
  </a-button-group>
  
  <!-- ✅ 独立操作使用 Space -->
  <a-space>
    <a-button type="primary" @click="handleSave">保存</a-button>
    <a-button @click="handleCancel">取消</a-button>
  </a-space>
</template>
```

### 5. 响应式设计

```vue
<template>
  <!-- 移动端使用小按钮 -->
  <a-button :size="isMobile ? 'small' : 'medium'">
    提交
  </a-button>
</template>

<script setup lang="ts">
import { useBreakpoints } from '@vueuse/core'

const breakpoints = useBreakpoints({
  mobile: 768
})

const isMobile = breakpoints.smaller('mobile')
</script>
```

## 常见问题

### 1. 按钮无法点击

**问题**: 按钮点击没有反应

**解决**: 检查是否设置了 `disabled` 或 `loading`

```vue
<template>
  <!-- ❌ loading 时无法点击 -->
  <a-button :loading="true">提交</a-button>
  
  <!-- ❌ disabled 时无法点击 -->
  <a-button :disabled="true">提交</a-button>
  
  <!-- ✅ 正常可点击 -->
  <a-button @click="handleClick">提交</a-button>
</template>
```

### 2. 按钮样式冲突

**问题**: 按钮样式被其他样式覆盖

**解决**: 使用更具体的选择器或 `:deep()`

```vue
<template>
  <a-button class="custom-button">自定义按钮</a-button>
</template>

<style scoped>
/* ❌ 可能被覆盖 */
.custom-button {
  background: red;
}

/* ✅ 使用更具体的选择器 */
.my-container .custom-button {
  background: red;
}

/* ✅ 使用 :deep() */
:deep(.custom-button.arco-btn) {
  background: red;
}
</style>
```

### 3. 图标和文字间距

**问题**: 图标和文字间距不合适

**解决**: 使用 `#icon` 插槽自动处理间距

```vue
<template>
  <!-- ✅ 使用插槽自动处理间距 -->
  <a-button>
    <template #icon><icon-plus /></template>
    添加
  </a-button>
  
  <!-- ❌ 手动添加间距 -->
  <a-button>
    <icon-plus style="margin-right: 8px" />
    添加
  </a-button>
</template>
```

### 4. 按钮宽度

**问题**: 按钮宽度不一致

**解决**: 使用 `long` 属性或设置固定宽度

```vue
<template>
  <!-- ✅ 长按钮 -->
  <a-button long>长按钮</a-button>
  
  <!-- ✅ 固定宽度 -->
  <a-button style="width: 200px">固定宽度</a-button>
  
  <!-- ✅ 响应式宽度 -->
  <a-button style="width: 100%">100% 宽度</a-button>
</template>
```

## 完整示例

```vue
<template>
  <div class="button-demo">
    <!-- 工具栏 -->
    <div class="toolbar">
      <a-space>
        <a-button type="primary">
          <template #icon><icon-plus /></template>
          新建
        </a-button>
        <a-button>
          <template #icon><icon-download /></template>
          导出
        </a-button>
        <a-button :loading="loading" @click="handleRefresh">
          <template #icon><icon-refresh /></template>
          刷新
        </a-button>
      </a-space>
    </div>
    
    <!-- 操作按钮 -->
    <div class="actions">
      <a-space>
        <a-button type="primary" size="small">编辑</a-button>
        <a-button type="text" size="small" status="danger">
          删除
        </a-button>
      </a-space>
    </div>
    
    <!-- 底部按钮 -->
    <div class="footer">
      <a-space>
        <a-button type="primary" :loading="submitting" @click="handleSubmit">
          保存
        </a-button>
        <a-button @click="handleCancel">取消</a-button>
      </a-space>
    </div>
  </div>
</template>

<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const loading = ref(false)
const submitting = ref(false)

const handleRefresh = async () => {
  loading.value = true
  try {
    await refreshData()
    Message.success('刷新成功')
  } finally {
    loading.value = false
  }
}

const handleSubmit = async () => {
  submitting.value = true
  try {
    await submitData()
    Message.success('保存成功')
  } finally {
    submitting.value = false
  }
}

const handleCancel = () => {
  // 返回上一页或关闭对话框
}
</script>

<style scoped>
.button-demo {
  padding: 20px;
}

.toolbar {
  margin-bottom: 16px;
}

.actions {
  margin-bottom: 16px;
}

.footer {
  margin-top: 24px;
  text-align: right;
}
</style>
```

## 相关资源

- [官方文档](https://arco.design/vue/component/button)
- [Button API](https://arco.design/vue/component/button#API)
- [类型定义](../../../node_modules/@arco-design/web-vue/es/button/interface.d.ts)
