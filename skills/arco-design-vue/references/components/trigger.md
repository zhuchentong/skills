# Trigger 触发器组件

Trigger 组件是弹出层的底层组件，用于管理弹出层的显示和定位。

## 目录

- [基础用法](#基础用法)
- [触发方式](#触发方式)
- [弹出位置](#弹出位置)
- [最佳实践](#最佳实践)

## 基础用法

### 简单触发器

```vue
<template>
  <a-trigger trigger="click">
    <a-button>点击触发</a-button>
    <template #content>
      <div class="popup">弹出内容</div>
    </template>
  </a-trigger>
</template>

<style scoped>
.popup {
  padding: 12px;
  background: white;
  border-radius: 4px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}
</style>
```

### 悬停触发

```vue
<template>
  <a-trigger trigger="hover">
    <a-button>悬停触发</a-button>
    <template #content>
      <div class="popup">悬停显示的内容</div>
    </template>
  </a-trigger>
</template>
```

### 受控模式

```vue
<template>
  <a-space>
    <a-trigger v-model:popup-visible="visible" trigger="click">
      <a-button>{{ visible ? '隐藏' : '显示' }}弹出层</a-button>
      <template #content>
        <div class="popup">
          <p>弹出内容</p>
          <a-button size="small" @click="visible = false">关闭</a-button>
        </div>
      </template>
    </a-trigger>
  </a-space>
</template>

<script setup lang="ts">
const visible = ref(false)
</script>
```

## 触发方式

### 点击触发

```vue
<template>
  <a-trigger trigger="click">
    <a-button>点击触发</a-button>
    <template #content>
      <div class="popup">点击显示</div>
    </template>
  </a-trigger>
</template>
```

### 悬停触发

```vue
<template>
  <a-trigger trigger="hover">
    <a-button>悬停触发</a-button>
    <template #content>
      <div class="popup">悬停显示</div>
    </template>
  </a-trigger>
</template>
```

### 焦点触发

```vue
<template>
  <a-trigger trigger="focus">
    <a-input placeholder="聚焦触发" />
    <template #content>
      <div class="popup">聚焦显示</div>
    </template>
  </a-trigger>
</template>
```

### 右键触发

```vue
<template>
  <a-trigger trigger="contextMenu">
    <div class="context-area">右键点击这里</div>
    <template #content>
      <div class="context-menu">
        <div class="menu-item">复制</div>
        <div class="menu-item">粘贴</div>
        <div class="menu-item">删除</div>
      </div>
    </template>
  </a-trigger>
</template>

<style scoped>
.context-area {
  padding: 40px;
  background: var(--color-fill-2);
  text-align: center;
}

.context-menu {
  background: white;
  border-radius: 4px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.menu-item {
  padding: 8px 16px;
  cursor: pointer;
}

.menu-item:hover {
  background: var(--color-fill-2);
}
</style>
```

### 多触发方式

```vue
<template>
  <a-trigger :trigger="['click', 'hover']">
    <a-button>点击或悬停</a-button>
    <template #content>
      <div class="popup">多种触发方式</div>
    </template>
  </a-trigger>
</template>
```

## 弹出位置

### 基础位置

```vue
<template>
  <a-space wrap>
    <a-trigger position="top" trigger="click">
      <a-button>上方</a-button>
      <template #content><div class="popup">Top</div></template>
    </a-trigger>
    
    <a-trigger position="bottom" trigger="click">
      <a-button>下方</a-button>
      <template #content><div class="popup">Bottom</div></template>
    </a-trigger>
    
    <a-trigger position="left" trigger="click">
      <a-button>左侧</a-button>
      <template #content><div class="popup">Left</div></template>
    </a-trigger>
    
    <a-trigger position="right" trigger="click">
      <a-button>右侧</a-button>
      <template #content><div class="popup">Right</div></template>
    </a-trigger>
  </a-space>
</template>
```

### 对齐位置

```vue
<template>
  <a-space direction="vertical">
    <a-trigger position="tl" trigger="click">
      <a-button>上左</a-button>
      <template #content><div class="popup">TL</div></template>
    </a-trigger>
    
    <a-trigger position="tr" trigger="click">
      <a-button>上右</a-button>
      <template #content><div class="popup">TR</div></template>
    </a-trigger>
    
    <a-trigger position="bl" trigger="click">
      <a-button>下左</a-button>
      <template #content><div class="popup">BL</div></template>
    </a-trigger>
    
    <a-trigger position="br" trigger="click">
      <a-button>下右</a-button>
      <template #content><div class="popup">BR</div></template>
    </a-trigger>
  </a-space>
</template>
```

### 显示箭头

```vue
<template>
  <a-trigger trigger="click" show-arrow>
    <a-button>带箭头</a-button>
    <template #content>
      <div class="popup">带箭头的弹出层</div>
    </template>
  </a-trigger>
</template>
```

## 最佳实践

### 1. 下拉菜单

```vue
<template>
  <a-trigger trigger="click" position="bl" :unmount-on-close="false">
    <a-button>
      <a-space>
        <span>更多操作</span>
        <i class="icon-park-outline:down" />
      </a-space>
    </a-button>
    <template #content>
      <div class="dropdown-menu">
        <div class="menu-item" @click="handleEdit">
          <i class="icon-park-outline:edit" /> 编辑
        </div>
        <div class="menu-item" @click="handleCopy">
          <i class="icon-park-outline:copy" /> 复制
        </div>
        <a-divider :margin="4" />
        <div class="menu-item danger" @click="handleDelete">
          <i class="icon-park-outline:delete" /> 删除
        </div>
      </div>
    </template>
  </a-trigger>
</template>

<script setup lang="ts">
const handleEdit = () => console.log('编辑')
const handleCopy = () => console.log('复制')
const handleDelete = () => console.log('删除')
</script>

<style scoped>
.dropdown-menu {
  min-width: 120px;
  background: white;
  border-radius: 4px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.menu-item {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 8px 12px;
  cursor: pointer;
}

.menu-item:hover {
  background: var(--color-fill-2);
}

.menu-item.danger {
  color: var(--color-danger);
}
</style>
```

### 2. 悬停提示

```vue
<template>
  <a-trigger trigger="hover" position="top" :show-arrow="false">
    <a-button type="text">
      <i class="icon-park-outline:info" />
    </a-button>
    <template #content>
      <div class="info-tip">
        这是提示信息
      </div>
    </template>
  </a-trigger>
</template>

<style scoped>
.info-tip {
  max-width: 200px;
  padding: 8px 12px;
  background: #1d2129;
  color: white;
  border-radius: 4px;
  font-size: 12px;
}
</style>
```

### 3. 右键菜单

```vue
<template>
  <a-trigger
    trigger="contextMenu"
    position="bl"
    :popup-offset="4"
  >
    <div class="context-area">
      右键点击这里打开菜单
    </div>
    <template #content>
      <div class="context-menu">
        <div class="menu-item" @click="handleRefresh">
          <i class="icon-park-outline:refresh" /> 刷新
        </div>
        <div class="menu-item" @click="handleCopy">
          <i class="icon-park-outline:copy" /> 复制
        </div>
        <a-divider :margin="4" />
        <div class="menu-item" @click="handleSettings">
          <i class="icon-park-outline:setting" /> 设置
        </div>
      </div>
    </template>
  </a-trigger>
</template>

<script setup lang="ts">
const handleRefresh = () => {}
const handleCopy = () => {}
const handleSettings = () => {}
</script>
```

## API

### Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| popup-visible | 是否显示弹出层 | `boolean` | `-` |
| default-popup-visible | 默认是否显示 | `boolean` | `false` |
| trigger | 触发方式 | `'hover' \| 'click' \| 'focus' \| 'contextMenu' \| array` | `'hover'` |
| position | 弹出位置 | `'top' \| 'tl' \| 'tr' \| 'bottom' \| 'bl' \| 'br' \| 'left' \| 'lt' \| 'lb' \| 'right' \| 'rt' \| 'rb'` | `'bottom'` |
| disabled | 是否禁用 | `boolean` | `false` |
| popup-offset | 弹出层偏移 | `number` | `0` |
| show-arrow | 显示箭头 | `boolean` | `false` |
| popup-hover-stay | 悬停弹出层保持显示 | `boolean` | `true` |
| blur-to-close | 失焦关闭 | `boolean` | `true` |
| click-to-close | 点击关闭 | `boolean` | `true` |
| click-outside-to-close | 点击外部关闭 | `boolean` | `true` |
| unmount-on-close | 关闭时卸载 | `boolean` | `true` |
| popup-container | 弹出层容器 | `string \| HTMLElement` | `-` |

### Events

| 事件名 | 说明 | 参数 |
|--------|------|------|
| popup-visible-change | 弹出层显示状态变化 | `visible: boolean` |
| show | 显示时触发 | `-` |
| hide | 隐藏时触发 | `-` |
| resize | 尺寸变化时触发 | `-` |

### Slots

| 插槽名 | 说明 |
|--------|------|
| default | 触发元素 |
| content | 弹出内容 |

## 相关资源

- [官方文档](https://arco.design/vue/component/trigger)
