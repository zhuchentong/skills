# Tooltip 文字气泡

简单的文字提示气泡框。

## 何时使用

鼠标移入则显示提示，移出消失，用于代替系统默认的 `title` 属性，或者承载文字的卡片浮层。

## 代码示例

### 基础用法

最简单的用法。

```vue
<template>
  <a-tooltip content="这是一个提示">
    <a-button>鼠标移入</a-button>
  </a-tooltip>
</template>
```

### 位置

支持 12 个不同的方位。

```vue
<template>
  <div class="tooltip-demo">
    <div class="row">
      <a-tooltip content="Top Left" position="tl">
        <a-button>TL</a-button>
      </a-tooltip>
      <a-tooltip content="Top" position="top">
        <a-button>Top</a-button>
      </a-tooltip>
      <a-tooltip content="Top Right" position="tr">
        <a-button>TR</a-button>
      </a-tooltip>
    </div>
    <div class="row">
      <a-tooltip content="Left Top" position="lt">
        <a-button>LT</a-button>
      </a-tooltip>
      <a-tooltip content="Right Top" position="rt">
        <a-button>RT</a-button>
      </a-tooltip>
    </div>
    <div class="row">
      <a-tooltip content="Left" position="left">
        <a-button>Left</a-button>
      </a-tooltip>
      <a-tooltip content="Right" position="right">
        <a-button>Right</a-button>
      </a-tooltip>
    </div>
    <div class="row">
      <a-tooltip content="Left Bottom" position="lb">
        <a-button>LB</a-button>
      </a-tooltip>
      <a-tooltip content="Right Bottom" position="rb">
        <a-button>RB</a-button>
      </a-tooltip>
    </div>
    <div class="row">
      <a-tooltip content="Bottom Left" position="bl">
        <a-button>BL</a-button>
      </a-tooltip>
      <a-tooltip content="Bottom" position="bottom">
        <a-button>Bottom</a-button>
      </a-tooltip>
      <a-tooltip content="Bottom Right" position="br">
        <a-button>BR</a-button>
      </a-tooltip>
    </div>
  </div>
</template>

<style scoped>
.tooltip-demo {
  display: flex;
  flex-direction: column;
  gap: 16px;
  align-items: center;
}

.row {
  display: flex;
  gap: 16px;
}
</style>
```

### 自定义样式

通过 `background-color` 和 `content-style` 自定义样式。

```vue
<template>
  <a-space>
    <a-tooltip
      content="深色背景"
      background-color="rgb(var(--primary-6))"
    >
      <a-button>深色</a-button>
    </a-tooltip>

    <a-tooltip
      content="自定义样式"
      :content-style="{ backgroundColor: '#f7f8fa', color: '#1d2129', padding: '8px 12px' }"
    >
      <a-button>自定义</a-button>
    </a-tooltip>
  </a-space>
</template>
```

### 多行文字

内容过长时可以使用 `\n` 换行。

```vue
<template>
  <a-tooltip :content="'这是第一行\n这是第二行\n这是第三行'">
    <a-button>多行文字</a-button>
  </a-tooltip>
</template>
```

### 富文本内容

使用默认插槽自定义内容。

```vue
<template>
  <a-tooltip>
    <a-button>富文本提示</a-button>
    <template #content>
      <div>
        <p style="font-weight: 500; margin-bottom: 4px;">标题</p>
        <p style="margin: 0;">这是一段描述文字</p>
      </div>
    </template>
  </a-tooltip>
</template>
```

### 禁用

通过 `disabled` 属性控制是否禁用。

```vue
<script setup lang="ts">
let disabled = $ref(false)
</script>

<template>
  <a-space direction="vertical">
    <a-switch v-model="disabled" />
    <a-tooltip content="提示内容" :disabled="disabled">
      <a-button>{{ disabled ? '禁用状态' : '启用状态' }}</a-button>
    </a-tooltip>
  </a-space>
</template>
```

### 控制显示

通过 `popup-visible` 控制显示。

```vue
<script setup lang="ts">
let visible = $ref(false)
</script>

<template>
  <a-space>
    <a-switch v-model="visible" />
    <a-tooltip v-model:popup-visible="visible" content="手动控制显示">
      <a-button>手动控制</a-button>
    </a-tooltip>
  </a-space>
</template>
```

## API

### Tooltip Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| popup-visible / v-model:popup-visible | 是否显示气泡 | `boolean` | `-` |
| default-popup-visible | 默认是否显示气泡 | `boolean` | `false` |
| content | 提示内容 | `string` | `-` |
| position | 弹出位置 | `'top' \| 'tl' \| 'tr' \| 'bottom' \| 'bl' \| 'br' \| 'left' \| 'lt' \| 'lb' \| 'right' \| 'rt' \| 'rb'` | `'top'` |
| disabled | 是否禁用 | `boolean` | `false` |
| popup-container | 弹出层挂载的容器 | `string \| HTMLElement` | `-` |
| background-color | 背景色 | `string` | `-` |
| content-style | 内容样式 | `CSSProperties` | `-` |
| arrow-class | 箭头类名 | `string \| array \| object` | `-` |
| arrow-style | 箭头样式 | `string \| array \| object` | `-` |
| popup-class | 弹出层类名 | `string \| array \| object` | `-` |
| popup-style | 弹出层样式 | `string \| array \| object` | `-` |
| show-arrow | 是否显示箭头 | `boolean` | `true` |
| show-empty | 内容为空时是否显示 | `boolean` | `false` |

### Tooltip Events

| 事件名 | 说明 | 回调参数 |
|--------|------|----------|
| popup-visible-change | 显示状态改变时触发 | visible: `boolean` |

### Tooltip Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| content | 提示内容 | - |
| default | 触发元素 | - |

## 最佳实践

### 1. 简洁明了

```vue
<!-- ✅ 推荐：简洁的提示 -->
<a-tooltip content="点击复制">
  <a-button>复制</a-button>
</a-tooltip>

<!-- ❌ 不推荐：过长内容 -->
<a-tooltip content="点击此按钮可以复制当前页面的内容到剪贴板">
  <a-button>复制</a-button>
</a-tooltip>
```

### 2. 适当的触发方式

```vue
<!-- ✅ 推荐：仅在需要时显示 -->
<a-tooltip content="帮助信息">
  <i class="icon-park-outline:help" />
</a-tooltip>

<!-- ❌ 不推荐：用于关键信息 -->
<a-tooltip content="必填项">
  <span>姓名</span>
</a-tooltip>
```

### 3. 合理的位置选择

```vue
<!-- ✅ 推荐：根据页面布局选择合适位置 -->
<a-tooltip content="提示" position="right">
  <a-button>按钮</a-button>
</a-tooltip>

<!-- ❌ 不推荐：提示被遮挡 -->
<a-tooltip content="提示" position="top">
  <div style="position: fixed; top: 0;">固定在顶部的元素</div>
</a-tooltip>
```

### 4. 禁用状态的正确使用

```vue
<script setup lang="ts">
const tips = {
  edit: '编辑项目',
  delete: '没有权限删除',
}

const permissions = {
  edit: true,
  delete: false,
}
</script>

<template>
  <a-space>
    <a-tooltip :content="tips.edit" :disabled="permissions.edit">
      <a-button :disabled="!permissions.edit">编辑</a-button>
    </a-tooltip>

    <a-tooltip :content="tips.delete" :disabled="permissions.delete">
      <a-button :disabled="!permissions.delete" status="danger">删除</a-button>
    </a-tooltip>
  </a-space>
</template>
```

## 常见问题

### 1. Tooltip 不显示？

检查以下几点：
- 内容是否为空（设置 `show-empty` 可以显示空内容）
- 是否设置了 `disabled` 为 `true`
- 触发元素是否正确

```vue
<template>
  <!-- 空内容默认不显示 -->
  <a-tooltip content="">
    <a-button>不显示</a-button>
  </a-tooltip>

  <!-- 设置 show-empty 可以显示 -->
  <a-tooltip content="" show-empty>
    <a-button>显示空内容</a-button>
  </a-tooltip>
</template>
```

### 2. 如何在禁用按钮上显示 Tooltip？

```vue
<template>
  <!-- 禁用按钮需要包裹在外层元素上 -->
  <a-tooltip content="没有权限">
    <span>
      <a-button disabled>禁用按钮</a-button>
    </span>
  </a-tooltip>
</template>
```

### 3. Tooltip 位置不正确？

确保父元素没有 `overflow: hidden`，或使用 `popup-container` 挂载到 body：

```vue
<template>
  <a-tooltip content="提示" popup-container="body">
    <a-button>按钮</a-button>
  </a-tooltip>
</template>
```

### 4. 如何延迟显示/隐藏？

使用 `mouse-enter-delay` 和 `mouse-leave-delay`：

```vue
<template>
  <a-tooltip
    content="延迟显示"
    :mouse-enter-delay="500"
    :mouse-leave-delay="200"
  >
    <a-button>延迟 500ms 显示</a-button>
  </a-tooltip>
</template>
```

## 与其他组件的配合

### 配合图标使用

```vue
<template>
  <a-space>
    <a-tooltip content="编辑">
      <a-button type="text">
        <template #icon>
          <i class="icon-park-outline:edit" />
        </template>
      </a-button>
    </a-tooltip>

    <a-tooltip content="删除">
      <a-button type="text" status="danger">
        <template #icon>
          <i class="icon-park-outline:delete" />
        </template>
      </a-button>
    </a-tooltip>
  </a-space>
</template>
```

### 配合表单使用

```vue
<template>
  <a-form :model="form">
    <a-form-item label="用户名">
      <a-input v-model="form.username">
        <template #suffix>
          <a-tooltip content="用户名只能包含字母和数字">
            <i class="icon-park-outline:help" />
          </a-tooltip>
        </template>
      </a-input>
    </a-form-item>
  </a-form>
</template>

<script setup lang="ts">
const form = reactive({
  username: '',
})
</script>
```

### 配合表格使用

```vue
<template>
  <a-table :data="data">
    <template #name="{ record }">
      <a-tooltip :content="record.fullName">
        <span>{{ record.shortName }}</span>
      </a-tooltip>
    </template>
  </a-table>
</template>

<script setup lang="ts">
const data = [
  { shortName: '张三', fullName: '张三 (销售部)' },
  { shortName: '李四', fullName: '李四 (技术部)' },
]
</script>
```
