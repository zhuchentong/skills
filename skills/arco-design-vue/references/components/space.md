# Space 间距

设置组件之间的间距。

## 何时使用

避免组件紧贴在一起，拉开统一的空间。

## 代码示例

### 基础用法

基础间距。

```vue
<template>
  <a-space>
    <a-button>按钮 1</a-button>
    <a-button>按钮 2</a-button>
    <a-button>按钮 3</a-button>
  </a-space>
</template>
```

### 间距大小

使用 `size` 设置间距大小。

```vue
<template>
  <a-space direction="vertical" fill>
    <a-space size="mini">
      <a-button>mini</a-button>
      <a-button>按钮</a-button>
    </a-space>
    <a-space size="small">
      <a-button>small</a-button>
      <a-button>按钮</a-button>
    </a-space>
    <a-space size="medium">
      <a-button>medium</a-button>
      <a-button>按钮</a-button>
    </a-space>
    <a-space size="large">
      <a-button>large</a-button>
      <a-button>按钮</a-button>
    </a-space>
  </a-space>
</template>
```

### 自定义间距

使用数字自定义间距。

```vue
<template>
  <a-space :size="20">
    <a-button>按钮 1</a-button>
    <a-button>按钮 2</a-button>
    <a-button>按钮 3</a-button>
  </a-space>
</template>
```

### 垂直间距

使用 `direction` 设置垂直间距。

```vue
<template>
  <a-space direction="vertical">
    <a-button>按钮 1</a-button>
    <a-button>按钮 2</a-button>
    <a-button>按钮 3</a-button>
  </a-space>
</template>
```

### 对齐

使用 `align` 设置对齐方式。

```vue
<template>
  <a-space direction="vertical" fill>
    <a-space align="start">
      <a-button>按钮</a-button>
      <div style="padding: 20px; background: #f7f8fa;">start</div>
    </a-space>
    <a-space align="center">
      <a-button>按钮</a-button>
      <div style="padding: 20px; background: #f7f8fa;">center</div>
    </a-space>
    <a-space align="end">
      <a-button>按钮</a-button>
      <div style="padding: 20px; background: #f7f8fa;">end</div>
    </a-space>
    <a-space align="baseline">
      <a-button>按钮</a-button>
      <div style="padding: 20px; background: #f7f8fa;">baseline</div>
    </a-space>
  </a-space>
</template>
```

### 环绕

使用 `wrap` 设置环绕间距。

```vue
<template>
  <a-space wrap>
    <a-button v-for="i in 20" :key="i">按钮 {{ i }}</a-button>
  </a-space>
</template>
```

### 填充

使用 `fill` 让子元素填充父容器。

```vue
<template>
  <div style="width: 100%; background: #f7f8fa; padding: 16px;">
    <a-space direction="vertical" fill>
      <a-button>按钮 1</a-button>
      <a-button>按钮 2</a-button>
      <a-button>按钮 3</a-button>
    </a-space>
  </div>
</template>
```

### 分隔符

使用 `separator` 设置分隔符。

```vue
<template>
  <a-space separator="|">
    <a-button type="text">文本链接</a-button>
    <a-button type="text">文本链接</a-button>
    <a-button type="text">文本链接</a-button>
  </a-space>
</template>
```

### 自定义分隔符

使用插槽自定义分隔符。

```vue
<template>
  <a-space>
    <a-button type="text">文本链接</a-button>
    <template #separator>
      <i class="icon-park-outline:right" style="color: #c9cdd4" />
    </template>
    <a-button type="text">文本链接</a-button>
    <template #separator>
      <i class="icon-park-outline:right" style="color: #c9cdd4" />
    </template>
    <a-button type="text">文本链接</a-button>
  </a-space>
</template>
```

## API

### Space Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| align | 对齐方式 | `'start' \| 'center' \| 'end' \| 'baseline'` | `-` |
| direction | 间距方向 | `'horizontal' \| 'vertical'` | `'horizontal'` |
| size | 间距大小 | `'mini' \| 'small' \| 'medium' \| 'large' \| number` | `'small'` |
| wrap | 是否自动换行 | `boolean` | `false` |
| fill | 子元素是否填充 | `boolean` | `false` |
| separator | 分隔符 | `string \| VNode` | `-` |

### Space Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| default | 内容 | - |
| separator | 分隔符 | - |

## 最佳实践

### 1. 按钮组

```vue
<template>
  <a-space>
    <a-button type="primary">提交</a-button>
    <a-button>取消</a-button>
  </a-space>
</template>
```

### 2. 表单项

```vue
<template>
  <a-form-item label="操作">
    <a-space>
      <a-button type="primary">保存</a-button>
      <a-button>重置</a-button>
      <a-button status="danger">删除</a-button>
    </a-space>
  </a-form-item>
</template>
```

### 3. 工具栏

```vue
<template>
  <a-space>
    <a-input-search placeholder="搜索" />
    <a-button type="primary">
      <template #icon><i class="icon-park-outline:plus" /></template>
      新建
    </a-button>
    <a-button>
      <template #icon><i class="icon-park-outline:download" /></template>
      导出
    </a-button>
  </a-space>
</template>
```

### 4. 面包屑

```vue
<template>
  <a-space>
    <template #separator>
      <i class="icon-park-outline:right" style="color: #c9cdd4" />
    </template>
    <a-link>首页</a-link>
    <a-link>列表</a-link>
    <span>详情</span>
  </a-space>
</template>
```

### 5. 状态标签

```vue
<template>
  <a-space>
    <a-tag color="blue">待审核</a-tag>
    <a-tag color="green">已通过</a-tag>
    <a-tag color="red">已拒绝</a-tag>
  </a-space>
</template>
```

### 6. 卡片操作

```vue
<template>
  <a-card>
    <template #extra>
      <a-space>
        <a-button type="text" size="small">编辑</a-button>
        <a-button type="text" size="small" status="danger">删除</a-button>
      </a-space>
    </template>
    <!-- 卡片内容 -->
  </a-card>
</template>
```

## 常见问题

### 1. 如何让 Space 占满剩余空间？

```vue
<template>
  <div style="display: flex;">
    <a-space fill>
      <a-button>按钮 1</a-button>
      <a-button>按钮 2</a-button>
    </a-space>
  </div>
</template>
```

### 2. 如何控制换行？

```vue
<template>
  <!-- 启用换行 -->
  <a-space wrap>
    <a-button v-for="i in 20" :key="i">按钮 {{ i }}</a-button>
  </a-space>
  
  <!-- 不换行 -->
  <a-space :wrap="false">
    <a-button v-for="i in 20" :key="i">按钮 {{ i }}</a-button>
  </a-space>
</template>
```

### 3. 如何实现响应式间距？

```vue
<script setup lang="ts">
import { useWindowSize } from '@vueuse/core'

const { width } = useWindowSize()

const spaceSize = computed(() => {
  if (width.value < 768) return 'small'
  if (width.value < 1024) return 'medium'
  return 'large'
})
</script>

<template>
  <a-space :size="spaceSize">
    <a-button>按钮 1</a-button>
    <a-button>按钮 2</a-button>
    <a-button>按钮 3</a-button>
  </a-space>
</template>
```

### 4. 如何在 Space 中使用条件渲染？

```vue
<script setup lang="ts">
const showButton2 = $ref(true)
const showButton3 = $ref(false)
</script>

<template>
  <a-space>
    <a-button>按钮 1</a-button>
    <a-button v-if="showButton2">按钮 2</a-button>
    <a-button v-if="showButton3">按钮 3</a-button>
  </a-space>
</template>
```

## 与其他组件的配合

### 配合表单使用

```vue
<script setup lang="ts">
const form = $ref({
  name: '',
  email: '',
})
</script>

<template>
  <a-form :model="form" layout="inline">
    <a-form-item label="姓名">
      <a-input v-model="form.name" />
    </a-form-item>
    <a-form-item label="邮箱">
      <a-input v-model="form.email" />
    </a-form-item>
    <a-form-item>
      <a-space>
        <a-button type="primary">提交</a-button>
        <a-button>重置</a-button>
      </a-space>
    </a-form-item>
  </a-form>
</template>
```

### 配合卡片使用

```vue
<template>
  <a-card title="卡片标题">
    <template #extra>
      <a-space>
        <a-button type="text" size="small">
          <template #icon><i class="icon-park-outline:edit" /></template>
        </a-button>
        <a-button type="text" size="small">
          <template #icon><i class="icon-park-outline:delete" /></template>
        </a-button>
      </a-space>
    </template>
    
    <a-space direction="vertical" fill>
      <div>内容 1</div>
      <div>内容 2</div>
      <div>内容 3</div>
    </a-space>
  </a-card>
</template>
```

### 配合表格使用

```vue
<template>
  <a-table :data="data">
    <template #operation="{ record }">
      <a-space>
        <a-button type="text" size="small" @click="handleView(record)">
          查看
        </a-button>
        <a-button type="text" size="small" @click="handleEdit(record)">
          编辑
        </a-button>
        <a-button type="text" size="small" status="danger" @click="handleDelete(record)">
          删除
        </a-button>
      </a-space>
    </template>
  </a-table>
</template>
```

### 配合模态框使用

```vue
<template>
  <a-modal v-model:visible="visible" title="标题">
    <a-space direction="vertical" fill>
      <a-input placeholder="输入框" />
      <a-select placeholder="选择框" />
      <a-date-picker placeholder="日期选择" />
    </a-space>
    
    <template #footer>
      <a-space>
        <a-button @click="visible = false">取消</a-button>
        <a-button type="primary" @click="handleOk">确定</a-button>
      </a-space>
    </template>
  </a-modal>
</template>

<script setup lang="ts">
let visible = $ref(false)

function handleOk() {
  visible = false
}
</script>
```
