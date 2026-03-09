# Dropdown 下拉菜单

向下弹出的列表。

## 何时使用

当页面上的操作命令过多时，用此组件可以收纳操作元素。点击或移入触发器，会出现一个下拉菜单。适用于在空间较少的情况下收纳一组命令或选项。

## 代码示例

### 基础用法

最简单的下拉菜单。

```vue
<script setup lang="ts">
const options = [
  {
    value: '1',
    label: '选项 1',
  },
  {
    value: '2',
    label: '选项 2',
  },
  {
    value: '3',
    label: '选项 3',
  },
]

function handleSelect(value: string | number) {
  console.log('选中:', value)
}
</script>

<template>
  <a-dropdown :options="options" @select="handleSelect">
    <a-button>
      点击我
      <i class="icon-park-outline:down" />
    </a-button>
  </a-dropdown>
</template>
```

### 分组菜单

通过 `isGroup` 属性可以显示分组菜单。

```vue
<script setup lang="ts">
const options = [
  {
    isGroup: true,
    title: '分组 1',
    options: [
      { value: '1', label: '选项 1' },
      { value: '2', label: '选项 2' },
    ],
  },
  {
    isGroup: true,
    title: '分组 2',
    options: [
      { value: '3', label: '选项 3' },
      { value: '4', label: '选项 4' },
    ],
  },
]
</script>

<template>
  <a-dropdown :options="options">
    <a-button>分组菜单</a-button>
  </a-dropdown>
</template>
```

### 多级菜单

使用 `isSubmenu` 创建多级菜单。

```vue
<script setup lang="ts">
const options = [
  {
    value: '1',
    label: '选项 1',
  },
  {
    isSubmenu: true,
    value: '2',
    label: '子菜单',
    options: [
      { value: '2-1', label: '子选项 1' },
      { value: '2-2', label: '子选项 2' },
    ],
  },
]
</script>

<template>
  <a-dropdown :options="options">
    <a-button>多级菜单</a-button>
  </a-dropdown>
</template>
```

### 触发方式

支持 `hover`、`click`、`focus` 等多种触发方式。

```vue
<template>
  <a-space>
    <a-dropdown trigger="hover">
      <a-button>悬停触发</a-button>
      <template #content>
        <a-doption>选项 1</a-doption>
        <a-doption>选项 2</a-doption>
      </template>
    </a-dropdown>

    <a-dropdown trigger="click">
      <a-button>点击触发</a-button>
      <template #content>
        <a-doption>选项 1</a-doption>
        <a-doption>选项 2</a-doption>
      </template>
    </a-dropdown>
  </a-space>
</template>
```

### 位置

支持多个弹出位置：`top`、`tl`、`tr`、`bottom`、`bl`、`br`。

```vue
<template>
  <a-space>
    <a-dropdown position="top">
      <a-button>上方弹出</a-button>
      <template #content>
        <a-doption>选项 1</a-doption>
      </template>
    </a-dropdown>

    <a-dropdown position="bottom">
      <a-button>下方弹出</a-button>
      <template #content>
        <a-doption>选项 1</a-doption>
      </template>
    </a-dropdown>
  </a-space>
</template>
```

### 禁用选项

设置 `disabled` 属性禁用选项。

```vue
<script setup lang="ts">
const options = [
  { value: '1', label: '选项 1' },
  { value: '2', label: '选项 2', disabled: true },
  { value: '3', label: '选项 3' },
]
</script>

<template>
  <a-dropdown :options="options">
    <a-button>包含禁用项</a-button>
  </a-dropdown>
</template>
```

### 自定义内容

使用插槽自定义下拉内容。

```vue
<template>
  <a-dropdown>
    <a-button>自定义内容</a-button>
    <template #content>
      <div class="custom-dropdown">
        <a-doption>新建</a-doption>
        <a-doption>编辑</a-doption>
        <a-divider />
        <a-doption disabled>删除</a-doption>
      </div>
    </template>
  </a-dropdown>
</template>

<style>
.custom-dropdown {
  padding: 4px 0;
}
</style>
```

### 按钮下拉菜单

左右分隔的按钮下拉菜单。

```vue
<template>
  <a-dropdown-button>
    <template #button>
      <a-button type="primary">主要操作</a-button>
    </template>
    <a-doption>次要操作 1</a-doption>
    <a-doption>次要操作 2</a-doption>
  </a-dropdown-button>
</template>
```

## API

### Dropdown Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| popup-visible / v-model:popup-visible | 弹出框是否可见 | `boolean` | `-` |
| default-popup-visible | 弹出框默认是否可见 | `boolean` | `false` |
| trigger | 触发方式 | `'hover' \| 'click' \| 'focus' \| ('hover' \| 'click' \| 'focus')[]` | `'click'` |
| position | 弹出位置 | `'top' \| 'tl' \| 'tr' \| 'bottom' \| 'bl' \| 'br'` | `'bottom'` |
| popup-container | 弹出框挂载的容器 | `string \| HTMLElement` | `-` |
| popup-max-height | 弹出框最大高度 | `boolean \| number` | `true` |
| options | 选项数据 | `DropdownOption[]` | `[]` |

### Dropdown Events

| 事件名 | 说明 | 回调参数 |
|--------|------|----------|
| select | 点击选项时触发 | value: `string \| number` |
| popup-visible-change | 下拉框显示状态改变时触发 | visible: `boolean` |

### DropdownOption

```typescript
type DropdownOption = DOption | DGroup | DSubmenu

interface DOption {
  value: string | number
  label?: string
  disabled?: boolean
  icon?: VNode
  _props?: Record<string, any>
}

interface DGroup {
  isGroup: true
  title?: string
  options: DropdownOption[]
}

interface DSubmenu extends DOption {
  isSubmenu: true
  children: DropdownOption[]
}
```

### DropdownButton Props

继承 `Button` 和 `Dropdown` 的所有属性。

## 最佳实践

### 1. 合理组织选项

```vue
<script setup lang="ts">
// ✅ 推荐：将相关选项分组
const options = [
  {
    isGroup: true,
    title: '文件操作',
    options: [
      { value: 'new', label: '新建' },
      { value: 'open', label: '打开' },
      { value: 'save', label: '保存' },
    ],
  },
  {
    isGroup: true,
    title: '编辑操作',
    options: [
      { value: 'copy', label: '复制' },
      { value: 'paste', label: '粘贴' },
    ],
  },
]

// ❌ 不推荐：扁平化所有选项
const badOptions = [
  { value: 'new', label: '新建' },
  { value: 'copy', label: '复制' },
  { value: 'open', label: '打开' },
  { value: 'paste', label: '粘贴' },
  { value: 'save', label: '保存' },
]
</script>
```

### 2. 控制选项数量

```vue
<script setup lang="ts">
// ✅ 推荐：选项数量控制在 5-10 个
const options = [
  { value: '1', label: '选项 1' },
  { value: '2', label: '选项 2' },
  // ... 最多 10 个
]

// ❌ 不推荐：选项过多
const tooManyOptions = Array.from({ length: 30 }, (_, i) => ({
  value: String(i),
  label: `选项 ${i + 1}`,
}))
</script>
```

### 3. 提供视觉反馈

```vue
<template>
  <a-dropdown @select="handleSelect">
    <a-button>
      操作
      <i class="icon-park-outline:down" />
    </a-button>
    <template #content>
      <a-doption value="edit">
        <template #icon>
          <i class="icon-park-outline:edit" />
        </template>
        编辑
      </a-doption>
      <a-doption value="delete">
        <template #icon>
          <i class="icon-park-outline:delete" />
        </template>
        删除
      </a-doption>
    </template>
  </a-dropdown>
</template>
```

### 4. 确认危险操作

```vue
<template>
  <a-dropdown>
    <a-button status="danger">删除操作</a-button>
    <template #content>
      <a-popconfirm content="确定要删除吗？" @ok="handleDelete">
        <a-doption>确认删除</a-doption>
      </a-popconfirm>
    </template>
  </a-dropdown>
</template>
```

## 常见问题

### 1. 如何控制下拉框的显示/隐藏？

使用 `v-model:popup-visible` 进行双向绑定：

```vue
<script setup lang="ts">
let visible = $ref(false)

function handleClick() {
  visible = true
}

function handleClose() {
  visible = false
}
</script>

<template>
  <a-dropdown v-model:popup-visible="visible">
    <a-button @click="handleClick">点击</a-button>
    <template #content>
      <a-doption @click="handleClose">选项 1</a-doption>
    </template>
  </a-dropdown>
</template>
```

### 2. 如何动态修改选项？

```vue
<script setup lang="ts">
const options = $ref([
  { value: '1', label: '选项 1' },
])

function addOption() {
  options.push({ value: String(options.length + 1), label: `选项 ${options.length + 1}` })
}
</script>

<template>
  <a-button @click="addOption">添加选项</a-button>
  <a-dropdown :options="options">
    <a-button>下拉菜单</a-button>
  </a-dropdown>
</template>
```

### 3. 如何在表格中使用下拉菜单？

```vue
<template>
  <a-table :columns="columns" :data="data" />
</template>

<script setup lang="ts">
const columns = [
  {
    title: '操作',
    slotName: 'action',
  },
]

const data = [
  { id: 1, name: '项目 1' },
  { id: 2, name: '项目 2' },
]

function handleEdit(record: any) {
  console.log('编辑:', record)
}

function handleDelete(record: any) {
  console.log('删除:', record)
}
</script>

<template>
  <a-table :data="data">
    <template #action="{ record }">
      <a-dropdown>
        <a-button size="small">
          操作
          <i class="icon-park-outline:down" />
        </a-button>
        <template #content>
          <a-doption @click="handleEdit(record)">编辑</a-doption>
          <a-doption @click="handleDelete(record)">删除</a-doption>
        </template>
      </a-dropdown>
    </template>
  </a-table>
</template>
```

### 4. 下拉菜单被遮挡怎么办？

设置 `popup-container` 属性：

```vue
<template>
  <a-dropdown popup-container="body">
    <a-button>下拉菜单</a-button>
    <template #content>
      <a-doption>选项 1</a-doption>
    </template>
  </a-dropdown>
</template>
```

## 与其他组件的配合

### 配合表格使用

```vue
<template>
  <a-table :columns="columns" :data="data">
    <template #action="{ record }">
      <a-dropdown>
        <a-button type="text" size="small">
          更多
          <i class="icon-park-outline:down" />
        </a-button>
        <template #content>
          <a-doption @click="handleView(record)">
            <template #icon><i class="icon-park-outline:eye" /></template>
            查看
          </a-doption>
          <a-doption @click="handleEdit(record)">
            <template #icon><i class="icon-park-outline:edit" /></template>
            编辑
          </a-doption>
          <a-divider />
          <a-doption @click="handleDelete(record)" disabled>
            <template #icon><i class="icon-park-outline:delete" /></template>
            删除
          </a-doption>
        </template>
      </a-dropdown>
    </template>
  </a-table>
</template>
```

### 配合按钮组使用

```vue
<template>
  <a-space>
    <a-button type="primary">保存</a-button>
    <a-dropdown-button>
      更多操作
      <template #content>
        <a-doption>另存为</a-doption>
        <a-doption>导出</a-doption>
        <a-doption>打印</a-doption>
      </template>
    </a-dropdown-button>
  </a-space>
</template>
```
