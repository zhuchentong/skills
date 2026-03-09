# Divider 分割线

用于分隔内容的分割线。

## 何时使用

- 对不同章节的文本段落进行分割。
- 对行内文字/链接进行分割，例如表格的操作列。

## 代码示例

### 基础用法

基础分割线。

```vue
<template>
  <div>
    <p>这是第一段内容</p>
    <a-divider />
    <p>这是第二段内容</p>
  </div>
</template>
```

### 带文字

带文字的分割线。

```vue
<template>
  <div>
    <p>这是第一段内容</p>
    <a-divider>文字</a-divider>
    <p>这是第二段内容</p>
  </div>
</template>
```

### 分割线方向

垂直分割线。

```vue
<template>
  <div>
    <span>文本</span>
    <a-divider direction="vertical" />
    <span>文本</span>
    <a-divider direction="vertical" />
    <span>文本</span>
  </div>
</template>
```

### 虚线

虚线分割线。

```vue
<template>
  <div>
    <p>这是第一段内容</p>
    <a-divider dashed />
    <p>这是第二段内容</p>
  </div>
</template>
```

### 位置

文字位置。

```vue
<template>
  <div>
    <a-divider orientation="left">左对齐</a-divider>
    <a-divider orientation="center">居中</a-divider>
    <a-divider orientation="right">右对齐</a-divider>
  </div>
</template>
```

## API

### Divider Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| direction | 方向 | `'horizontal' \| 'vertical'` | `'horizontal'` |
| orientation | 文字位置 | `'left' \| 'center' \| 'right'` | `'center'` |
| dashed | 是否为虚线 | `boolean` | `false` |

### Divider Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| default | 文字内容 | - |

## 最佳实践

### 1. 表格操作列

```vue
<template>
  <a-space>
    <a-link>编辑</a-link>
    <a-divider direction="vertical" />
    <a-link status="danger">删除</a-link>
  </a-space>
</template>
```

### 2. 内容分组

```vue
<template>
  <div>
    <h3>第一组</h3>
    <p>这是第一组的内容</p>
    
    <a-divider />
    
    <h3>第二组</h3>
    <p>这是第二组的内容</p>
  </div>
</template>
```

### 3. 卡片分隔

```vue
<template>
  <a-card>
    <div>顶部内容</div>
    <a-divider />
    <div>底部内容</div>
  </a-card>
</template>
```

## 常见问题

### 1. 如何调整分割线样式？

使用 CSS：

```vue
<template>
  <a-divider style="border-color: #3370ff; border-width: 2px;" />
</template>
```

### 2. 如何调整文字边距？

使用 `orientation-margin`：

```vue
<template>
  <a-divider orientation="left" :orientation-margin="0">
    左对齐无边距
  </a-divider>
</template>
```

## 与其他组件的配合

### 配合表单使用

```vue
<template>
  <a-form>
    <a-form-item label="基本信息">
      <a-input />
    </a-form-item>
    
    <a-divider>详细信息</a-divider>
    
    <a-form-item label="详细描述">
      <a-textarea />
    </a-form-item>
  </a-form>
</template>
```

### 配合列表使用

```vue
<template>
  <div>
    <div v-for="item in list" :key="item.id">
      <p>{{ item.content }}</p>
      <a-divider />
    </div>
  </div>
</template>
```
