# Carousel 图片轮播

用于展示一组图片或内容。

## 何时使用

- 需要展示一组图片或内容卡片时。
- 需要突出展示某些重要信息时。

## 代码示例

### 基础用法

基础图片轮播。

```vue
<template>
  <a-carousel style="width: 600px; height: 300px;">
    <a-carousel-item v-for="index in 5" :key="index">
      <div :style="{
        width: '100%',
        height: '300px',
        background: `hsl(${index * 60}, 70%, 70%)`,
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        fontSize: '24px',
        color: '#fff',
      }">
        {{ index }}
      </div>
    </a-carousel-item>
  </a-carousel>
</template>
```

### 自动切换

自动切换。

```vue
<template>
  <a-carousel auto-play style="width: 600px; height: 300px;">
    <a-carousel-item v-for="index in 5" :key="index">
      <div :style="{
        width: '100%',
        height: '300px',
        background: `hsl(${index * 60}, 70%, 70%)`,
      }">
        {{ index }}
      </div>
    </a-carousel-item>
  </a-carousel>
</template>
```

### 指示器位置

指示器位置。

```vue
<template>
  <a-space direction="vertical">
    <a-carousel indicator-position="bottom" style="width: 600px; height: 300px;">
      <a-carousel-item v-for="index in 3" :key="index">
        <div :style="{ width: '100%', height: '300px', background: '#3370ff' }">
          {{ index }}
        </div>
      </a-carousel-item>
    </a-carousel>
    
    <a-carousel indicator-position="left" style="width: 600px; height: 300px;">
      <a-carousel-item v-for="index in 3" :key="index">
        <div :style="{ width: '100%', height: '300px', background: '#3370ff' }">
          {{ index }}
        </div>
      </a-carousel-item>
    </a-carousel>
  </a-space>
</template>
```

### 切换动画

切换动画类型。

```vue
<template>
  <a-space direction="vertical">
    <a-carousel animation-name="fade" style="width: 600px; height: 300px;">
      <a-carousel-item v-for="index in 3" :key="index">
        <div :style="{ width: '100%', height: '300px', background: '#3370ff' }">
          Fade {{ index }}
        </div>
      </a-carousel-item>
    </a-carousel>
    
    <a-carousel animation-name="slide" style="width: 600px; height: 300px;">
      <a-carousel-item v-for="index in 3" :key="index">
        <div :style="{ width: '100%', height: '300px', background: '#14c9c9' }">
          Slide {{ index }}
        </div>
      </a-carousel-item>
    </a-carousel>
  </a-space>
</template>
```

### 卡片模式

卡片模式。

```vue
<template>
  <a-carousel
    auto-play
    animation-name="card"
    style="width: 600px; height: 300px;"
  >
    <a-carousel-item v-for="index in 5" :key="index">
      <div :style="{
        width: '100%',
        height: '300px',
        background: `hsl(${index * 60}, 70%, 70%)`,
      }">
        {{ index }}
      </div>
    </a-carousel-item>
  </a-carousel>
</template>
```

### 方向

切换方向。

```vue
<template>
  <a-space direction="vertical">
    <a-carousel direction="horizontal" style="width: 600px; height: 200px;">
      <a-carousel-item v-for="index in 3" :key="index">
        <div :style="{ width: '100%', height: '200px', background: '#3370ff' }">
          Horizontal {{ index }}
        </div>
      </a-carousel-item>
    </a-carousel>
    
    <a-carousel direction="vertical" style="width: 600px; height: 200px;">
      <a-carousel-item v-for="index in 3" :key="index">
        <div :style="{ width: '100%', height: '200px', background: '#14c9c9' }">
          Vertical {{ index }}
        </div>
      </a-carousel-item>
    </a-carousel>
  </a-space>
</template>
```

### 移动端预览

移动端预览。

```vue
<template>
  <a-carousel
    style="width: 100%; height: 300px;"
    :preview-props="{ visible: true }"
  >
    <a-carousel-item v-for="index in 5" :key="index">
      <img
        :src="`https://example.com/image${index}.jpg`"
        :style="{ width: '100%', height: '300px', objectFit: 'cover' }"
      />
    </a-carousel-item>
  </a-carousel>
</template>
```

## API

### Carousel Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| current / v-model:current | 当前轮播项索引 | `number` | `-` |
| auto-play | 是否自动轮播 | `boolean` | `false` |
| interval | 自动轮播间隔 | `number` | `3000` |
| indicator-type | 指示器类型 | `'dot' \| 'line' \| 'slider'` | `'dot'` |
| indicator-position | 指示器位置 | `'bottom' \| 'top' \| 'left' \| 'right' \| 'outer'` | `'bottom'` |
| arrow | 箭头显示方式 | `'always' \| 'hover' \| 'never'` | `'always'` |
| direction | 轮播方向 | `'horizontal' \| 'vertical'` | `'horizontal'` |
| animation-name | 动画类型 | `'slide' \| 'fade' \| 'card'` | `'slide'` |
| show-arrow | 是否显示箭头 | `boolean \| 'always' \| 'hover' \| 'never'` | `true` |
| trigger | 触发方式 | `'click' \| 'hover'` | `'click'` |
| move-speed | 移动速度 | `number` | `500` |

### Carousel Events

| 事件名 | 说明 | 回调参数 |
|--------|------|----------|
| change | 轮播项切换时触发 | index: `number` |
| click | 点击轮播项时触发 | index: `number` |

### CarouselItem Props

无特殊属性

### Carousel Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| indicator | 指示器 | index: `number` |
| extra | 额外内容 | - |

## 最佳实践

### 1. 首页轮播

```vue
<script setup lang="ts">
const banners = $ref([
  { id: 1, image: 'https://example.com/banner1.jpg', title: 'Banner 1' },
  { id: 2, image: 'https://example.com/banner2.jpg', title: 'Banner 2' },
  { id: 3, image: 'https://example.com/banner3.jpg', title: 'Banner 3' },
])
</script>

<template>
  <a-carousel
    auto-play
    :interval="5000"
    indicator-type="line"
    style="width: 100%; height: 400px;"
  >
    <a-carousel-item v-for="banner in banners" :key="banner.id">
      <div :style="{ position: 'relative', width: '100%', height: '400px' }">
        <img
          :src="banner.image"
          :style="{ width: '100%', height: '100%', objectFit: 'cover' }"
        />
        <div :style="{
          position: 'absolute',
          bottom: '40px',
          left: '40px',
          color: '#fff',
          fontSize: '32px',
          fontWeight: 'bold',
        }">
          {{ banner.title }}
        </div>
      </div>
    </a-carousel-item>
  </a-carousel>
</template>
```

### 2. 产品展示

```vue
<script setup lang="ts">
const products = $ref([
  { id: 1, name: '产品 1', image: 'https://example.com/product1.jpg' },
  { id: 2, name: '产品 2', image: 'https://example.com/product2.jpg' },
  { id: 3, name: '产品 3', image: 'https://example.com/product3.jpg' },
])
</script>

<template>
  <a-carousel animation-name="card" style="width: 100%; height: 400px;">
    <a-carousel-item v-for="product in products" :key="product.id">
      <a-card>
        <template #cover>
          <img :src="product.image" style="height: 300px; object-fit: cover" />
        </template>
        <a-card-meta :title="product.name" />
      </a-card>
    </a-carousel-item>
  </a-carousel>
</template>
```

### 3. 图片画廊

```vue
<script setup lang="ts">
const images = $ref([
  'https://example.com/image1.jpg',
  'https://example.com/image2.jpg',
  'https://example.com/image3.jpg',
])
</script>

<template>
  <a-carousel
    auto-play
    :interval="3000"
    style="width: 100%; max-width: 800px; height: 600px;"
  >
    <a-carousel-item v-for="(image, index) in images" :key="index">
      <img
        :src="image"
        :style="{ width: '100%', height: '600px', objectFit: 'cover' }"
      />
    </a-carousel-item>
  </a-carousel>
</template>
```

## 常见问题

### 1. 如何控制轮播速度？

使用 `interval` 属性：

```vue
<template>
  <a-carousel auto-play :interval="5000">
    <!-- items -->
  </a-carousel>
</template>
```

### 2. 如何隐藏指示器？

设置 `indicator-type` 为空或使用 CSS：

```vue
<template>
  <a-carousel style="--arco-carousel-indicator-display: none">
    <!-- items -->
  </a-carousel>
</template>
```

### 3. 如何手动切换轮播？

使用 `v-model:current`：

```vue
<script setup lang="ts">
let current = $ref(0)

function next() {
  current.value = (current.value + 1) % 5
}

function prev() {
  current.value = (current.value - 1 + 5) % 5
}
</script>

<template>
  <div>
    <a-carousel v-model:current="current">
      <!-- items -->
    </a-carousel>
    <a-space class="mt-4">
      <a-button @click="prev">上一个</a-button>
      <a-button @click="next">下一个</a-button>
    </a-space>
  </div>
</template>
```

### 4. 如何实现淡入淡出效果？

使用 `animation-name="fade"`：

```vue
<template>
  <a-carousel animation-name="fade">
    <!-- items -->
  </a-carousel>
</template>
```

## 与其他组件的配合

### 配合卡片使用

```vue
<script setup lang="ts">
const items = $ref([
  { id: 1, title: '项目 1', description: '描述 1' },
  { id: 2, title: '项目 2', description: '描述 2' },
])
</script>

<template>
  <a-carousel style="width: 600px; height: 300px;">
    <a-carousel-item v-for="item in items" :key="item.id">
      <a-card :title="item.title" style="height: 100%">
        {{ item.description }}
      </a-card>
    </a-carousel-item>
  </a-carousel>
</template>
```

### 配合图片预览使用

```vue
<script setup lang="ts">
const images = $ref([
  'https://example.com/image1.jpg',
  'https://example.com/image2.jpg',
])

let previewVisible = $ref(false)
let previewIndex = $ref(0)

function handlePreview(index: number) {
  previewIndex = index
  previewVisible = true
}
</script>

<template>
  <a-carousel style="width: 600px; height: 400px;">
    <a-carousel-item
      v-for="(image, index) in images"
      :key="index"
      @click="handlePreview(index)"
    >
      <img
        :src="image"
        :style="{ width: '100%', height: '400px', objectFit: 'cover', cursor: 'pointer' }"
      />
    </a-carousel-item>
  </a-carousel>
</template>
```

### 配合按钮使用

```vue
<script setup lang="ts">
let current = $ref(0)
const total = 5
</script>

<template>
  <div>
    <a-carousel v-model:current="current" style="width: 600px; height: 300px;">
      <a-carousel-item v-for="index in total" :key="index">
        <div :style="{ width: '100%', height: '300px', background: '#3370ff' }">
          {{ index }}
        </div>
      </a-carousel-item>
    </a-carousel>
    <a-space class="mt-4">
      <a-button @click="current = Math.max(0, current - 1)">上一个</a-button>
      <a-button @click="current = Math.min(total - 1, current + 1)">下一个</a-button>
    </a-space>
  </div>
</template>
```
