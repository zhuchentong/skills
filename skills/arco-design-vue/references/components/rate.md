# Rate 评分

用于评分。

## 何时使用

- 对评价进行展示。
- 对事物进行快速的评级操作。

## 代码示例

### 基础用法

基础评分。

```vue
<script setup lang="ts">
const value = $ref(3)
</script>

<template>
  <a-rate v-model="value" />
</template>
```

### 半星

支持选中半星。

```vue
<script setup lang="ts">
const value = $ref(3.5)
</script>

<template>
  <a-rate v-model="value" allow-half />
</template>
```

### 自定义字符

自定义字符。

```vue
<script setup lang="ts">
const value = $ref(3)
</script>

<template>
  <a-space direction="vertical">
    <a-rate v-model="value">
      <template #character>
        <i class="icon-park-outline:heart" />
      </template>
    </a-rate>
    <a-rate v-model="value">
      <template #character>A</template>
    </a-rate>
  </a-space>
</template>
```

### 自定义数量

自定义评分项数量。

```vue
<script setup lang="ts">
const value = $ref(5)
</script>

<template>
  <a-rate v-model="value" :count="10" />
</template>
```

### 只读

只读模式。

```vue
<script setup lang="ts">
const value = $ref(3.5)
</script>

<template>
  <a-rate v-model="value" readonly />
</template>
```

### 禁用

禁用状态。

```vue
<script setup lang="ts">
const value = $ref(3)
</script>

<template>
  <a-rate v-model="value" disabled />
</template>
```

### 清除

允许清除。

```vue
<script setup lang="ts">
const value = $ref(0)
</script>

<template>
  <a-rate v-model="value" allow-clear />
</template>
```

### 自定义颜色

自定义颜色。

```vue
<script setup lang="ts">
const value = $ref(3)
</script>

<template>
  <a-rate v-model="value" color="rgb(var(--danger-6))" />
</template>
```

### 提示信息

评分提示。

```vue
<script setup lang="ts">
const value = $ref(0)
const tooltips = ['极差', '失望', '一般', '满意', '惊喜']
</script>

<template>
  <a-rate v-model="value" :tooltips="tooltips" />
  <span class="ml-2">{{ tooltips[value - 1] || '未评分' }}</span>
</template>
```

## API

### Rate Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| model-value / v-model | 绑定值 | `number` | `0` |
| default-value | 默认值 | `number` | `0` |
| count | star 总数 | `number` | `5` |
| allow-half | 是否允许半选 | `boolean` | `false` |
| allow-clear | 是否允许清除 | `boolean` | `false` |
| disabled | 是否禁用 | `boolean` | `false` |
| readonly | 是否只读 | `boolean` | `false` |
| color | 颜色 | `string` | `-` |
| tooltips | 自定义提示信息 | `string[]` | `-` |
| grading | 是否开启评分分级 | `boolean` | `false` |

### Rate Events

| 事件名 | 说明 | 回调参数 |
|--------|------|----------|
| change | 评分改变时触发 | value: `number` |
| hover-change | 鼠标经过时数值改变 | value: `number` |

### Rate Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| character | 自定义字符 | - |

## 最佳实践

### 1. 商品评分

```vue
<script setup lang="ts">
const product = $ref({
  name: '商品名称',
  rating: 4.5,
  reviews: 128,
})
</script>

<template>
  <a-card>
    <div class="flex items-center justify-between">
      <div>
        <div class="text-lg font-medium">{{ product.name }}</div>
        <a-space class="mt-2">
          <a-rate v-model="product.rating" readonly allow-half />
          <span class="text-gray-500">{{ product.rating }}</span>
          <span class="text-gray-500">({{ product.reviews }} 评价)</span>
        </a-space>
      </div>
    </div>
  </a-card>
</template>
```

### 2. 服务评价

```vue
<script setup lang="ts">
const evaluation = $ref({
  overall: 0,
  service: 0,
  speed: 0,
  quality: 0,
})

const labels = {
  overall: '整体评价',
  service: '服务态度',
  speed: '配送速度',
  quality: '商品质量',
}

const tooltips = ['很差', '较差', '一般', '满意', '非常满意']

function handleSubmit() {
  console.log('评价:', evaluation)
  Message.success('提交成功')
}
</script>

<template>
  <a-space direction="vertical" fill style="width: 100%">
    <div v-for="(value, key) in evaluation" :key="key">
      <div class="mb-2">{{ labels[key as keyof typeof labels] }}</div>
      <a-space>
        <a-rate v-model="evaluation[key as keyof typeof evaluation]" :tooltips="tooltips" />
        <span>{{ tooltips[evaluation[key as keyof typeof evaluation] - 1] || '未评分' }}</span>
      </a-space>
    </div>
    <a-button type="primary" @click="handleSubmit">提交评价</a-button>
  </a-space>
</template>
```

### 3. 心形评分

```vue
<script setup lang="ts">
const loveLevel = $ref(0)
</script>

<template>
  <div>
    <div class="mb-2">喜欢程度</div>
    <a-rate v-model="loveLevel">
      <template #character>
        <i class="icon-park-outline:heart" />
      </template>
    </a-rate>
  </div>
</template>
```

### 4. 评分统计

```vue
<script setup lang="ts">
const ratings = $ref([
  { stars: 5, count: 80 },
  { stars: 4, count: 30 },
  { stars: 3, count: 10 },
  { stars: 2, count: 5 },
  { stars: 1, count: 2 },
])

const total = computed(() => ratings.reduce((sum, r) => sum + r.count, 0))
</script>

<template>
  <div>
    <div class="flex items-center mb-4">
      <div class="text-4xl font-bold mr-4">4.5</div>
      <div>
        <a-rate :model-value="4.5" readonly allow-half />
        <div class="text-gray-500">{{ total }} 评价</div>
      </div>
    </div>
    <div v-for="rating in ratings" :key="rating.stars" class="flex items-center mb-2">
      <a-rate :model-value="rating.stars" readonly :count="5" class="mr-2" />
      <a-progress
        :percent="(rating.count / total) * 100"
        :show-text="false"
        style="width: 200px"
      />
      <span class="ml-2 text-gray-500">{{ rating.count }}</span>
    </div>
  </div>
</template>
```

## 常见问题

### 1. 如何获取当前评分？

通过 `v-model` 绑定：

```vue
<script setup lang="ts">
const value = $ref(0)

watch(value, (newVal) => {
  console.log('当前评分:', newVal)
})
</script>

<template>
  <a-rate v-model="value" />
</template>
```

### 2. 如何设置默认评分？

```vue
<script setup lang="ts">
const value = $ref(4) // 设置默认为 4 星
</script>

<template>
  <a-rate v-model="value" />
</template>
```

### 3. 如何实现点击同一评分清除？

设置 `allow-clear`：

```vue
<template>
  <a-rate v-model="value" allow-clear />
</template>
```

### 4. 如何自定义评分图标？

使用 `character` 插槽：

```vue
<template>
  <a-rate v-model="value">
    <template #character>
      <i class="icon-park-outline:star" />
    </template>
  </a-rate>
</template>
```

## 与其他组件的配合

### 配合表单使用

```vue
<script setup lang="ts">
const form = $ref({
  comment: '',
  rating: 0,
})

function handleSubmit() {
  if (!form.rating) {
    Message.warning('请评分')
    return
  }
  console.log('提交:', form)
}
</script>

<template>
  <a-form :model="form" layout="vertical">
    <a-form-item label="评分">
      <a-rate v-model="form.rating" />
    </a-form-item>
    <a-form-item label="评价">
      <a-textarea v-model="form.comment" :max-length="200" show-word-limit />
    </a-form-item>
    <a-form-item>
      <a-button type="primary" @click="handleSubmit">提交</a-button>
    </a-form-item>
  </a-form>
</template>
```

### 配合模态框使用

```vue
<script setup lang="ts">
let visible = $ref(false)
const rating = $ref(0)
const comment = $ref('')

function handleSubmit() {
  Message.success('评价成功')
  visible.value = false
  rating.value = 0
  comment.value = ''
}
</script>

<template>
  <a-button @click="visible = true">立即评价</a-button>
  
  <a-modal v-model:visible="visible" title="商品评价" @ok="handleSubmit">
    <a-space direction="vertical" fill style="width: 100%">
      <div>
        <div class="mb-2">评分</div>
        <a-rate v-model="rating" />
      </div>
      <div>
        <div class="mb-2">评价内容</div>
        <a-textarea v-model="comment" placeholder="请输入评价内容" />
      </div>
    </a-space>
  </a-modal>
</template>
```

### 配合列表使用

```vue
<script setup lang="ts">
const reviews = $ref([
  { id: 1, user: '张三', rating: 5, content: '非常满意', date: '2023-01-01' },
  { id: 2, user: '李四', rating: 4, content: '还不错', date: '2023-01-02' },
])
</script>

<template>
  <a-list>
    <a-list-item v-for="review in reviews" :key="review.id">
      <a-list-item-meta :description="review.content">
        <template #title>
          <a-space>
            <span>{{ review.user }}</span>
            <a-rate :model-value="review.rating" readonly />
          </a-space>
        </template>
        <template #avatar>
          <a-avatar>{{ review.user[0] }}</a-avatar>
        </template>
      </a-list-item-meta>
      <template #extra>
        <span class="text-gray-500">{{ review.date }}</span>
      </template>
    </a-list-item>
  </a-list>
</template>
```
