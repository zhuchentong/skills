# Affix 固钉组件

Affix 组件用于将元素固定在视口的某个位置。

## 目录

- [基础用法](#基础用法)
- [固定位置](#固定位置)
- [最佳实践](#最佳实践)

## 基础用法

### 顶部固定

```vue
<template>
  <div style="height: 2000px">
    <a-affix :offset-top="0">
      <div class="affix-demo">固定在顶部</div>
    </a-affix>
  </div>
</template>

<style scoped>
.affix-demo {
  padding: 10px 20px;
  background: var(--color-primary);
  color: white;
}
</style>
```

### 底部固定

```vue
<template>
  <div style="height: 2000px">
    <a-affix :offset-bottom="20">
      <div class="affix-demo">固定在底部</div>
    </a-affix>
  </div>
</template>
```

## 固定位置

### 自定义偏移

```vue
<template>
  <a-affix :offset-top="100">
    <a-button type="primary">距离顶部 100px</a-button>
  </a-affix>
</template>
```

### 指定容器

```vue
<template>
  <div ref="container" class="container" style="height: 400px; overflow: auto;">
    <div style="height: 1000px; padding: 10px;">
      <a-affix :target="() => container" :offset-top="10">
        <div class="affix-demo">固定在容器内</div>
      </a-affix>
      
      <p v-for="i in 50" :key="i">内容 {{ i }}</p>
    </div>
  </div>
</template>

<script setup lang="ts">
const container = ref<HTMLElement>()
</script>
```

### 固定状态变化

```vue
<template>
  <a-affix :offset-top="0" @change="handleChange">
    <div :class="['affix-demo', { fixed: isFixed }]">
      {{ isFixed ? '已固定' : '未固定' }}
    </div>
  </a-affix>
</template>

<script setup lang="ts">
const isFixed = ref(false)

const handleChange = (fixed: boolean) => {
  isFixed.value = fixed
  console.log('固定状态:', fixed)
}
</script>
```

## 最佳实践

### 1. 固定导航栏

```vue
<template>
  <div class="page">
    <a-affix :offset-top="0">
      <div class="nav-bar">
        <a-menu mode="horizontal" :selected-keys="[activeMenu]">
          <a-menu-item key="home">首页</a-menu-item>
          <a-menu-item key="products">产品</a-menu-item>
          <a-menu-item key="about">关于</a-menu-item>
        </a-menu>
      </div>
    </a-affix>
    
    <div class="content">
      <!-- 页面内容 -->
    </div>
  </div>
</template>

<script setup lang="ts">
const activeMenu = ref('home')
</script>

<style scoped>
.nav-bar {
  background: white;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.content {
  padding: 20px;
}
</style>
```

### 2. 固定工具栏

```vue
<template>
  <div class="editor-page">
    <div class="editor-content">
      <!-- 编辑器内容 -->
    </div>
    
    <a-affix :offset-bottom="20">
      <div class="toolbar">
        <a-space>
          <a-button type="primary" :loading="saving" @click="handleSave">
            保存
          </a-button>
          <a-button @click="handlePreview">预览</a-button>
          <a-button @click="handlePublish">发布</a-button>
        </a-space>
      </div>
    </a-affix>
  </div>
</template>

<script setup lang="ts">
const saving = ref(false)

const handleSave = async () => {
  saving.value = true
  try {
    // 保存逻辑
    Message.success('保存成功')
  } finally {
    saving.value = false
  }
}

const handlePreview = () => {}
const handlePublish = () => {}
</script>

<style scoped>
.toolbar {
  position: fixed;
  right: 20px;
  padding: 12px 20px;
  background: white;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}
</style>
```

### 3. 侧边目录

```vue
<template>
  <div class="article-page">
    <a-row :gutter="24">
      <a-col :span="18">
        <div class="article-content">
          <!-- 文章内容 -->
        </div>
      </a-col>
      
      <a-col :span="6">
        <a-affix :offset-top="80">
          <div class="toc">
            <div class="toc-title">目录</div>
            <a-anchor :scroll-container="scrollContainer">
              <a-anchor-link href="#section1">第一章</a-anchor-link>
              <a-anchor-link href="#section2">第二章</a-anchor-link>
              <a-anchor-link href="#section3">第三章</a-anchor-link>
            </a-anchor>
          </div>
        </a-affix>
      </a-col>
    </a-row>
  </div>
</template>

<script setup lang="ts">
const scrollContainer = ref()
</script>

<style scoped>
.toc {
  padding: 16px;
  background: white;
  border-radius: 4px;
}

.toc-title {
  font-weight: 500;
  margin-bottom: 12px;
}
</style>
```

## API

### Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| offset-top | 顶部偏移量 | `number` | `0` |
| offset-bottom | 底部偏移量 | `number` | `-` |
| target | 滚动容器 | `string \| Window \| HTMLElement` | `-` |
| target-container | 目标容器 | `string \| Window \| HTMLElement` | `-` |

### Events

| 事件名 | 说明 | 参数 |
|--------|------|------|
| change | 固定状态变化时触发 | `fixed: boolean` |

### Methods

| 方法名 | 说明 |
|--------|------|
| updatePosition | 更新位置 |

## 相关资源

- [官方文档](https://arco.design/vue/component/affix)
