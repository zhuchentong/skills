# Anchor 锚点组件

Anchor 组件用于页面内锚点导航，快速定位页面内容。

## 目录

- [基础用法](#基础用法)
- [锚点配置](#锚点配置)
- [最佳实践](#最佳实践)

## 基础用法

### 简单锚点

```vue
<template>
  <a-anchor>
    <a-anchor-link href="#section1">第一章</a-anchor-link>
    <a-anchor-link href="#section2">第二章</a-anchor-link>
    <a-anchor-link href="#section3">第三章</a-anchor-link>
  </a-anchor>
</template>
```

### 带层级锚点

```vue
<template>
  <a-anchor>
    <a-anchor-link href="#section1">
      第一章
      <a-anchor-link href="#section1-1">1.1 小节</a-anchor-link>
      <a-anchor-link href="#section1-2">1.2 小节</a-anchor-link>
    </a-anchor-link>
    <a-anchor-link href="#section2">
      第二章
      <a-anchor-link href="#section2-1">2.1 小节</a-anchor-link>
    </a-anchor-link>
  </a-anchor>
</template>
```

### 隐藏轴线

```vue
<template>
  <a-anchor line-less>
    <a-anchor-link href="#section1">第一章</a-anchor-link>
    <a-anchor-link href="#section2">第二章</a-anchor-link>
  </a-anchor>
</template>
```

## 锚点配置

### 指定滚动容器

```vue
<template>
  <div ref="scrollContainer" class="scroll-container">
    <a-anchor :scroll-container="scrollContainer">
      <a-anchor-link href="#section1">第一章</a-anchor-link>
      <a-anchor-link href="#section2">第二章</a-anchor-link>
    </a-anchor>
    
    <div id="section1">第一章内容</div>
    <div id="section2">第二章内容</div>
  </div>
</template>

<script setup lang="ts">
const scrollContainer = ref<HTMLElement>()
</script>

<style scoped>
.scroll-container {
  height: 400px;
  overflow: auto;
}
</style>
```

### 平滑滚动

```vue
<template>
  <a-anchor smooth>
    <a-anchor-link href="#section1">第一章</a-anchor-link>
    <a-anchor-link href="#section2">第二章</a-anchor-link>
  </a-anchor>
</template>
```

### 监听变化

```vue
<template>
  <a-anchor @change="handleChange" @select="handleSelect">
    <a-anchor-link href="#section1">第一章</a-anchor-link>
    <a-anchor-link href="#section2">第二章</a-anchor-link>
  </a-anchor>
</template>

<script setup lang="ts">
const handleChange = (hash: string) => {
  console.log('锚点变化:', hash)
}

const handleSelect = (hash: string | undefined, preHash: string) => {
  console.log('选择锚点:', hash, '上一个:', preHash)
}
</script>
```

## 最佳实践

### 1. 文档目录

```vue
<template>
  <div class="document-page">
    <a-row :gutter="24">
      <a-col :span="18">
        <div ref="contentRef" class="document-content">
          <h2 id="overview">概述</h2>
          <p>这是概述内容...</p>
          
          <h2 id="getting-started">快速开始</h2>
          <p>这是快速开始内容...</p>
          
          <h3 id="installation">安装</h3>
          <p>这是安装说明...</p>
          
          <h3 id="usage">使用</h3>
          <p>这是使用说明...</p>
          
          <h2 id="api">API</h2>
          <p>这是 API 文档...</p>
        </div>
      </a-col>
      
      <a-col :span="6">
        <a-affix :offset-top="80">
          <div class="toc">
            <div class="toc-title">目录</div>
            <a-anchor
              :scroll-container="contentRef"
              change-hash
              smooth
            >
              <a-anchor-link href="#overview">概述</a-anchor-link>
              <a-anchor-link href="#getting-started">
                快速开始
                <a-anchor-link href="#installation">安装</a-anchor-link>
                <a-anchor-link href="#usage">使用</a-anchor-link>
              </a-anchor-link>
              <a-anchor-link href="#api">API</a-anchor-link>
            </a-anchor>
          </div>
        </a-affix>
      </a-col>
    </a-row>
  </div>
</template>

<script setup lang="ts">
const contentRef = ref<HTMLElement>()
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

### 2. API 文档导航

```vue
<template>
  <div class="api-doc">
    <a-row :gutter="24">
      <a-col :span="6">
        <a-affix :offset-top="20">
          <a-card title="API 文档">
            <a-anchor @select="handleSelect">
              <a-anchor-link
                v-for="section in sections"
                :key="section.id"
                :href="'#' + section.id"
              >
                {{ section.title }}
              </a-anchor-link>
            </a-anchor>
          </a-card>
        </a-affix>
      </a-col>
      
      <a-col :span="18">
        <a-space direction="vertical" :size="32">
          <section
            v-for="section in sections"
            :id="section.id"
            :key="section.id"
          >
            <h2>{{ section.title }}</h2>
            <div v-html="section.content" />
          </section>
        </a-space>
      </a-col>
    </a-row>
  </div>
</template>

<script setup lang="ts">
const sections = ref([
  { id: 'props', title: 'Props', content: '...' },
  { id: 'events', title: 'Events', content: '...' },
  { id: 'methods', title: 'Methods', content: '...' },
  { id: 'slots', title: 'Slots', content: '...' }
])

const handleSelect = (hash: string | undefined) => {
  console.log('跳转到:', hash)
}
</script>
```

### 3. 表单步骤导航

```vue
<template>
  <div class="form-page">
    <a-row :gutter="24">
      <a-col :span="6">
        <a-affix :offset-top="20">
          <a-card title="表单导航">
            <a-anchor
              :scroll-container="scrollContainer"
              @select="handleSelect"
            >
              <a-anchor-link href="#basic">基本信息</a-anchor-link>
              <a-anchor-link href="#contact">联系方式</a-anchor-link>
              <a-anchor-link href="#work">工作信息</a-anchor-link>
              <a-anchor-link href="#education">教育经历</a-anchor-link>
            </a-anchor>
          </a-card>
        </a-affix>
      </a-col>
      
      <a-col :span="18">
        <div ref="scrollContainer" class="form-container">
          <a-form :model="form" layout="vertical">
            <section id="basic">
              <h3>基本信息</h3>
              <!-- 表单字段 -->
            </section>
            
            <section id="contact">
              <h3>联系方式</h3>
              <!-- 表单字段 -->
            </section>
            
            <section id="work">
              <h3>工作信息</h3>
              <!-- 表单字段 -->
            </section>
            
            <section id="education">
              <h3>教育经历</h3>
              <!-- 表单字段 -->
            </section>
          </a-form>
        </div>
      </a-col>
    </a-row>
  </div>
</template>
```

## API

### Anchor Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| boundary | 滚动边界 | `'start' \| 'center' \| 'end' \| 'nearest' \| number` | `'start'` |
| line-less | 隐藏轴线 | `boolean` | `false` |
| scroll-container | 滚动容器 | `string \| Window \| HTMLElement` | `-` |
| change-hash | 改变 URL hash | `boolean` | `true` |
| smooth | 平滑滚动 | `boolean` | `true` |

### Anchor Events

| 事件名 | 说明 | 参数 |
|--------|------|------|
| change | 锚点变化时触发 | `hash: string` |
| select | 点击锚点时触发 | `hash: string \| undefined, preHash: string` |

### AnchorLink Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| href | 锚点链接 | `string` | `-` |
| title | 标题 | `string` | `-` |

### AnchorLink Slots

| 插槽名 | 说明 |
|--------|------|
| default | 子锚点 |

## 相关资源

- [官方文档](https://arco.design/vue/component/anchor)
