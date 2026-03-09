# Empty 空状态

空状态时的占位展示。

## 何时使用

- 当目前没有数据时，用于显式的用户提示。
- 初始化场景时的引导创建流程。

## 代码示例

### 基础用法

基础的空状态。

```vue
<template>
  <a-empty />
</template>
```

### 自定义内容

自定义内容。

```vue
<template>
  <a-empty>
    <template #image>
      <i class="icon-park-outline:inbox" style="font-size: 64px; color: #c9cdd4" />
    </template>
    暂无数据
  </a-empty>
</template>
```

### 自定义图标

自定义图标。

```vue
<template>
  <a-space direction="vertical" fill>
    <a-empty description="暂无消息">
      <template #image>
        <i class="icon-park-outline:message" style="font-size: 64px; color: #c9cdd4" />
      </template>
    </a-empty>
    
    <a-empty description="暂无通知">
      <template #image>
        <i class="icon-park-outline:bell" style="font-size: 64px; color: #c9cdd4" />
      </template>
    </a-empty>
  </a-space>
</template>
```

### 添加操作

添加操作按钮。

```vue
<template>
  <a-empty description="暂无数据">
    <a-button type="primary">
      <template #icon><i class="icon-park-outline:plus" /></template>
      新建
    </a-button>
  </a-empty>
</template>
```

### 无描述

不显示描述文字。

```vue
<template>
  <a-empty :description="null" />
</template>
```

## API

### Empty Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| description | 描述文字 | `string` | `'暂无数据'` |

### Empty Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| image | 图标 | - |
| default | 额外内容 | - |

## 最佳实践

### 1. 表格空数据

```vue
<script setup lang="ts">
const data = $ref([])
</script>

<template>
  <a-table :data="data">
    <template #empty>
      <a-empty description="暂无数据">
        <a-button type="primary" size="small">添加数据</a-button>
      </a-empty>
    </template>
    <a-table-column title="名称" data-index="name" />
    <a-table-column title="年龄" data-index="age" />
  </a-table>
</template>
```

### 2. 列表空数据

```vue
<script setup lang="ts">
const data = $ref([])
</script>

<template>
  <a-list v-if="data.length > 0">
    <a-list-item v-for="item in data" :key="item.id">
      {{ item.name }}
    </a-list-item>
  </a-list>
  <a-empty v-else description="暂无数据">
    <a-button type="primary">添加</a-button>
  </a-empty>
</template>
```

### 3. 搜索无结果

```vue
<script setup lang="ts">
const searchValue = $ref('')
const data = $ref([
  { id: 1, name: '张三' },
  { id: 2, name: '李四' },
])

const filteredData = computed(() => {
  if (!searchValue) return data
  return data.filter(item => item.name.includes(searchValue))
})
</script>

<template>
  <a-input v-model="searchValue" placeholder="搜索" />
  
  <div v-if="filteredData.length > 0">
    <div v-for="item in filteredData" :key="item.id">
      {{ item.name }}
    </div>
  </div>
  <a-empty v-else description="未找到匹配结果" />
</template>
```

### 4. 无权限

```vue
<template>
  <a-empty description="暂无访问权限">
    <template #image>
      <i class="icon-park-outline:lock" style="font-size: 64px; color: #c9cdd4" />
    </template>
    <a-space>
      <a-button type="primary">申请权限</a-button>
      <a-button>返回首页</a-button>
    </a-space>
  </a-empty>
</template>
```

## 常见问题

### 1. 如何修改图标大小？

通过 CSS 修改：

```vue
<template>
  <a-empty>
    <template #image>
      <i class="icon-park-outline:inbox" style="font-size: 100px; color: #c9cdd4" />
    </template>
  </a-empty>
</template>
```

### 2. 如何隐藏图标？

不使用 `image` 插槽：

```vue
<template>
  <a-empty>
    <template #image><span></span></template>
    暂无数据
  </a-empty>
</template>
```

### 3. 如何自定义图标颜色？

通过 CSS 修改：

```vue
<template>
  <a-empty>
    <template #image>
      <i class="icon-park-outline:inbox" style="font-size: 64px; color: #3370ff" />
    </template>
    暂无数据
  </a-empty>
</template>
```

## 与其他组件的配合

### 配合表格使用

```vue
<script setup lang="ts">
const data = $ref([])
</script>

<template>
  <a-table :data="data">
    <template #empty>
      <a-empty description="暂无数据">
        <a-button type="primary" size="small">
          <template #icon><i class="icon-park-outline:plus" /></template>
          新建
        </a-button>
      </a-empty>
    </template>
    <a-table-column title="名称" data-index="name" />
  </a-table>
</template>
```

### 配合卡片使用

```vue
<script setup lang="ts">
const data = $ref([])
</script>

<template>
  <a-card title="数据列表">
    <div v-if="data.length > 0">
      <!-- 数据展示 -->
    </div>
    <a-empty v-else description="暂无数据" />
  </a-card>
</template>
```

### 配合 Tabs 使用

```vue
<script setup lang="ts">
let activeTab = $ref('1')

const tabData = $ref<Record<string, any[]>>({
  '1': [],
  '2': [{ id: 1, name: '数据 1' }],
})
</script>

<template>
  <a-tabs v-model:active-key="activeTab">
    <a-tab-pane key="1" title="标签 1">
      <a-empty v-if="tabData['1'].length === 0" description="暂无数据" />
      <div v-else>
        <!-- 数据展示 -->
      </div>
    </a-tab-pane>
    <a-tab-pane key="2" title="标签 2">
      <a-empty v-if="tabData['2'].length === 0" description="暂无数据" />
      <div v-else>
        <!-- 数据展示 -->
      </div>
    </a-tab-pane>
  </a-tabs>
</template>
```
