# Typography 排版

对文本进行排版展示。

## 何时使用

- 当需要展示标题、段落、列表内容时。
- 当需要对文本内容进行复杂操作时，如复制、省略、可编辑等。

## 代码示例

### 基础用法

展示文档排版。

```vue
<template>
  <a-typography>
    <a-typography-title>标题 1</a-typography-title>
    <a-typography-title :heading="2">标题 2</a-typography-title>
    <a-typography-title :heading="3">标题 3</a-typography-title>
    <a-typography-title :heading="4">标题 4</a-typography-title>
    <a-typography-title :heading="5">标题 5</a-typography-title>
    <a-typography-paragraph>
      这是一段普通文本。
    </a-typography-paragraph>
  </a-typography>
</template>
```

### 文本与段落

展示文本与段落。

```vue
<template>
  <a-space direction="vertical" fill>
    <a-typography-text>普通文本</a-typography-text>
    <a-typography-text type="secondary">次要文本</a-typography-text>
    <a-typography-text type="success">成功文本</a-typography-text>
    <a-typography-text type="warning">警告文本</a-typography-text>
    <a-typography-text type="danger">危险文本</a-typography-text>
    <a-typography-text bold>加粗文本</a-typography-text>
    <a-typography-text mark>标记文本</a-typography-text>
    <a-typography-text code>代码文本</a-typography-text>
    <a-typography-text keyboard>键盘文本</a-typography-text>
    <a-typography-text underline>下划线文本</a-typography-text>
    <a-typography-text delete>删除线文本</a-typography-text>
    <a-typography-text strong>加强文本</a-typography-text>
    <a-typography-text disabled>禁用文本</a-typography-text>
  </a-space>
</template>
```

### 省略

文本省略。

```vue
<template>
  <a-space direction="vertical" fill>
    <a-typography-text :ellipsis="true" style="max-width: 150px;">
      这是一段很长很长的文本内容，超过宽度会被省略
    </a-typography-text>
    <a-typography-text
      :ellipsis="{ rows: 2, showTooltip: true }"
      style="max-width: 200px;"
    >
      这是一段很长很长的文本内容，超过两行会被省略，鼠标悬浮会显示完整内容
    </a-typography-text>
  </a-space>
</template>
```

### 可复制

可复制的文本。

```vue
<template>
  <a-space direction="vertical" fill>
    <a-typography-text copyable>可复制文本</a-typography-text>
    <a-typography-text :copyable="{ text: '自定义复制内容' }">
      点击复制自定义内容
    </a-typography-text>
  </a-space>
</template>
```

### 可编辑

可编辑的文本。

```vue
<script setup lang="ts">
const text = $ref('可编辑文本')
</script>

<template>
  <a-typography-text editable v-model="text">{{ text }}</a-typography-text>
</template>
```

### 操作按钮

同时支持复制和编辑。

```vue
<script setup lang="ts">
const text = $ref('这是一段可操作的文本')
</script>

<template>
  <a-typography-text
    editable
    copyable
    v-model="text"
  >
    {{ text }}
  </a-typography-text>
</template>
```

## API

### Typography Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|

### TypographyText Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| type | 文本类型 | `'primary' \| 'secondary' \| 'success' \| 'warning' \| 'danger'` | `'primary'` |
| bold | 是否加粗 | `boolean` | `false` |
| mark | 是否标记 | `boolean` | `false` |
| code | 是否代码 | `boolean` | `false` |
| keyboard | 是否键盘 | `boolean` | `false` |
| underline | 是否下划线 | `boolean` | `false` |
| delete | 是否删除线 | `boolean` | `false` |
| strong | 是否加强 | `boolean` | `false` |
| disabled | 是否禁用 | `boolean` | `false` |
| ellipsis | 省略配置 | `boolean \| { rows?: number; showTooltip?: boolean \| 'title' }` | `-` |
| copyable | 可复制 | `boolean \| { text?: string; onCopy?: (text: string) => void }` | `-` |
| editable | 可编辑 | `boolean` | `false` |

### TypographyTitle Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| heading | 标题级别 | `1 \| 2 \| 3 \| 4 \| 5` | `1` |
| bold | 是否加粗 | `boolean` | `true` |
| ellipsis | 省略配置 | `boolean \| { rows?: number; showTooltip?: boolean \| 'title' }` | `-` |
| copyable | 可复制 | `boolean \| { text?: string; onCopy?: (text: string) => void }` | `-` |
| editable | 可编辑 | `boolean` | `false` |

### TypographyParagraph Props

同 TypographyText Props

### TypographyText Events

| 事件名 | 说明 | 回调参数 |
|--------|------|----------|
| copy | 复制时触发 | text: `string` |
| change | 内容改变时触发 | text: `string` |
| edit-start | 开始编辑时触发 | - |
| edit-end | 结束编辑时触发 | - |

## 最佳实践

### 1. 标题层级

```vue
<template>
  <a-typography>
    <a-typography-title :heading="1">一级标题</a-typography-title>
    <a-typography-paragraph>
      这是一段描述文本。
    </a-typography-paragraph>
    
    <a-typography-title :heading="2">二级标题</a-typography-title>
    <a-typography-paragraph>
      这是另一段描述文本。
    </a-typography-paragraph>
  </a-typography>
</template>
```

### 2. 代码展示

```vue
<template>
  <a-typography>
    <a-typography-paragraph>
      使用命令 <a-typography-text code>npm install</a-typography-text> 安装依赖
    </a-typography-paragraph>
    <a-typography-paragraph>
      按 <a-typography-text keyboard>Ctrl + C</a-typography-text> 复制
    </a-typography-paragraph>
  </a-typography>
</template>
```

### 3. 状态标记

```vue
<template>
  <a-space direction="vertical" fill>
    <a-typography-text type="success">操作成功</a-typography-text>
    <a-typography-text type="warning">警告信息</a-typography-text>
    <a-typography-text type="danger">错误信息</a-typography-text>
  </a-space>
</template>
```

## 常见问题

### 1. 如何实现多行省略？

```vue
<template>
  <a-typography-text
    :ellipsis="{ rows: 3, showTooltip: true }"
    style="max-width: 300px;"
  >
    这是一段很长很长的文本内容，超过三行会被省略，鼠标悬浮会显示完整内容
  </a-typography-text>
</template>
```

### 2. 如何自定义复制内容？

```vue
<template>
  <a-typography-text
    :copyable="{ text: '自定义复制的内容' }"
  >
    点击复制自定义内容
  </a-typography-text>
</template>
```

### 3. 如何在编辑后执行操作？

```vue
<script setup lang="ts">
const text = $ref('可编辑文本')

function handleChange(newText: string) {
  console.log('新内容:', newText)
  // 执行保存等操作
}
</script>

<template>
  <a-typography-text
    editable
    v-model="text"
    @change="handleChange"
  >
    {{ text }}
  </a-typography-text>
</template>
```

## 与其他组件的配合

### 配合卡片使用

```vue
<template>
  <a-card>
    <a-typography>
      <a-typography-title :heading="4">卡片标题</a-typography-title>
      <a-typography-paragraph>
        这是卡片的描述内容。
      </a-typography-paragraph>
    </a-typography>
  </a-card>
</template>
```

### 配合描述列表使用

```vue
<script setup lang="ts">
const data = $ref([
  { label: '名称', value: '项目名称' },
  { label: '描述', value: '这是一个很长的描述信息...' },
])
</script>

<template>
  <a-descriptions :data="data">
    <template #value="{ item }">
      <a-typography-text
        v-if="item.value.length > 20"
        :ellipsis="{ rows: 2, showTooltip: true }"
        copyable
      >
        {{ item.value }}
      </a-typography-text>
      <span v-else>{{ item.value }}</span>
    </template>
  </a-descriptions>
</template>
```
