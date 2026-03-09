# TreeSelect 树选择

树型选择器。

## 何时使用

- 类似 Select 的选择控件，可选择的数据结构是一个树形结构时。

## 代码示例

### 基础用法

基础树选择。

```vue
<script setup lang="ts">
const data = [
  {
    key: 'node1',
    title: '节点 1',
    children: [
      { key: 'node1-1', title: '节点 1-1' },
      { key: 'node1-2', title: '节点 1-2' },
    ],
  },
  {
    key: 'node2',
    title: '节点 2',
    children: [
      { key: 'node2-1', title: '节点 2-1' },
    ],
  },
]

const value = $ref('')
</script>

<template>
  <a-tree-select v-model="value" :data="data" placeholder="请选择" style="width: 300px" />
</template>
```

### 多选

多选模式。

```vue
<script setup lang="ts">
const data = [
  { key: '1', title: '节点 1' },
  { key: '2', title: '节点 2' },
  { key: '3', title: '节点 3' },
]

const value = $ref([])
</script>

<template>
  <a-tree-select
    v-model="value"
    :data="data"
    multiple
    placeholder="请选择"
    style="width: 300px"
  />
</template>
```

### 可勾选

可勾选节点。

```vue
<script setup lang="ts">
const data = [
  {
    key: 'node1',
    title: '节点 1',
    children: [
      { key: 'node1-1', title: '节点 1-1' },
      { key: 'node1-2', title: '节点 1-2' },
    ],
  },
  {
    key: 'node2',
    title: '节点 2',
  },
]

const value = $ref([])
</script>

<template>
  <a-tree-select
    v-model="value"
    :data="data"
    tree-checkable
    placeholder="请选择"
    style="width: 300px"
  />
</template>
```

### 可搜索

可搜索节点。

```vue
<script setup lang="ts">
const data = [
  { key: '1', title: '节点 1' },
  { key: '2', title: '节点 2' },
  { key: '3', title: '节点 3' },
]

const value = $ref('')
</script>

<template>
  <a-tree-select
    v-model="value"
    :data="data"
    allow-search
    placeholder="可搜索"
    style="width: 300px"
  />
</template>
```

### 异步加载

异步加载数据。

```vue
<script setup lang="ts">
const data = $ref([
  { key: '1', title: '节点 1' },
  { key: '2', title: '节点 2' },
])

async function loadData(node: any) {
  return new Promise((resolve) => {
    setTimeout(() => {
      node.children = [
        { key: `${node.key}-1`, title: `${node.title}-子节点 1` },
        { key: `${node.key}-2`, title: `${node.title}-子节点 2` },
      ]
      resolve(true)
    }, 1000)
  })
}

const value = $ref('')
</script>

<template>
  <a-tree-select
    v-model="value"
    :data="data"
    :load-more="loadData"
    style="width: 300px"
  />
</template>
```

### 禁用

禁用状态。

```vue
<script setup lang="ts">
const data = [
  { key: '1', title: '节点 1' },
  { key: '2', title: '节点 2', disabled: true },
]

const value = $ref('1')
</script>

<template>
  <a-tree-select v-model="value" :data="data" disabled style="width: 300px" />
</template>
```

### 自定义字段名

自定义字段名。

```vue
<script setup lang="ts">
const data = [
  {
    id: 'node1',
    name: '节点 1',
    subs: [
      { id: 'node1-1', name: '节点 1-1' },
    ],
  },
]

const value = $ref('')

const fieldNames = {
  key: 'id',
  title: 'name',
  children: 'subs',
}
</script>

<template>
  <a-tree-select
    v-model="value"
    :data="data"
    :field-names="fieldNames"
    style="width: 300px"
  />
</template>
```

## API

### TreeSelect Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| model-value / v-model | 绑定值 | `string \| string[]` | `-` |
| data | 树形数据 | `TreeNodeData[]` | `[]` |
| disabled | 是否禁用 | `boolean` | `false` |
| multiple | 是否多选 | `boolean` | `false` |
| allow-clear | 是否允许清空 | `boolean` | `false` |
| allow-search | 是否允许搜索 | `boolean` | `false` |
| allow-load | 是否允许动态加载 | `boolean` | `false` |
| placeholder | 输入提示 | `string` | `-` |
| size | 选择器尺寸 | `'mini' \| 'small' \| 'medium' \| 'large'` | `'medium'` |
| max-tag-count | 最多显示的标签数量 | `number` | `-` |
| field-names | 自定义字段名 | `{ key?: string; title?: string; children?: string; disabled?: string }` | `-` |
| tree-checkable | 是否显示复选框 | `boolean` | `false` |
| tree-check-strictly | 父子节点是否关联 | `boolean` | `false` |
| load-more | 异步加载数据 | `(node: TreeNodeData) => Promise<void>` | `-` |
| label-in-value | 是否返回完整对象 | `boolean` | `false` |
| fallback | 未命中时的显示 | `string \| VNode` | `-` |
| show-extra-options | 是否显示扩展选项 | `boolean` | `true` |
| popup-visible / v-model:popup-visible | 是否显示下拉框 | `boolean` | `-` |
| default-expand-all | 是否默认展开所有节点 | `boolean` | `false` |
| default-expanded-keys | 默认展开的节点 key 数组 | `string[]` | `-` |
| filter-tree-node | 筛选树节点的方法 | `(searchKey: string, node: TreeNodeData) => boolean` | `-` |

### TreeSelect Events

| 事件名 | 说明 | 回调参数 |
|--------|------|----------|
| change | 值发生改变时触发 | value: `string \| string[]` |
| clear | 点击清除按钮时触发 | - |
| search | 搜索时触发 | value: `string` |
| popup-visible-change | 下拉框显示状态改变时触发 | visible: `boolean` |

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
  isLeaf?: boolean
}
```

## 最佳实践

### 1. 部门选择

```vue
<script setup lang="ts">
const departments = [
  {
    key: 'tech',
    title: '技术部',
    children: [
      { key: 'frontend', title: '前端组' },
      { key: 'backend', title: '后端组' },
      { key: 'devops', title: '运维组' },
    ],
  },
  {
    key: 'product',
    title: '产品部',
    children: [
      { key: 'pm', title: '产品经理组' },
      { key: 'design', title: '设计组' },
    ],
  },
]

const selectedDepartment = $ref('')
</script>

<template>
  <a-form-item label="所属部门">
    <a-tree-select
      v-model="selectedDepartment"
      :data="departments"
      placeholder="请选择部门"
      allow-search
      style="width: 100%"
    />
  </a-form-item>
</template>
```

### 2. 权限选择

```vue
<script setup lang="ts">
const permissions = [
  {
    key: 'system',
    title: '系统管理',
    children: [
      { key: 'user', title: '用户管理' },
      { key: 'role', title: '角色管理' },
      { key: 'permission', title: '权限管理' },
    ],
  },
  {
    key: 'content',
    title: '内容管理',
    children: [
      { key: 'article', title: '文章管理' },
      { key: 'category', title: '分类管理' },
    ],
  },
]

const selectedPermissions = $ref([])
</script>

<template>
  <a-form-item label="权限设置">
    <a-tree-select
      v-model="selectedPermissions"
      :data="permissions"
      multiple
      tree-checkable
      placeholder="请选择权限"
      style="width: 100%"
    />
  </a-form-item>
</template>
```

### 3. 分类选择

```vue
<script setup lang="ts">
const categories = [
  {
    key: 'electronics',
    title: '电子产品',
    children: [
      { key: 'phone', title: '手机' },
      { key: 'computer', title: '电脑' },
    ],
  },
  {
    key: 'clothing',
    title: '服装',
    children: [
      { key: 'men', title: '男装' },
      { key: 'women', title: '女装' },
    ],
  },
]

const selectedCategory = $ref('')
</script>

<template>
  <a-form-item label="商品分类">
    <a-tree-select
      v-model="selectedCategory"
      :data="categories"
      placeholder="请选择分类"
      allow-clear
      style="width: 100%"
    />
  </a-form-item>
</template>
```

## 常见问题

### 1. 如何获取选中节点的完整信息？

使用 `label-in-value`：

```vue
<script setup lang="ts">
const value = $ref({})

function handleChange(value: any) {
  console.log('完整信息:', value)
}
</script>

<template>
  <a-tree-select
    v-model="value"
    :data="data"
    label-in-value
    @change="handleChange"
  />
</template>
```

### 2. 如何默认展开所有节点？

```vue
<template>
  <a-tree-select :data="data" default-expand-all />
</template>
```

### 3. 如何禁用某个节点？

```vue
<script setup lang="ts">
const data = [
  { key: '1', title: '可用节点' },
  { key: '2', title: '禁用节点', disabled: true },
]
</script>

<template>
  <a-tree-select :data="data" />
</template>
```

### 4. 如何自定义筛选逻辑？

```vue
<script setup lang="ts">
function filterNode(searchKey: string, node: any) {
  return node.title.includes(searchKey)
}
</script>

<template>
  <a-tree-select
    :data="data"
    allow-search
    :filter-tree-node="filterNode"
  />
</template>
```

## 与其他组件的配合

### 配合表单使用

```vue
<script setup lang="ts">
const form = $ref({
  department: '',
  permissions: [],
})

const departments = [
  { key: 'tech', title: '技术部' },
  { key: 'product', title: '产品部' },
]

const permissions = [
  { key: 'read', title: '读取' },
  { key: 'write', title: '写入' },
]
</script>

<template>
  <a-form :model="form" layout="vertical">
    <a-form-item label="部门">
      <a-tree-select v-model="form.department" :data="departments" />
    </a-form-item>
    <a-form-item label="权限">
      <a-tree-select
        v-model="form.permissions"
        :data="permissions"
        multiple
        tree-checkable
      />
    </a-form-item>
  </a-form>
</template>
```

### 配合卡片使用

```vue
<script setup lang="ts">
const selectedNode = $ref('')

const treeData = [
  { key: '1', title: '节点 1' },
  { key: '2', title: '节点 2' },
]
</script>

<template>
  <a-card title="树选择">
    <a-tree-select
      v-model="selectedNode"
      :data="treeData"
      placeholder="请选择"
      style="width: 100%"
    />
  </a-card>
</template>
```
