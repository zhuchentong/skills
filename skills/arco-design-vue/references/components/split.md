# Split 面板分割组件

Split 组件用于将区域分割为可调整大小的面板。

## 目录

- [基础用法](#基础用法)
- [分割方向](#分割方向)
- [最佳实践](#最佳实践)

## 基础用法

### 简单分割

```vue
<template>
  <a-split :default-size="0.5">
    <template #first>
      <div class="panel">左侧面板</div>
    </template>
    <template #second>
      <div class="panel">右侧面板</div>
    </template>
  </a-split>
</template>

<style scoped>
.panel {
  height: 200px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--color-fill-2);
}
</style>
```

### 受控模式

```vue
<template>
  <a-split v-model:size="size">
    <template #first>
      <div class="panel">左侧 ({{ (size * 100).toFixed(0) }}%)</div>
    </template>
    <template #second>
      <div class="panel">右侧 ({{ ((1 - size) * 100).toFixed(0) }}%)</div>
    </template>
  </a-split>
</template>

<script setup lang="ts">
const size = ref(0.5)
</script>
```

### 禁用调整

```vue
<template>
  <a-split disabled>
    <template #first>
      <div class="panel">左侧</div>
    </template>
    <template #second>
      <div class="panel">右侧</div>
    </template>
  </a-split>
</template>
```

## 分割方向

### 水平分割（默认）

```vue
<template>
  <a-split direction="horizontal">
    <template #first>
      <div class="panel">左</div>
    </template>
    <template #second>
      <div class="panel">右</div>
    </template>
  </a-split>
</template>
```

### 垂直分割

```vue
<template>
  <a-split direction="vertical">
    <template #first>
      <div class="panel">上</div>
    </template>
    <template #second>
      <div class="panel">下</div>
    </template>
  </a-split>
</template>
```

### 设置范围

```vue
<template>
  <a-split :min="0.2" :max="0.8">
    <template #first>
      <div class="panel">左侧 (20%-80%)</div>
    </template>
    <template #second>
      <div class="panel">右侧</div>
    </template>
  </a-split>
</template>
```

## 最佳实践

### 1. 代码编辑器布局

```vue
<template>
  <div class="editor-layout">
    <a-split direction="horizontal" :default-size="0.2">
      <template #first>
        <div class="sidebar">
          <a-menu>
            <a-menu-item key="files">
              <template #icon><i class="icon-park-outline:folder" /></template>
              文件
            </a-menu-item>
            <a-menu-item key="search">
              <template #icon><i class="icon-park-outline:search" /></template>
              搜索
            </a-menu-item>
          </a-menu>
        </div>
      </template>
      
      <template #second>
        <a-split direction="vertical" :default-size="0.7">
          <template #first>
            <div class="editor-area">
              <a-tabs>
                <a-tab-pane key="1" title="index.ts">
                  <pre>// 代码内容</pre>
                </a-tab-pane>
              </a-tabs>
            </div>
          </template>
          
          <template #second>
            <div class="terminal">
              <div class="terminal-header">终端</div>
              <div class="terminal-content">$ </div>
            </div>
          </template>
        </a-split>
      </template>
    </a-split>
  </div>
</template>

<style scoped>
.editor-layout {
  height: 100vh;
}

.sidebar {
  height: 100%;
  background: #1d2129;
}

.editor-area {
  height: 100%;
  background: #282c34;
}

.terminal {
  height: 100%;
  background: #1d2129;
}

.terminal-header {
  padding: 8px 12px;
  background: #2d333b;
  color: #fff;
}

.terminal-content {
  padding: 12px;
  color: #fff;
  font-family: monospace;
}
</style>
```

### 2. 文件管理器

```vue
<template>
  <div class="file-manager">
    <a-split :default-size="0.25">
      <template #first>
        <div class="file-tree">
          <a-tree :data="treeData" />
        </div>
      </template>
      
      <template #second>
        <a-split direction="vertical" :default-size="0.6">
          <template #first>
            <div class="file-list">
              <a-table :data="fileList" :pagination="false">
                <template #columns>
                  <a-table-column title="名称" data-index="name" />
                  <a-table-column title="大小" data-index="size" />
                  <a-table-column title="修改时间" data-index="modified" />
                </template>
              </a-table>
            </div>
          </template>
          
          <template #second>
            <div class="file-preview">
              <div class="preview-header">预览</div>
              <div class="preview-content">
                选择文件查看预览
              </div>
            </div>
          </template>
        </a-split>
      </template>
    </a-split>
  </div>
</template>

<script setup lang="ts">
const treeData = ref([
  {
    title: '项目文件夹',
    key: '0',
    children: [
      { title: 'src', key: '0-0' },
      { title: 'public', key: '0-1' }
    ]
  }
])

const fileList = ref([
  { name: 'index.ts', size: '1.2KB', modified: '2024-01-01' },
  { name: 'main.ts', size: '0.8KB', modified: '2024-01-01' }
])
</script>

<style scoped>
.file-manager {
  height: 100vh;
}

.file-tree {
  height: 100%;
  padding: 12px;
  background: #fff;
  border-right: 1px solid var(--color-border);
}

.file-list {
  height: 100%;
  padding: 12px;
}

.file-preview {
  height: 100%;
  display: flex;
  flex-direction: column;
}

.preview-header {
  padding: 12px;
  border-bottom: 1px solid var(--color-border);
}

.preview-content {
  flex: 1;
  padding: 12px;
}
</style>
```

### 3. 嵌套分割

```vue
<template>
  <div class="nested-layout">
    <a-split direction="vertical">
      <template #first>
        <a-split>
          <template #first>
            <div class="panel panel-1">面板 1</div>
          </template>
          <template #second>
            <div class="panel panel-2">面板 2</div>
          </template>
        </a-split>
      </template>
      
      <template #second>
        <a-split>
          <template #first>
            <div class="panel panel-3">面板 3</div>
          </template>
          <template #second>
            <div class="panel panel-4">面板 4</div>
          </template>
        </a-split>
      </template>
    </a-split>
  </div>
</template>

<style scoped>
.nested-layout {
  height: 100vh;
}

.panel {
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
}

.panel-1 { background: #e8f3ff; }
.panel-2 { background: #fff7e8; }
.panel-3 { background: #e8ffea; }
.panel-4 { background: #ffe8e8; }
</style>
```

## API

### Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| size | 分割比例 | `string \| number` | `-` |
| default-size | 默认分割比例 | `string \| number` | `0.5` |
| min | 最小比例 | `string \| number` | `-` |
| max | 最大比例 | `string \| number` | `-` |
| direction | 分割方向 | `'horizontal' \| 'vertical'` | `'horizontal'` |
| disabled | 禁用调整 | `boolean` | `false` |
| component | 容器组件 | `string` | `'div'` |

### Events

| 事件名 | 说明 | 参数 |
|--------|------|------|
| move-start | 开始移动时触发 | `ev: MouseEvent` |
| moving | 移动时触发 | `ev: MouseEvent` |
| move-end | 移动结束时触发 | `ev: MouseEvent` |
| update:size | 尺寸变化时触发 | `size: number \| string` |

### Slots

| 插槽名 | 说明 |
|--------|------|
| first | 第一个面板 |
| second | 第二个面板 |

## 相关资源

- [官方文档](https://arco.design/vue/component/split)
