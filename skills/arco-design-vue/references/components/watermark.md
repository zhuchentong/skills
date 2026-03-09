# Watermark 水印组件

Watermark 组件用于在页面上添加水印。

## 目录

- [基础用法](#基础用法)
- [水印配置](#水印配置)
- [最佳实践](#最佳实践)

## 基础用法

### 文字水印

```vue
<template>
  <a-watermark content="水印文字">
    <div style="height: 300px; background: #f5f5f5">
      <p v-for="i in 10" :key="i">内容 {{ i }}</p>
    </div>
  </a-watermark>
</template>
```

### 多行文字水印

```vue
<template>
  <a-watermark :content="['水印第一行', '水印第二行']">
    <div style="height: 300px">
      <p v-for="i in 10" :key="i">内容 {{ i }}</p>
    </div>
  </a-watermark>
</template>
```

### 图片水印

```vue
<template>
  <a-watermark image="/logo.png">
    <div style="height: 300px">
      <p v-for="i in 10" :key="i">内容 {{ i }}</p>
    </div>
  </a-watermark>
</template>
```

## 水印配置

### 旋转角度

```vue
<template>
  <a-watermark content="水印" :rotate="-22">
    <div style="height: 300px">
      <p v-for="i in 10" :key="i">内容 {{ i }}</p>
    </div>
  </a-watermark>
</template>
```

### 间距设置

```vue
<template>
  <a-watermark content="水印" :gap="[100, 100]">
    <div style="height: 300px">
      <p v-for="i in 10" :key="i">内容 {{ i }}</p>
    </div>
  </a-watermark>
</template>
```

### 透明度

```vue
<template>
  <a-watermark content="水印" :alpha="0.5">
    <div style="height: 300px">
      <p v-for="i in 10" :key="i">内容 {{ i }}</p>
    </div>
  </a-watermark>
</template>
```

### 字体配置

```vue
<template>
  <a-watermark
    content="水印"
    :font="{
      fontSize: 16,
      color: '#ff0000',
      fontWeight: 'bold'
    }"
  >
    <div style="height: 300px">
      <p v-for="i in 10" :key="i">内容 {{ i }}</p>
    </div>
  </a-watermark>
</template>
```

### 交错排列

```vue
<template>
  <a-watermark content="水印" staggered>
    <div style="height: 300px">
      <p v-for="i in 10" :key="i">内容 {{ i }}</p>
    </div>
  </a-watermark>
</template>
```

## 最佳实践

### 1. 文档保护

```vue
<template>
  <a-watermark
    :content="['内部文档', '禁止外传']"
    :font="{ fontSize: 14, color: 'rgba(0, 0, 0, 0.15)' }"
    :gap="[80, 80]"
    staggered
  >
    <div class="document-content">
      <h1>机密文档</h1>
      <p>这是文档内容...</p>
    </div>
  </a-watermark>
</template>

<style scoped>
.document-content {
  min-height: 500px;
  padding: 24px;
  background: white;
}
</style>
```

### 2. 用户专属水印

```vue
<template>
  <a-watermark
    :content="[userInfo.name, userInfo.department]"
    :font="{ fontSize: 12 }"
    :alpha="0.3"
  >
    <div class="page-content">
      <!-- 页面内容 -->
    </div>
  </a-watermark>
</template>

<script setup lang="ts">
const userInfo = reactive({
  name: '张三',
  department: '技术部'
})
</script>
```

### 3. 品牌水印

```vue
<template>
  <a-watermark
    :image="brandLogo"
    :width="120"
    :height="60"
    :alpha="0.1"
    :gap="[200, 200]"
  >
    <div class="brand-page">
      <!-- 页面内容 -->
    </div>
  </a-watermark>
</template>

<script setup lang="ts">
const brandLogo = '/logo.png'
</script>
```

### 4. 预览保护

```vue
<template>
  <div class="preview-page">
    <a-watermark
      content="预览模式"
      :font="{ fontSize: 20, color: '#ff7d00' }"
      :alpha="0.5"
      :rotate="-30"
      :gap="[150, 150]"
      staggered
    >
      <div class="preview-content">
        <a-result status="info" title="预览模式">
          <template #subtitle>
            当前为预览模式，部分功能受限
          </template>
          <template #extra>
            <a-button type="primary">立即购买</a-button>
          </template>
        </a-result>
      </div>
    </a-watermark>
  </div>
</template>
```

### 5. 防篡改水印

```vue
<template>
  <a-watermark
    :content="watermarkText"
    anti-tamper
    :font="{ fontSize: 12 }"
  >
    <div class="secure-content">
      <!-- 受保护内容 -->
    </div>
  </a-watermark>
</template>

<script setup lang="ts">
const watermarkText = computed(() => {
  const user = '张三'
  const time = new Date().toLocaleString()
  return [user, time]
})
</script>
```

### 6. 打印水印

```vue
<template>
  <a-watermark
    content="打印副本"
    :font="{ fontSize: 16 }"
    :alpha="0.2"
  >
    <div class="print-content">
      <!-- 打印内容 -->
    </div>
  </a-watermark>
</template>

<style scoped>
@media print {
  .print-content {
    padding: 20mm;
  }
}
</style>
```

## API

### Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| content | 水印内容 | `string \| string[]` | `-` |
| image | 图片水印 | `string` | `-` |
| width | 水印宽度 | `number` | `-` |
| height | 水印高度 | `number` | `-` |
| gap | 水印间距 | `[number, number]` | `[100, 100]` |
| offset | 水印偏移 | `[number, number]` | `-` |
| rotate | 旋转角度 | `number` | `-22` |
| font | 字体配置 | `WatermarkFont` | `-` |
| alpha | 透明度 | `number` | `1` |
| z-index | 层级 | `number` | `-` |
| anti-tamper | 防篡改 | `boolean` | `false` |
| grayscale | 灰度 | `boolean` | `false` |
| repeat | 重复 | `boolean` | `true` |
| staggered | 交错排列 | `boolean` | `false` |

### WatermarkFont

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| fontSize | 字体大小 | `number` | `14` |
| color | 字体颜色 | `string` | `rgba(0, 0, 0, 0.15)` |
| fontWeight | 字体粗细 | `string` | `normal` |
| fontFamily | 字体 | `string` | `-` |
| fontStyle | 字体样式 | `string` | `normal` |

## 相关资源

- [官方文档](https://arco.design/vue/component/watermark)
