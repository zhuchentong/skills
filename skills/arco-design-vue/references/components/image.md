# Image 图片

图片展示。

## 何时使用

- 需要展示图片时使用。
- 加载显示占位图。
- 加载失败显示错误图。

## 代码示例

### 基础用法

基础图片展示。

```vue
<template>
  <a-image
    src="https://example.com/image.jpg"
    alt="图片描述"
    width="200"
  />
</template>
```

### 图片占位

图片加载中显示占位图。

```vue
<template>
  <a-image
    src="https://example.com/image.jpg"
    width="200"
  >
    <template #loader>
      <div class="loader">加载中...</div>
    </template>
  </a-image>
</template>

<style>
.loader {
  width: 200px;
  height: 150px;
  background: #f7f8fa;
  display: flex;
  align-items: center;
  justify-content: center;
}
</style>
```

### 图片错误

图片加载失败显示错误图。

```vue
<template>
  <a-image
    src="https://example.com/error.jpg"
    width="200"
  >
    <template #error>
      <div class="error">
        <i class="icon-park-outline:image-error" style="font-size: 32px; color: #c9cdd4" />
        <div>加载失败</div>
      </div>
    </template>
  </a-image>
</template>

<style>
.error {
  width: 200px;
  height: 150px;
  background: #f7f8fa;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
}
</style>
```

### 渐进加载

渐进加载。

```vue
<template>
  <a-image
    src="https://example.com/image.jpg"
    preview
    width="200"
    :footer-position="'inner'"
  />
</template>
```

### 图片预览

图片预览功能。

```vue
<template>
  <a-image-preview-group>
    <a-space>
      <a-image
        src="https://example.com/image1.jpg"
        width="200"
      />
      <a-image
        src="https://example.com/image2.jpg"
        width="200"
      />
      <a-image
        src="https://example.com/image3.jpg"
        width="200"
      />
    </a-space>
  </a-image-preview-group>
</template>
```

### 自定义预览操作

自定义预览操作按钮。

```vue
<script setup lang="ts">
const visible = $ref(false)
</script>

<template>
  <a-space>
    <a-button @click="visible = true">预览</a-button>
    <a-image-preview v-model:visible="visible" src="https://example.com/image.jpg" />
  </a-space>
</template>
```

## API

### Image Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| src | 图片地址 | `string` | `-` |
| width | 宽度 | `string \| number` | `-` |
| height | 高度 | `string \| number` | `-` |
| title | 标题 | `string` | `-` |
| description | 描述 | `string` | `-` |
| preview | 是否开启预览 | `boolean` | `true` |
| fit | 图片填充方式 | `'contain' \| 'cover' \| 'fill' \| 'none' \| 'scale-down'` | `'cover'` |
| footer-position | 底部显示的位置 | `'inner' \| 'outer'` | `'inner'` |
| show-loader | 是否显示加载效果 | `boolean` | `true` |

### Image Events

| 事件名 | 说明 | 回调参数 |
|--------|------|----------|
| load | 图片加载完成时触发 | - |
| error | 图片加载失败时触发 | - |

### Image Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| loader | 加载中 | - |
| error | 错误状态 | - |
| extra | 额外操作 | - |

### ImagePreview Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| visible / v-model:visible | 是否可见 | `boolean` | `false` |
| src | 图片地址 | `string` | `-` |
| default-visible | 默认是否可见 | `boolean` | `false` |
| mask-closable | 点击遮罩是否关闭 | `boolean` | `true` |
| closable | 是否显示关闭按钮 | `boolean` | `true` |
| actions-layout | 操作栏布局 | `string[]` | `['fullScreen', 'rotateRight', 'rotateLeft', 'zoomIn', 'zoomOut', 'originalSize']` |
| popup-container | 弹出层挂载的容器 | `string \| HTMLElement` | `-` |

### ImagePreviewGroup Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| src-list | 图片列表 | `string[]` | `-` |
| current / v-model:current | 当前图片索引 | `number` | `0` |
| infinite | 是否无限循环 | `boolean` | `false` |
| visible / v-model:visible | 是否可见 | `boolean` | `false` |

## 最佳实践

### 1. 头像图片

```vue
<script setup lang="ts">
const user = $ref({
  avatar: 'https://example.com/avatar.jpg',
  name: '张三',
})
</script>

<template>
  <a-avatar :size="40">
    <a-image
      v-if="user.avatar"
      :src="user.avatar"
      :style="{ width: '100%', height: '100%', objectFit: 'cover' }"
    />
    <span v-else>{{ user.name[0] }}</span>
  </a-avatar>
</template>
```

### 2. 图片列表

```vue
<script setup lang="ts">
const images = $ref([
  { id: 1, url: 'https://example.com/image1.jpg', title: '图片 1' },
  { id: 2, url: 'https://example.com/image2.jpg', title: '图片 2' },
  { id: 3, url: 'https://example.com/image3.jpg', title: '图片 3' },
])
</script>

<template>
  <a-image-preview-group>
    <a-row :gutter="16">
      <a-col v-for="image in images" :key="image.id" :span="8">
        <a-image
          :src="image.url"
          :title="image.title"
          width="100%"
        />
      </a-col>
    </a-row>
  </a-image-preview-group>
</template>
```

### 3. 图片卡片

```vue
<script setup lang="ts">
const images = $ref([
  { id: 1, url: 'https://example.com/image1.jpg', title: '图片 1' },
  { id: 2, url: 'https://example.com/image2.jpg', title: '图片 2' },
])
</script>

<template>
  <a-row :gutter="16">
    <a-col v-for="image in images" :key="image.id" :span="8">
      <a-card :bordered="false" class="image-card">
        <template #cover>
          <a-image
            :src="image.url"
            :title="image.title"
            height="200"
          />
        </template>
        <a-card-meta :title="image.title" />
      </a-card>
    </a-col>
  </a-row>
</template>

<style scoped>
.image-card {
  overflow: hidden;
}
</style>
```

## 常见问题

### 1. 如何自定义加载样式？

```vue
<template>
  <a-image src="https://example.com/image.jpg" width="200">
    <template #loader>
      <div class="custom-loader">
        <a-spin />
      </div>
    </template>
  </a-image>
</template>

<style scoped>
.custom-loader {
  width: 200px;
  height: 150px;
  background: #f7f8fa;
  display: flex;
  align-items: center;
  justify-content: center;
}
</style>
```

### 2. 如何自定义错误样式？

```vue
<template>
  <a-image src="https://example.com/error.jpg" width="200">
    <template #error>
      <div class="custom-error">
        <i class="icon-park-outline:image-error" style="font-size: 48px; color: #c9cdd4" />
        <div class="mt-2">图片加载失败</div>
      </div>
    </template>
  </a-image>
</template>

<style scoped>
.custom-error {
  width: 200px;
  height: 150px;
  background: #f7f8fa;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
}
</style>
```

### 3. 如何禁用预览？

```vue
<template>
  <a-image
    src="https://example.com/image.jpg"
    :preview="false"
    width="200"
  />
</template>
```

## 与其他组件的配合

### 配合卡片使用

```vue
<script setup lang="ts">
const images = $ref([
  { id: 1, url: 'https://example.com/image1.jpg', title: '图片 1' },
])
</script>

<template>
  <a-card title="图片列表">
    <a-image-preview-group>
      <a-image
        v-for="image in images"
        :key="image.id"
        :src="image.url"
        :title="image.title"
        width="100%"
      />
    </a-image-preview-group>
  </a-card>
</template>
```

### 配合表格使用

```vue
<script setup lang="ts">
const data = $ref([
  { id: 1, name: '项目 1', image: 'https://example.com/image1.jpg' },
  { id: 2, name: '项目 2', image: 'https://example.com/image2.jpg' },
])
</script>

<template>
  <a-table :data="data">
    <a-table-column title="图片" data-index="image">
      <template #cell="{ record }">
        <a-image
          :src="record.image"
          width="60"
          height="60"
        />
      </template>
    </a-table-column>
    <a-table-column title="名称" data-index="name" />
  </a-table>
</template>
```

### 配合上传使用

```vue
<script setup lang="ts">
const fileList = $ref([
  { uid: '1', url: 'https://example.com/image1.jpg', name: 'image1.jpg' },
])

function handlePreview(file: any) {
  console.log('预览:', file)
}
</script>

<template>
  <a-upload
    :file-list="fileList"
    list-type="picture-card"
    @preview="handlePreview"
  />
</template>
```
