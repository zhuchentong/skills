# Collapse 折叠面板

可以折叠/展开的内容区域。

## 何时使用

- 对复杂区域进行分组和隐藏，保持页面整洁。
- 手风琴模式，一次只能展开一个面板。

## 代码示例

### 基础用法

基础折叠面板。

```vue
<template>
  <a-collapse>
    <a-collapse-item header="面板 1" key="1">
      这是面板 1 的内容
    </a-collapse-item>
    <a-collapse-item header="面板 2" key="2">
      这是面板 2 的内容
    </a-collapse-item>
    <a-collapse-item header="面板 3" key="3">
      这是面板 3 的内容
    </a-collapse-item>
  </a-collapse>
</template>
```

### 手风琴

手风琴模式，一次只能展开一个面板。

```vue
<template>
  <a-collapse accordion>
    <a-collapse-item header="面板 1" key="1">
      这是面板 1 的内容
    </a-collapse-item>
    <a-collapse-item header="面板 2" key="2">
      这是面板 2 的内容
    </a-collapse-item>
    <a-collapse-item header="面板 3" key="3">
      这是面板 3 的内容
    </a-collapse-item>
  </a-collapse>
</template>
```

### 默认展开

默认展开某些面板。

```vue
<script setup lang="ts">
const activeKeys = $ref(['1', '2'])
</script>

<template>
  <a-collapse v-model:active-key="activeKeys">
    <a-collapse-item header="面板 1" key="1">
      这是面板 1 的内容
    </a-collapse-item>
    <a-collapse-item header="面板 2" key="2">
      这是面板 2 的内容
    </a-collapse-item>
    <a-collapse-item header="面板 3" key="3">
      这是面板 3 的内容
    </a-collapse-item>
  </a-collapse>
</template>
```

### 禁用

禁用某些面板。

```vue
<template>
  <a-collapse>
    <a-collapse-item header="可用面板" key="1">
      这是可用面板的内容
    </a-collapse-item>
    <a-collapse-item header="禁用面板" key="2" disabled>
      这是禁用面板的内容
    </a-collapse-item>
  </a-collapse>
</template>
```

### 自定义标题

自定义标题内容。

```vue
<template>
  <a-collapse>
    <a-collapse-item key="1">
      <template #header>
        <a-space>
          <i class="icon-park-outline:folder" />
          <span>自定义标题</span>
        </a-space>
      </template>
      这是面板的内容
    </a-collapse-item>
  </a-collapse>
</template>
```

### 图标位置

图标位置。

```vue
<template>
  <a-space direction="vertical" fill>
    <a-collapse expand-icon-position="left">
      <a-collapse-item header="图标在左" key="1">
        内容
      </a-collapse-item>
    </a-collapse>
    
    <a-collapse expand-icon-position="right">
      <a-collapse-item header="图标在右" key="1">
        内容
      </a-collapse-item>
    </a-collapse>
  </a-space>
</template>
```

### 隐藏图标

隐藏展开图标。

```vue
<template>
  <a-collapse :show-expand-icon="false">
    <a-collapse-item header="无图标面板" key="1">
      内容
    </a-collapse-item>
  </a-collapse>
</template>
```

### 嵌套使用

嵌套折叠面板。

```vue
<template>
  <a-collapse>
    <a-collapse-item header="外层面板 1" key="1">
      <a-collapse>
        <a-collapse-item header="内层面板 1-1" key="1-1">
          内层内容 1-1
        </a-collapse-item>
        <a-collapse-item header="内层面板 1-2" key="1-2">
          内层内容 1-2
        </a-collapse-item>
      </a-collapse>
    </a-collapse-item>
    <a-collapse-item header="外层面板 2" key="2">
      外层内容 2
    </a-collapse-item>
  </a-collapse>
</template>
```

## API

### Collapse Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| active-key / v-model:active-key | 展开的面板 key | `string \| string[]` | `-` |
| default-active-key | 默认展开的面板 key | `string \| string[]` | `-` |
| accordion | 是否为手风琴模式 | `boolean` | `false` |
| expand-icon-position | 展开图标的位置 | `'left' \| 'right'` | `'left'` |
| bordered | 是否显示边框 | `boolean` | `true` |
| show-expand-icon | 是否显示展开图标 | `boolean` | `true` |
| destroy-on-hide | 隐藏时是否销毁内容 | `boolean` | `false` |

### Collapse Events

| 事件名 | 说明 | 回调参数 |
|--------|------|----------|
| change | 切换面板时触发 | key: `string \| string[]` |

### CollapseItem Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| key | 面板 key | `string` | `-` |
| header | 面板标题 | `string` | `-` |
| disabled | 是否禁用 | `boolean` | `false` |
| show-expand-icon | 是否显示展开图标 | `boolean` | `true` |
| destroy-on-hide | 隐藏时是否销毁内容 | `boolean` | `-` |

### CollapseItem Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| header | 标题 | - |
| expand-icon | 展开图标 | active: `boolean` |
| default | 内容 | - |

## 最佳实践

### 1. FAQ 列表

```vue
<script setup lang="ts">
const faqs = $ref([
  { id: '1', question: '如何注册账号？', answer: '点击注册按钮...' },
  { id: '2', question: '如何找回密码？', answer: '点击忘记密码...' },
  { id: '3', question: '如何联系客服？', answer: '请发送邮件至...' },
])
</script>

<template>
  <a-collapse accordion>
    <a-collapse-item
      v-for="faq in faqs"
      :key="faq.id"
      :header="faq.question"
    >
      {{ faq.answer }}
    </a-collapse-item>
  </a-collapse>
</template>
```

### 2. 帮助中心

```vue
<script setup lang="ts">
const helpItems = $ref([
  {
    category: '账户相关',
    items: [
      { id: '1', question: '如何修改密码？', answer: '...' },
      { id: '2', question: '如何绑定手机？', answer: '...' },
    ],
  },
  {
    category: '订单相关',
    items: [
      { id: '3', question: '如何查看订单？', answer: '...' },
      { id: '4', question: '如何取消订单？', answer: '...' },
    ],
  },
])
</script>

<template>
  <a-space direction="vertical" fill>
    <a-collapse
      v-for="group in helpItems"
      :key="group.category"
      :default-active-key="group.items[0]?.id"
    >
      <template v-if="group.category">
        <div class="font-bold mb-2">{{ group.category }}</div>
      </template>
      <a-collapse-item
        v-for="item in group.items"
        :key="item.id"
        :header="item.question"
      >
        {{ item.answer }}
      </a-collapse-item>
    </a-collapse>
  </a-space>
</template>
```

### 3. 设置面板

```vue
<script setup lang="ts">
const settings = $ref({
  notifications: true,
  privacy: false,
})
</script>

<template>
  <a-collapse :default-active-key="['notifications']">
    <a-collapse-item key="notifications">
      <template #header>
        <a-space>
          <i class="icon-park-outline:bell" />
          <span>通知设置</span>
        </a-space>
      </template>
      <a-form layout="vertical">
        <a-form-item label="接收通知">
          <a-switch v-model="settings.notifications" />
        </a-form-item>
      </a-form>
    </a-collapse-item>
    
    <a-collapse-item key="privacy">
      <template #header>
        <a-space>
          <i class="icon-park-outline:lock" />
          <span>隐私设置</span>
        </a-space>
      </template>
      <a-form layout="vertical">
        <a-form-item label="公开资料">
          <a-switch v-model="settings.privacy" />
        </a-form-item>
      </a-form>
    </a-collapse-item>
  </a-collapse>
</template>
```

### 4. 订单详情

```vue
<script setup lang="ts">
const order = $ref({
  id: 'ORD001',
  status: '已完成',
  items: [
    { name: '商品 1', price: 100 },
    { name: '商品 2', price: 200 },
  ],
  shipping: { address: '北京市', phone: '13800138000' },
})

const activeKeys = $ref(['info'])
</script>

<template>
  <a-collapse v-model:active-key="activeKeys">
    <a-collapse-item key="info" header="订单信息">
      <a-descriptions :column="2">
        <a-descriptions-item label="订单号">{{ order.id }}</a-descriptions-item>
        <a-descriptions-item label="状态">{{ order.status }}</a-descriptions-item>
      </a-descriptions>
    </a-collapse-item>
    
    <a-collapse-item key="items" header="商品列表">
      <a-list :bordered="false">
        <a-list-item v-for="item in order.items" :key="item.name">
          {{ item.name }} - ¥{{ item.price }}
        </a-list-item>
      </a-list>
    </a-collapse-item>
    
    <a-collapse-item key="shipping" header="配送信息">
      <a-descriptions :column="1">
        <a-descriptions-item label="地址">{{ order.shipping.address }}</a-descriptions-item>
        <a-descriptions-item label="电话">{{ order.shipping.phone }}</a-descriptions-item>
      </a-descriptions>
    </a-collapse-item>
  </a-collapse>
</template>
```

## 常见问题

### 1. 如何默认展开所有面板？

```vue
<script setup lang="ts">
const activeKeys = $ref(['1', '2', '3'])
</script>

<template>
  <a-collapse v-model:active-key="activeKeys">
    <!-- items -->
  </a-collapse>
</template>
```

### 2. 如何禁用某个面板？

```vue
<template>
  <a-collapse>
    <a-collapse-item header="禁用面板" disabled>
      内容
    </a-collapse-item>
  </a-collapse>
</template>
```

### 3. 如何自定义展开图标？

```vue
<template>
  <a-collapse>
    <a-collapse-item header="面板">
      <template #expand-icon="{ active }">
        <i :class="active ? 'icon-park-outline:down' : 'icon-park-outline:right'" />
      </template>
      内容
    </a-collapse-item>
  </a-collapse>
</template>
```

### 4. 如何移除边框？

```vue
<template>
  <a-collapse :bordered="false">
    <!-- items -->
  </a-collapse>
</template>
```

## 与其他组件的配合

### 配合表单使用

```vue
<script setup lang="ts">
const form = $ref({
  basic: { name: '', email: '' },
  advanced: { phone: '', address: '' },
})
</script>

<template>
  <a-collapse>
    <a-collapse-item header="基本信息" key="basic">
      <a-form :model="form.basic" layout="vertical">
        <a-form-item label="姓名">
          <a-input v-model="form.basic.name" />
        </a-form-item>
        <a-form-item label="邮箱">
          <a-input v-model="form.basic.email" />
        </a-form-item>
      </a-form>
    </a-collapse-item>
    
    <a-collapse-item header="高级设置" key="advanced">
      <a-form :model="form.advanced" layout="vertical">
        <a-form-item label="电话">
          <a-input v-model="form.advanced.phone" />
        </a-form-item>
        <a-form-item label="地址">
          <a-input v-model="form.advanced.address" />
        </a-form-item>
      </a-form>
    </a-collapse-item>
  </a-collapse>
</template>
```

### 配合卡片使用

```vue
<template>
  <a-card title="折叠面板">
    <a-collapse>
      <a-collapse-item header="面板 1" key="1">
        内容 1
      </a-collapse-item>
      <a-collapse-item header="面板 2" key="2">
        内容 2
      </a-collapse-item>
    </a-collapse>
  </a-card>
</template>
```

### 配合描述列表使用

```vue
<script setup lang="ts">
const user = $ref({
  name: '张三',
  email: 'zhangsan@example.com',
  phone: '13800138000',
  address: '北京市',
})
</script>

<template>
  <a-collapse accordion>
    <a-collapse-item header="基本信息" key="basic">
      <a-descriptions :column="1">
        <a-descriptions-item label="姓名">{{ user.name }}</a-descriptions-item>
        <a-descriptions-item label="邮箱">{{ user.email }}</a-descriptions-item>
      </a-descriptions>
    </a-collapse-item>
    
    <a-collapse-item header="联系方式" key="contact">
      <a-descriptions :column="1">
        <a-descriptions-item label="电话">{{ user.phone }}</a-descriptions-item>
        <a-descriptions-item label="地址">{{ user.address }}</a-descriptions-item>
      </a-descriptions>
    </a-collapse-item>
  </a-collapse>
</template>
```
