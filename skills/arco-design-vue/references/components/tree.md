# Tree 树

对于文件夹、分类目录、组织架构等层级较多的数据，可提供逐级查看和展开的功能。

## 何时使用

- 文件夹、分类目录。
- 组织架构。
- 有层级关系的数据展示。

## 代码示例

### 基础用法

基础树形结构。

```vue
<script setup lang="ts">
const data = $ref([
  {
    title: '节点 1',
    key: '1',
    children: [
      {
        title: '节点 1-1',
        key: '1-1',
        children: [
          { title: '节点 1-1-1', key: '1-1-1' },
          { title: '节点 1-1-2', key: '1-1-2' },
        ],
      },
      { title: '节点 1-2', key: '1-2' },
    ],
  },
  {
    title: '节点 2',
    key: '2',
    children: [
      { title: '节点 2-1', key: '2-1' },
    ],
  },
])

const selectedKeys = $ref<string[]>([])
</script>

<template>
  <a-tree
    v-model:selected-keys="selectedKeys"
    :data="data"
  />
</template>
```

### 可选择

可多选的树形结构。

```vue
<script setup lang="ts">
const data = $ref([
  {
    title: '节点 1',
    key: '1',
    children: [
      { title: '节点 1-1', key: '1-1' },
      { title: '节点 1-2', key: '1-2' },
    ],
  },
  {
    title: '节点 2',
    key: '2',
    children: [
      { title: '节点 2-1', key: '2-1' },
    ],
  },
])

const checkedKeys = $ref<string[]>([])
</script>

<template>
  <a-tree
    v-model:checked-keys="checkedKeys"
    :data="data"
    checkable
  />
</template>
```

### 默认展开

默认展开所有节点。

```vue
<script setup lang="ts">
const data = $ref([
  {
    title: '节点 1',
    key: '1',
    children: [
      { title: '节点 1-1', key: '1-1' },
      { title: '节点 1-2', key: '1-2' },
    ],
  },
  {
    title: '节点 2',
    key: '2',
    children: [
      { title: '节点 2-1', key: '2-1' },
    ],
  },
])

const defaultExpandedKeys = $ref(['1', '2'])
</script>

<template>
  <a-tree
    :data="data"
    :default-expanded-keys="defaultExpandedKeys"
  />
</template>
```

### 图标

自定义图标。

```vue
<script setup lang="ts">
const data = $ref([
  {
    title: '文件夹 1',
    key: '1',
    children: [
      { title: '文件 1-1', key: '1-1', isLeaf: true },
      { title: '文件 1-2', key: '1-2', isLeaf: true },
    ],
  },
  {
    title: '文件夹 2',
    key: '2',
    children: [
      { title: '文件 2-1', key: '2-1', isLeaf: true },
    ],
  },
])
</script>

<template>
  <a-tree :data="data">
    <template #icon="node">
      <i
        v-if="node.isLeaf"
        class="icon-park-outline:file"
      />
      <i
        v-else
        class="icon-park-outline:folder"
      />
    </template>
  </a-tree>
</template>
```

### 可拖拽

支持拖拽排序。

```vue
<script setup lang="ts">
const data = $ref([
  {
    title: '节点 1',
    key: '1',
    children: [
      { title: '节点 1-1', key: '1-1' },
      { title: '节点 1-2', key: '1-2' },
    ],
  },
  {
    title: '节点 2',
    key: '2',
    children: [
      { title: '节点 2-1', key: '2-1' },
    ],
  },
])

function handleDrop(info: any) {
  console.log('drop', info)
}
</script>

<template>
  <a-tree
    :data="data"
    draggable
    @drop="handleDrop"
  />
</template>
```

### 搜索

搜索节点。

```vue
<script setup lang="ts">
const data = $ref([
  {
    title: '节点 1',
    key: '1',
    children: [
      { title: '节点 1-1', key: '1-1' },
      { title: '节点 1-2', key: '1-2' },
    ],
  },
  {
    title: '节点 2',
    key: '2',
    children: [
      { title: '节点 2-1', key: '2-1' },
    ],
  },
])

const searchValue = $ref('')
</script>

<template>
  <a-space direction="vertical" fill>
    <a-input v-model="searchValue" placeholder="搜索节点" allow-clear>
      <template #prefix><i class="icon-park-outline:search" /></template>
    </a-input>
    <a-tree
      :data="data"
      :search-value="searchValue"
    />
  </a-space>
</template>
```

### 异步加载

异步加载子节点。

```vue
<script setup lang="ts">
const data = $ref([
  {
    title: '节点 1',
    key: '1',
    children: [] as any[],
  },
  {
    title: '节点 2',
    key: '2',
    children: [] as any[],
  },
])

async function onLoadMore(node: any) {
  return new Promise<void>((resolve) => {
    setTimeout(() => {
      node.children = [
        { title: `${node.title}-子节点 1`, key: `${node.key}-1` },
        { title: `${node.title}-子节点 2`, key: `${node.key}-2` },
      ]
      resolve()
    }, 1000)
  })
}
</script>

<template>
  <a-tree
    :data="data"
    :load-more="onLoadMore"
  />
</template>
```

### 虚拟列表

大数据量下使用虚拟列表。

```vue
<script setup lang="ts">
const data = $ref(
  Array.from({ length: 1000 }, (_, i) => ({
    title: `节点 ${i + 1}`,
    key: `${i + 1}`,
  }))
)
</script>

<template>
  <a-tree
    :data="data"
    virtual-list-props
    style="height: 400px; overflow: auto;"
  />
</template>
```

## API

### Tree Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| data | 树形数据 | `TreeNodeData[]` | `[]` |
| selected-keys / v-model:selected-keys | 选中的节点 key 数组 | `string[]` | `-` |
| checked-keys / v-model:checked-keys | 勾选的节点 key 数组 | `string[]` | `-` |
| expanded-keys / v-model:expanded-keys | 展开的节点 key 数组 | `string[]` | `-` |
| default-selected-keys | 默认选中的节点 key 数组 | `string[]` | `-` |
| default-checked-keys | 默认勾选的节点 key 数组 | `string[]` | `-` |
| default-expanded-keys | 默认展开的节点 key 数组 | `string[]` | `-` |
| checkable | 是否显示复选框 | `boolean` | `false` |
| draggable | 是否允许拖拽 | `boolean` | `false` |
| selectable | 是否允许选中 | `boolean` | `true` |
| multiple | 是否允许多选 | `boolean` | `false` |
| show-line | 是否显示连接线 | `boolean` | `false` |
| block-node | 是否占据整行 | `boolean` | `false` |
| default-expand-all | 是否默认展开所有节点 | `boolean` | `false` |
| search-value | 搜索值 | `string` | `-` |
| load-more | 异步加载数据的回调 | `(node: TreeNodeData) => Promise<void>` | `-` |
| virtual-list-props | 虚拟列表属性 | `object` | `-` |

### Tree Events

| 事件名 | 说明 | 回调参数 |
|--------|------|----------|
| select | 点击节点时触发 | selectedKeys: `string[]`, data: `{ selected?: TreeNodeData[]; node?: TreeNodeData; e?: Event }` |
| check | 勾选节点时触发 | checkedKeys: `string[]`, data: `{ checked?: TreeNodeData[]; checkedNodes?: TreeNodeData[]; node?: TreeNodeData; e?: Event }` |
| expand | 展开/关闭节点时触发 | expandedKeys: `string[]`, data: `{ expanded?: TreeNodeData[]; node?: TreeNodeData; e?: Event }` |
| drag-start | 开始拖拽时触发 | e: `DragEvent`, node: `TreeNodeData` |
| drag-end | 结束拖拽时触发 | e: `DragEvent`, node: `TreeNodeData` |
| drop | 放置时触发 | info: `{ e: DragEvent; dragNode: TreeNodeData; dropNode: TreeNodeData; dropPosition: number }` |

### TreeNodeData

```typescript
interface TreeNodeData {
  key: string
  title: string
  children?: TreeNodeData[]
  disabled?: boolean
  disableCheckbox?: boolean
  checkable?: boolean
  selectable?: boolean
  draggable?: boolean
  isLeaf?: boolean
  icon?: VNode
  switcherIcon?: VNode
}
```

### Tree Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| icon | 图标 | node: `TreeNodeData` |
| title | 标题 | node: `TreeNodeData` |
| extra | 额外内容 | node: `TreeNodeData` |

## 最佳实践

### 1. 文件夹结构

```vue
<script setup lang="ts">
const data = $ref([
  {
    title: 'src',
    key: 'src',
    children: [
      {
        title: 'components',
        key: 'components',
        children: [
          { title: 'Button.vue', key: 'Button.vue', isLeaf: true },
          { title: 'Input.vue', key: 'Input.vue', isLeaf: true },
        ],
      },
      {
        title: 'pages',
        key: 'pages',
        children: [
          { title: 'index.vue', key: 'index.vue', isLeaf: true },
          { title: 'about.vue', key: 'about.vue', isLeaf: true },
        ],
      },
    ],
  },
])
</script>

<template>
  <a-tree :data="data" show-line>
    <template #icon="node">
      <i v-if="node.isLeaf" class="icon-park-outline:file-code" />
      <i v-else class="icon-park-outline:folder" />
    </template>
  </a-tree>
</template>
```

### 2. 组织架构

```vue
<script setup lang="ts">
const data = $ref([
  {
    title: '总部',
    key: 'headquarters',
    children: [
      {
        title: '技术部',
        key: 'tech',
        children: [
          { title: '前端组', key: 'frontend' },
          { title: '后端组', key: 'backend' },
        ],
      },
      {
        title: '产品部',
        key: 'product',
        children: [
          { title: '产品组', key: 'product-team' },
          { title: '设计组', key: 'design' },
        ],
      },
    ],
  },
])

const selectedKeys = $ref<string[]>([])
</script>

<template>
  <a-tree
    v-model:selected-keys="selectedKeys"
    :data="data"
  />
</template>
```

### 3. 权限选择

```vue
<script setup lang="ts">
const data = $ref([
  {
    title: '系统管理',
    key: 'system',
    children: [
      { title: '用户管理', key: 'user' },
      { title: '角色管理', key: 'role' },
      { title: '权限管理', key: 'permission' },
    ],
  },
  {
    title: '内容管理',
    key: 'content',
    children: [
      { title: '文章管理', key: 'article' },
      { title: '分类管理', key: 'category' },
    ],
  },
])

const checkedKeys = $ref<string[]>(['user', 'role'])
</script>

<template>
  <a-tree
    v-model:checked-keys="checkedKeys"
    :data="data"
    checkable
  />
</template>
```

## 常见问题

### 1. 如何默认展开所有节点？

```vue
<template>
  <a-tree :data="data" default-expand-all />
</template>
```

### 2. 如何禁用某个节点？

```vue
<script setup lang="ts">
const data = $ref([
  { title: '节点 1', key: '1' },
  { title: '节点 2', key: '2', disabled: true },
])
</script>

<template>
  <a-tree :data="data" />
</template>
```

### 3. 如何获取选中的节点数据？

```vue
<script setup lang="ts">
const selectedKeys = $ref<string[]>([])

const data = $ref([
  { title: '节点 1', key: '1' },
  { title: '节点 2', key: '2' },
])

function handleSelect(keys: string[], { selected }: any) {
  console.log('选中的节点:', selected)
}
</script>

<template>
  <a-tree
    v-model:selected-keys="selectedKeys"
    :data="data"
    @select="handleSelect"
  />
</template>
```

### 4. 如何自定义节点样式？

```vue
<template>
  <a-tree :data="data">
    <template #title="node">
      <span :style="{ color: node.key === '2' ? 'red' : 'inherit' }">
        {{ node.title }}
      </span>
    </template>
  </a-tree>
</template>
```

## 与其他组件的配合

### 配合搜索框使用

```vue
<script setup lang="ts">
const data = $ref([
  {
    title: '节点 1',
    key: '1',
    children: [
      { title: '节点 1-1', key: '1-1' },
      { title: '节点 1-2', key: '1-2' },
    ],
  },
])

const searchValue = $ref('')
</script>

<template>
  <a-space direction="vertical" fill>
    <a-input v-model="searchValue" placeholder="搜索" allow-clear>
      <template #prefix><i class="icon-park-outline:search" /></template>
    </a-input>
    <a-tree :data="data" :search-value="searchValue" />
  </a-space>
</template>
```

### 配合表单使用

```vue
<script setup lang="ts">
const form = $ref({
  permissions: [] as string[],
})

const data = $ref([
  {
    title: '系统管理',
    key: 'system',
    children: [
      { title: '用户管理', key: 'user' },
      { title: '角色管理', key: 'role' },
    ],
  },
])
</script>

<template>
  <a-form :model="form">
    <a-form-item label="权限">
      <a-tree
        v-model:checked-keys="form.permissions"
        :data="data"
        checkable
      />
    </a-form-item>
  </a-form>
</template>
```

### 配合右键菜单使用

```vue
<script setup lang="ts">
const data = $ref([
  { title: '节点 1', key: '1' },
  { title: '节点 2', key: '2' },
])

function handleContextMenu(e: MouseEvent, node: any) {
  e.preventDefault()
  console.log('右键点击:', node)
}
</script>

<template>
  <a-tree :data="data" @context-menu="handleContextMenu" />
</template>
```
