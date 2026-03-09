# BackTop 返回顶部组件

BackTop 组件用于快速返回页面顶部。

## 目录

- [基础用法](#基础用法)
- [自定义配置](#自定义配置)
- [最佳实践](#最佳实践)

## 基础用法

### 简单返回顶部

```vue
<template>
  <div style="height: 2000px">
    <a-back-top />
  </div>
</template>
```

### 自定义显示高度

```vue
<template>
  <a-back-top :visible-height="200" />
</template>
```

### 自定义内容

```vue
<template>
  <a-back-top>
    <div class="back-top-btn">
      <i class="icon-park-outline:to-top" />
    </div>
  </a-back-top>
</template>

<style scoped>
.back-top-btn {
  width: 40px;
  height: 40px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--color-primary);
  color: white;
  border-radius: 50%;
}
</style>
```

## 自定义配置

### 滚动动画

```vue
<template>
  <a-back-top :duration="500" easing="easeInOutQuad" />
</template>
```

### 指定容器

```vue
<template>
  <div ref="container" class="scroll-container" style="height: 400px; overflow: auto;">
    <div style="height: 2000px">
      <a-back-top :target-container="container" />
    </div>
  </div>
</template>

<script setup lang="ts">
const container = ref<HTMLElement>()
</script>
```

## 最佳实践

### 1. 标准返回顶部

```vue
<template>
  <div class="page">
    <!-- 页面内容 -->
    <div style="height: 2000px">
      <p v-for="i in 100" :key="i">内容 {{ i }}</p>
    </div>
    
    <a-back-top :visible-height="300">
      <a-button type="primary" shape="circle" size="large">
        <template #icon>
          <i class="icon-park-outline:to-top" />
        </template>
      </a-button>
    </a-back-top>
  </div>
</template>
```

### 2. 带提示的返回顶部

```vue
<template>
  <a-back-top :visible-height="200">
    <a-tooltip content="返回顶部" position="left">
      <div class="back-top-btn">
        <i class="icon-park-outline:to-top" />
      </div>
    </a-tooltip>
  </a-back-top>
</template>

<style scoped>
.back-top-btn {
  width: 44px;
  height: 44px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--color-primary);
  color: white;
  border-radius: 50%;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
  cursor: pointer;
  transition: transform 0.2s;
}

.back-top-btn:hover {
  transform: translateY(-2px);
}
</style>
```

### 3. 多功能浮动按钮

```vue
<template>
  <div class="floating-buttons">
    <a-space direction="vertical">
      <!-- 反馈按钮 -->
      <a-tooltip content="反馈" position="left">
        <div class="float-btn" @click="handleFeedback">
          <i class="icon-park-outline:message" />
        </div>
      </a-tooltip>
      
      <!-- 帮助按钮 -->
      <a-tooltip content="帮助" position="left">
        <div class="float-btn" @click="handleHelp">
          <i class="icon-park-outline:help" />
        </div>
      </a-tooltip>
      
      <!-- 返回顶部 -->
      <a-back-top :visible-height="200">
        <a-tooltip content="返回顶部" position="left">
          <div class="float-btn">
            <i class="icon-park-outline:to-top" />
          </div>
        </a-tooltip>
      </a-back-top>
    </a-space>
  </div>
</template>

<script setup lang="ts">
const handleFeedback = () => {
  console.log('打开反馈')
}

const handleHelp = () => {
  console.log('打开帮助')
}
</script>

<style scoped>
.floating-buttons {
  position: fixed;
  right: 24px;
  bottom: 24px;
  z-index: 100;
}

.float-btn {
  width: 44px;
  height: 44px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: white;
  border-radius: 50%;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  cursor: pointer;
  transition: all 0.2s;
}

.float-btn:hover {
  transform: scale(1.1);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}
</style>
```

## API

### Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| visible-height | 显示高度 | `number` | `200` |
| target-container | 目标容器 | `string \| HTMLElement` | `-` |
| easing | 滚动动画 | `string` | `'quadInOut'` |
| duration | 滚动时间 | `number` | `500` |

### Slots

| 插槽名 | 说明 |
|--------|------|
| default | 自定义内容 |

## 相关资源

- [官方文档](https://arco.design/vue/component/back-top)
