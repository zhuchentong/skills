# Descriptions 描述列表

成组展示多个只读字段。

## 何时使用

常见于详情页的信息展示。

## 代码示例

### 基础用法

基础描述列表。

```vue
<script setup lang="ts">
const data = $ref([
  { label: '姓名', value: '张三' },
  { label: '年龄', value: '28' },
  { label: '邮箱', value: 'zhangsan@example.com' },
  { label: '电话', value: '13800138000' },
])
</script>

<template>
  <a-descriptions :data="data" />
</template>
```

### 对齐方式

标签和内容的对齐方式。

```vue
<script setup lang="ts">
const data = $ref([
  { label: '姓名', value: '张三' },
  { label: '年龄', value: '28' },
  { label: '邮箱', value: 'zhangsan@example.com' },
])
</script>

<template>
  <a-space direction="vertical" fill>
    <a-descriptions title="左对齐" :data="data" label-align="left" />
    <a-descriptions title="右对齐" :data="data" label-align="right" />
  </a-space>
</template>
```

### 布局方式

水平布局和垂直布局。

```vue
<script setup lang="ts">
const data = $ref([
  { label: '姓名', value: '张三' },
  { label: '年龄', value: '28' },
  { label: '邮箱', value: 'zhangsan@example.com' },
  { label: '电话', value: '13800138000' },
])
</script>

<template>
  <a-space direction="vertical" fill>
    <a-descriptions title="水平布局" :data="data" layout="horizontal" />
    <a-descriptions title="垂直布局" :data="data" layout="vertical" />
  </a-space>
</template>
```

### 列数

设置列数。

```vue
<script setup lang="ts">
const data = $ref([
  { label: '姓名', value: '张三' },
  { label: '年龄', value: '28' },
  { label: '邮箱', value: 'zhangsan@example.com' },
  { label: '电话', value: '13800138000' },
  { label: '地址', value: '北京市朝阳区' },
  { label: '职业', value: '工程师' },
])
</script>

<template>
  <a-space direction="vertical" fill>
    <a-descriptions title="2 列" :data="data" :column="2" />
    <a-descriptions title="3 列" :data="data" :column="3" />
  </a-space>
</template>
```

### 边框

显示边框。

```vue
<script setup lang="ts">
const data = $ref([
  { label: '姓名', value: '张三' },
  { label: '年龄', value: '28' },
  { label: '邮箱', value: 'zhangsan@example.com' },
  { label: '电话', value: '13800138000' },
])
</script>

<template>
  <a-descriptions :data="data" bordered />
</template>
```

### 尺寸

不同尺寸。

```vue
<script setup lang="ts">
const data = $ref([
  { label: '姓名', value: '张三' },
  { label: '年龄', value: '28' },
])
</script>

<template>
  <a-space direction="vertical" fill>
    <a-descriptions title="小尺寸" :data="data" size="small" />
    <a-descriptions title="中等尺寸" :data="data" size="medium" />
    <a-descriptions title="大尺寸" :data="data" size="large" />
  </a-space>
</template>
```

### 标签样式

自定义标签样式。

```vue
<script setup lang="ts">
const data = $ref([
  { label: '姓名', value: '张三' },
  { label: '年龄', value: '28' },
  { label: '邮箱', value: 'zhangsan@example.com' },
])
</script>

<template>
  <a-descriptions
    :data="data"
    :label-style="{ fontWeight: 'bold', width: '100px' }"
    :value-style="{ color: '#3370ff' }"
  />
</template>
```

### 自定义内容

使用插槽自定义内容。

```vue
<script setup lang="ts">
const data = $ref([
  { label: '姓名', value: '张三' },
  { label: '状态', value: 'active' },
  { label: '头像', value: '' },
])
</script>

<template>
  <a-descriptions :data="data">
    <template #value="{ item }">
      <template v-if="item.label === '状态'">
        <a-tag :color="item.value === 'active' ? 'green' : 'red'">
          {{ item.value === 'active' ? '启用' : '禁用' }}
        </a-tag>
      </template>
      <template v-else-if="item.label === '头像'">
        <a-avatar :style="{ backgroundColor: '#3370ff' }">张</a-avatar>
      </template>
      <template v-else>
        {{ item.value }}
      </template>
    </template>
  </a-descriptions>
</template>
```

### 响应式

响应式布局。

```vue
<script setup lang="ts">
const data = $ref([
  { label: '姓名', value: '张三' },
  { label: '年龄', value: '28' },
  { label: '邮箱', value: 'zhangsan@example.com' },
  { label: '电话', value: '13800138000' },
  { label: '地址', value: '北京市朝阳区' },
  { label: '职业', value: '工程师' },
])
</script>

<template>
  <a-descriptions
    :data="data"
    :column="{ xs: 1, sm: 2, md: 3, lg: 3, xl: 4 }"
  />
</template>
```

## API

### Descriptions Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| data | 数据 | `DescriptionData[]` | `[]` |
| title | 标题 | `string` | `-` |
| bordered | 是否显示边框 | `boolean` | `false` |
| column | 列数 | `number \| ResponsiveValue` | `3` |
| layout | 布局方式 | `'horizontal' \| 'vertical'` | `'horizontal'` |
| size | 尺寸 | `'small' \| 'medium' \| 'large'` | `'medium'` |
| label-align | 标签对齐方式 | `'left' \| 'right'` | `'right'` |
| label-style | 标签样式 | `CSSProperties` | `-` |
| value-style | 内容样式 | `CSSProperties` | `-` |
| colon | 是否显示冒号 | `boolean` | `true` |

### DescriptionData

```typescript
interface DescriptionData {
  label: string
  value: string | number | VNode
  span?: number
}
```

### Descriptions Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| title | 标题 | - |
| label | 标签 | `{ data: DescriptionData }` |
| value | 内容 | `{ data: DescriptionData }` |

### DescriptionsItem Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| label | 标签 | `string` | `-` |
| span | 占用的列数 | `number` | `1` |

## 最佳实践

### 1. 用户详情

```vue
<script setup lang="ts">
const user = $ref({
  name: '张三',
  age: 28,
  email: 'zhangsan@example.com',
  phone: '13800138000',
  department: '技术部',
  position: '前端工程师',
  status: 'active',
  createTime: '2023-01-01',
})

const data = computed(() => [
  { label: '姓名', value: user.name },
  { label: '年龄', value: user.age },
  { label: '邮箱', value: user.email },
  { label: '电话', value: user.phone },
  { label: '部门', value: user.department },
  { label: '职位', value: user.position },
  {
    label: '状态',
    value: user.status,
  },
  { label: '创建时间', value: user.createTime },
])
</script>

<template>
  <a-descriptions title="用户信息" :data="data" :column="2" bordered>
    <template #value="{ item }">
      <template v-if="item.label === '状态'">
        <a-tag :color="item.value === 'active' ? 'green' : 'red'">
          {{ item.value === 'active' ? '启用' : '禁用' }}
        </a-tag>
      </template>
      <template v-else>
        {{ item.value }}
      </template>
    </template>
  </a-descriptions>
</template>
```

### 2. 订单详情

```vue
<script setup lang="ts">
const order = $ref({
  orderId: 'ORD202301010001',
  user: '张三',
  phone: '13800138000',
  address: '北京市朝阳区',
  status: 'pending',
  totalAmount: 999,
  paymentMethod: '支付宝',
  createTime: '2023-01-01 10:00:00',
})

const data = computed(() => [
  { label: '订单号', value: order.orderId },
  { label: '用户', value: order.user },
  { label: '联系电话', value: order.phone },
  { label: '收货地址', value: order.address },
  { label: '订单状态', value: order.status },
  { label: '订单金额', value: `¥${order.totalAmount}` },
  { label: '支付方式', value: order.paymentMethod },
  { label: '创建时间', value: order.createTime },
])
</script>

<template>
  <a-descriptions title="订单信息" :data="data" :column="2" bordered>
    <template #value="{ item }">
      <template v-if="item.label === '订单状态'">
        <a-tag :color="'orange'">{{ item.value }}</a-tag>
      </template>
      <template v-else-if="item.label === '订单金额'">
        <span class="text-red-500 font-bold">{{ item.value }}</span>
      </template>
      <template v-else>
        {{ item.value }}
      </template>
    </template>
  </a-descriptions>
</template>
```

### 3. 产品详情

```vue
<script setup lang="ts">
const product = $ref({
  name: 'iPhone 15 Pro',
  brand: 'Apple',
  price: 7999,
  stock: 100,
  category: '手机',
  description: '最新款 iPhone',
})

const data = computed(() => [
  { label: '产品名称', value: product.name },
  { label: '品牌', value: product.brand },
  { label: '价格', value: `¥${product.price}` },
  { label: '库存', value: product.stock },
  { label: '分类', value: product.category },
  { label: '描述', value: product.description, span: 3 },
])
</script>

<template>
  <a-descriptions title="产品信息" :data="data" :column="3" bordered />
</template>
```

## 常见问题

### 1. 如何让某一项占据整行？

使用 `span` 属性：

```vue
<script setup lang="ts">
const data = $ref([
  { label: '姓名', value: '张三' },
  { label: '年龄', value: '28' },
  { label: '备注', value: '这是一段很长的备注信息...', span: 2 },
])
</script>

<template>
  <a-descriptions :data="data" :column="2" />
</template>
```

### 2. 如何自定义标签宽度？

使用 `label-style` 属性：

```vue
<template>
  <a-descriptions
    :data="data"
    :label-style="{ width: '120px' }"
  />
</template>
```

### 3. 如何在描述列表中显示图片？

使用插槽：

```vue
<script setup lang="ts">
const data = $ref([
  { label: '头像', value: '' },
  { label: '姓名', value: '张三' },
])
</script>

<template>
  <a-descriptions :data="data">
    <template #value="{ item }">
      <template v-if="item.label === '头像'">
        <a-avatar :style="{ backgroundColor: '#3370ff' }">张</a-avatar>
      </template>
      <template v-else>
        {{ item.value }}
      </template>
    </template>
  </a-descriptions>
</template>
```

### 4. 如何隐藏冒号？

```vue
<template>
  <a-descriptions :data="data" :colon="false" />
</template>
```

## 与其他组件的配合

### 配合卡片使用

```vue
<script setup lang="ts">
const data = $ref([
  { label: '姓名', value: '张三' },
  { label: '年龄', value: '28' },
  { label: '邮箱', value: 'zhangsan@example.com' },
])
</script>

<template>
  <a-card title="用户信息">
    <a-descriptions :data="data" :column="1" />
  </a-card>
</template>
```

### 配合标签使用

```vue
<script setup lang="ts">
const data = $ref([
  { label: '状态', value: 'active' },
  { label: '标签', value: 'VIP' },
])
</script>

<template>
  <a-descriptions :data="data">
    <template #value="{ item }">
      <template v-if="item.label === '状态'">
        <a-tag color="green">启用</a-tag>
      </template>
      <template v-else-if="item.label === '标签'">
        <a-tag color="gold">VIP</a-tag>
      </template>
      <template v-else>
        {{ item.value }}
      </template>
    </template>
  </a-descriptions>
</template>
```

### 配合表格使用

```vue
<script setup lang="ts">
const selectedRow = $ref({
  id: 1,
  name: '张三',
  email: 'zhangsan@example.com',
})

const data = computed(() => [
  { label: 'ID', value: selectedRow.id },
  { label: '姓名', value: selectedRow.name },
  { label: '邮箱', value: selectedRow.email },
])
</script>

<template>
  <a-space direction="vertical" fill>
    <a-table :data="[selectedRow]" />
    <a-descriptions title="详细信息" :data="data" :column="3" bordered />
  </a-space>
</template>
```
