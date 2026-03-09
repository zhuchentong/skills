# Grid 栅格

24 栅格系统，迅速简便地创建布局。

## 何时使用

- 需要进行布局设计时。
- 需要响应式布局时。

## 代码示例

### 基础用法

基础栅格布局。

```vue
<template>
  <div class="grid-demo">
    <a-row>
      <a-col :span="24">
        <div class="col-demo">24</div>
      </a-col>
    </a-row>
    <a-row>
      <a-col :span="12">
        <div class="col-demo">12</div>
      </a-col>
      <a-col :span="12">
        <div class="col-demo">12</div>
      </a-col>
    </a-row>
    <a-row>
      <a-col :span="8">
        <div class="col-demo">8</div>
      </a-col>
      <a-col :span="8">
        <div class="col-demo">8</div>
      </a-col>
      <a-col :span="8">
        <div class="col-demo">8</div>
      </a-col>
    </a-row>
    <a-row>
      <a-col :span="6">
        <div class="col-demo">6</div>
      </a-col>
      <a-col :span="6">
        <div class="col-demo">6</div>
      </a-col>
      <a-col :span="6">
        <div class="col-demo">6</div>
      </a-col>
      <a-col :span="6">
        <div class="col-demo">6</div>
      </a-col>
    </a-row>
  </div>
</template>

<style scoped>
.grid-demo {
  padding: 16px;
  background: #f7f8fa;
}

.col-demo {
  padding: 16px;
  background: rgb(var(--primary-6));
  color: #fff;
  text-align: center;
  margin-bottom: 16px;
}
</style>
```

### 间距

使用 `gutter` 设置间距。

```vue
<template>
  <div class="grid-demo">
    <a-row :gutter="16">
      <a-col :span="6">
        <div class="col-demo">6</div>
      </a-col>
      <a-col :span="6">
        <div class="col-demo">6</div>
      </a-col>
      <a-col :span="6">
        <div class="col-demo">6</div>
      </a-col>
      <a-col :span="6">
        <div class="col-demo">6</div>
      </a-col>
    </a-row>
  </div>
</template>

<style scoped>
.grid-demo {
  padding: 16px;
  background: #f7f8fa;
}

.col-demo {
  padding: 16px;
  background: rgb(var(--primary-6));
  color: #fff;
  text-align: center;
}
</style>
```

### 响应式

响应式布局。

```vue
<template>
  <div class="grid-demo">
    <a-row :gutter="16">
      <a-col :xs="24" :sm="12" :md="8" :lg="6" :xl="4">
        <div class="col-demo">col</div>
      </a-col>
      <a-col :xs="24" :sm="12" :md="8" :lg="6" :xl="4">
        <div class="col-demo">col</div>
      </a-col>
      <a-col :xs="24" :sm="12" :md="8" :lg="6" :xl="4">
        <div class="col-demo">col</div>
      </a-col>
      <a-col :xs="24" :sm="12" :md="8" :lg="6" :xl="4">
        <div class="col-demo">col</div>
      </a-col>
      <a-col :xs="24" :sm="12" :md="8" :lg="6" :xl="4">
        <div class="col-demo">col</div>
      </a-col>
      <a-col :xs="24" :sm="12" :md="8" :lg="6" :xl="4">
        <div class="col-demo">col</div>
      </a-col>
    </a-row>
  </div>
</template>

<style scoped>
.grid-demo {
  padding: 16px;
  background: #f7f8fa;
}

.col-demo {
  padding: 16px;
  background: rgb(var(--primary-6));
  color: #fff;
  text-align: center;
  margin-bottom: 16px;
}
</style>
```

### 偏移

使用 `offset` 设置偏移。

```vue
<template>
  <div class="grid-demo">
    <a-row>
      <a-col :span="6" :offset="6">
        <div class="col-demo">6</div>
      </a-col>
      <a-col :span="6" :offset="6">
        <div class="col-demo">6</div>
      </a-col>
    </a-row>
  </div>
</template>

<style scoped>
.grid-demo {
  padding: 16px;
  background: #f7f8fa;
}

.col-demo {
  padding: 16px;
  background: rgb(var(--primary-6));
  color: #fff;
  text-align: center;
}
</style>
```

### 排序

使用 `order` 设置排序。

```vue
<template>
  <div class="grid-demo">
    <a-row>
      <a-col :span="6" :order="4">
        <div class="col-demo">1 col-order-4</div>
      </a-col>
      <a-col :span="6" :order="3">
        <div class="col-demo">2 col-order-3</div>
      </a-col>
      <a-col :span="6" :order="2">
        <div class="col-demo">3 col-order-2</div>
      </a-col>
      <a-col :span="6" :order="1">
        <div class="col-demo">4 col-order-1</div>
      </a-col>
    </a-row>
  </div>
</template>

<style scoped>
.grid-demo {
  padding: 16px;
  background: #f7f8fa;
}

.col-demo {
  padding: 16px;
  background: rgb(var(--primary-6));
  color: #fff;
  text-align: center;
}
</style>
```

### Flex 布局

使用 Flex 布局。

```vue
<template>
  <div class="grid-demo">
    <a-row justify="center">
      <a-col :span="4">
        <div class="col-demo">col-4</div>
      </a-col>
      <a-col :span="4">
        <div class="col-demo">col-4</div>
      </a-col>
      <a-col :span="4">
        <div class="col-demo">col-4</div>
      </a-col>
      <a-col :span="4">
        <div class="col-demo">col-4</div>
      </a-col>
    </a-row>
    
    <a-row justify="space-between">
      <a-col :span="4">
        <div class="col-demo">col-4</div>
      </a-col>
      <a-col :span="4">
        <div class="col-demo">col-4</div>
      </a-col>
      <a-col :span="4">
        <div class="col-demo">col-4</div>
      </a-col>
      <a-col :span="4">
        <div class="col-demo">col-4</div>
      </a-col>
    </a-row>
    
    <a-row justify="space-around">
      <a-col :span="4">
        <div class="col-demo">col-4</div>
      </a-col>
      <a-col :span="4">
        <div class="col-demo">col-4</div>
      </a-col>
      <a-col :span="4">
        <div class="col-demo">col-4</div>
      </a-col>
      <a-col :span="4">
        <div class="col-demo">col-4</div>
      </a-col>
    </a-row>
  </div>
</template>

<style scoped>
.grid-demo {
  padding: 16px;
  background: #f7f8fa;
}

.col-demo {
  padding: 16px;
  background: rgb(var(--primary-6));
  color: #fff;
  text-align: center;
  margin-bottom: 16px;
}
</style>
```

### 对齐

使用 `align` 设置对齐方式。

```vue
<template>
  <div class="grid-demo">
    <a-row align="start">
      <a-col :span="6">
        <div class="col-demo" style="height: 80px;">col-6</div>
      </a-col>
      <a-col :span="6">
        <div class="col-demo" style="height: 40px;">col-6</div>
      </a-col>
      <a-col :span="6">
        <div class="col-demo" style="height: 60px;">col-6</div>
      </a-col>
      <a-col :span="6">
        <div class="col-demo" style="height: 100px;">col-6</div>
      </a-col>
    </a-row>
    
    <a-row align="center">
      <a-col :span="6">
        <div class="col-demo" style="height: 80px;">col-6</div>
      </a-col>
      <a-col :span="6">
        <div class="col-demo" style="height: 40px;">col-6</div>
      </a-col>
      <a-col :span="6">
        <div class="col-demo" style="height: 60px;">col-6</div>
      </a-col>
      <a-col :span="6">
        <div class="col-demo" style="height: 100px;">col-6</div>
      </a-col>
    </a-row>
    
    <a-row align="end">
      <a-col :span="6">
        <div class="col-demo" style="height: 80px;">col-6</div>
      </a-col>
      <a-col :span="6">
        <div class="col-demo" style="height: 40px;">col-6</div>
      </a-col>
      <a-col :span="6">
        <div class="col-demo" style="height: 60px;">col-6</div>
      </a-col>
      <a-col :span="6">
        <div class="col-demo" style="height: 100px;">col-6</div>
      </a-col>
    </a-row>
  </div>
</template>

<style scoped>
.grid-demo {
  padding: 16px;
  background: #f7f8fa;
}

.col-demo {
  padding: 16px;
  background: rgb(var(--primary-6));
  color: #fff;
  text-align: center;
  margin-bottom: 16px;
}
</style>
```

## API

### Row Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| gutter | 栅格间隔 | `number \| ResponsiveValue` | `0` |
| justify | 水平排列方式 | `'start' \| 'center' \| 'end' \| 'space-around' \| 'space-between'` | `'start'` |
| align | 垂直排列方式 | `'start' \| 'center' \| 'end' \| 'stretch'` | `'start'` |
| div | 开启后不包含 Row 样式 | `boolean` | `false` |
| wrap | 是否开启换行 | `boolean` | `true` |

### Col Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| span | 栅格占位格数 | `number` | `-` |
| offset | 栅格左侧的间隔格数 | `number` | `0` |
| order | 栅格顺序 | `number` | `-` |
| xs | `<576px` 响应式栅格 | `number \| object` | `-` |
| sm | `>=576px` 响应式栅格 | `number \| object` | `-` |
| md | `>=768px` 响应式栅格 | `number \| object` | `-` |
| lg | `>=992px` 响应式栅格 | `number \| object` | `-` |
| xl | `>=1200px` 响应式栅格 | `number \| object` | `-` |
| xxl | `>=1600px` 响应式栅格 | `number \| object` | `-` |
| flex | flex 布局属性 | `string \| number` | `-` |

## 最佳实践

### 1. 表单布局

```vue
<script setup lang="ts">
const form = $ref({
  name: '',
  email: '',
  phone: '',
  address: '',
})
</script>

<template>
  <a-form :model="form">
    <a-row :gutter="16">
      <a-col :span="12">
        <a-form-item label="姓名">
          <a-input v-model="form.name" />
        </a-form-item>
      </a-col>
      <a-col :span="12">
        <a-form-item label="邮箱">
          <a-input v-model="form.email" />
        </a-form-item>
      </a-col>
      <a-col :span="12">
        <a-form-item label="电话">
          <a-input v-model="form.phone" />
        </a-form-item>
      </a-col>
      <a-col :span="12">
        <a-form-item label="地址">
          <a-input v-model="form.address" />
        </a-form-item>
      </a-col>
    </a-row>
  </a-form>
</template>
```

### 2. 卡片布局

```vue
<template>
  <a-row :gutter="16">
    <a-col :span="8">
      <a-card title="卡片 1">
        <div>内容</div>
      </a-card>
    </a-col>
    <a-col :span="8">
      <a-card title="卡片 2">
        <div>内容</div>
      </a-card>
    </a-col>
    <a-col :span="8">
      <a-card title="卡片 3">
        <div>内容</div>
      </a-card>
    </a-col>
  </a-row>
</template>
```

### 3. 响应式布局

```vue
<template>
  <a-row :gutter="16">
    <a-col :xs="24" :sm="12" :md="8" :lg="6">
      <a-card>卡片 1</a-card>
    </a-col>
    <a-col :xs="24" :sm="12" :md="8" :lg="6">
      <a-card>卡片 2</a-card>
    </a-col>
    <a-col :xs="24" :sm="12" :md="8" :lg="6">
      <a-card>卡片 3</a-card>
    </a-col>
    <a-col :xs="24" :sm="12" :md="8" :lg="6">
      <a-card>卡片 4</a-card>
    </a-col>
  </a-row>
</template>
```

### 4. 左右布局

```vue
<template>
  <a-row :gutter="16">
    <a-col :span="4">
      <a-menu>
        <a-menu-item key="1">菜单 1</a-menu-item>
        <a-menu-item key="2">菜单 2</a-menu-item>
        <a-menu-item key="3">菜单 3</a-menu-item>
      </a-menu>
    </a-col>
    <a-col :span="20">
      <div>内容区域</div>
    </a-col>
  </a-row>
</template>
```

## 常见问题

### 1. 栅格间隔为什么不生效？

确保父元素没有 `overflow: hidden`：

```vue
<template>
  <div style="overflow: hidden;">
    <a-row :gutter="16">
      <a-col :span="12">
        <div>内容</div>
      </a-col>
      <a-col :span="12">
        <div>内容</div>
      </a-col>
    </a-row>
  </div>
</template>
```

### 2. 如何设置不同方向的间距？

```vue
<template>
  <!-- 水平间距 -->
  <a-row :gutter="[16, 0]">
    <a-col :span="12"><div>内容</div></a-col>
    <a-col :span="12"><div>内容</div></a-col>
  </a-row>
  
  <!-- 垂直间距 -->
  <a-row :gutter="[0, 16]">
    <a-col :span="24"><div>内容</div></a-col>
    <a-col :span="24"><div>内容</div></a-col>
  </a-row>
  
  <!-- 水平 + 垂直间距 -->
  <a-row :gutter="[16, 16]">
    <a-col :span="12"><div>内容</div></a-col>
    <a-col :span="12"><div>内容</div></a-col>
    <a-col :span="12"><div>内容</div></a-col>
    <a-col :span="12"><div>内容</div></a-col>
  </a-row>
</template>
```

### 3. 如何实现等分布局？

```vue
<template>
  <!-- 使用 flex -->
  <a-row type="flex">
    <a-col :flex="1"><div>等宽</div></a-col>
    <a-col :flex="1"><div>等宽</div></a-col>
    <a-col :flex="1"><div>等宽</div></a-col>
  </a-row>
</template>
```

### 4. 如何实现响应式间距？

```vue
<template>
  <a-row :gutter="{ xs: 8, sm: 16, md: 24, lg: 32 }">
    <a-col :xs="24" :sm="12" :md="8" :lg="6">
      <div>内容</div>
    </a-col>
    <a-col :xs="24" :sm="12" :md="8" :lg="6">
      <div>内容</div>
    </a-col>
  </a-row>
</template>
```

## 与其他组件的配合

### 配合表单使用

```vue
<script setup lang="ts">
const form = $ref({
  name: '',
  email: '',
  phone: '',
})
</script>

<template>
  <a-form :model="form" layout="vertical">
    <a-row :gutter="16">
      <a-col :span="8">
        <a-form-item label="姓名">
          <a-input v-model="form.name" />
        </a-form-item>
      </a-col>
      <a-col :span="8">
        <a-form-item label="邮箱">
          <a-input v-model="form.email" />
        </a-form-item>
      </a-col>
      <a-col :span="8">
        <a-form-item label="电话">
          <a-input v-model="form.phone" />
        </a-form-item>
      </a-col>
    </a-row>
  </a-form>
</template>
```

### 配合卡片使用

```vue
<script setup lang="ts">
const cards = $ref([
  { id: 1, title: '卡片 1', content: '内容 1' },
  { id: 2, title: '卡片 2', content: '内容 2' },
  { id: 3, title: '卡片 3', content: '内容 3' },
  { id: 4, title: '卡片 4', content: '内容 4' },
])
</script>

<template>
  <a-row :gutter="16">
    <a-col
      v-for="card in cards"
      :key="card.id"
      :xs="24"
      :sm="12"
      :md="8"
      :lg="6"
    >
      <a-card :title="card.title">
        {{ card.content }}
      </a-card>
    </a-col>
  </a-row>
</template>
```

### 配合统计卡片使用

```vue
<script setup lang="ts">
const statistics = $ref([
  { title: '总用户', value: 1234, icon: 'user' },
  { title: '活跃用户', value: 567, icon: 'people' },
  { title: '新增用户', value: 89, icon: 'add-user' },
  { title: '留存率', value: '85%', icon: 'chart' },
])
</script>

<template>
  <a-row :gutter="16">
    <a-col v-for="stat in statistics" :key="stat.title" :span="6">
      <a-card>
        <a-space direction="vertical" fill>
          <div class="text-sm text-gray-500">{{ stat.title }}</div>
          <div class="text-2xl font-bold">{{ stat.value }}</div>
        </a-space>
      </a-card>
    </a-col>
  </a-row>
</template>
```
