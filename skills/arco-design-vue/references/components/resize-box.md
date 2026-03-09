# ResizeBox 伸缩框组件

ResizeBox 组件用于创建可调整大小的容器。

## 目录

- [基础用法](#基础用法)
- [伸缩方向](#伸缩方向)
- [最佳实践](#最佳实践)

## 基础用法

### 简单伸缩框

```vue
<template>
  <a-resize-box
    v-model:width="width"
    v-model:height="height"
    directions="right"
  >
    <div class="content">
      宽度: {{ width }}px<br>
      高度: {{ height }}px
    </div>
  </a-resize-box>
</template>

<script setup lang="ts">
const width = ref(300)
const height = ref(200)
</script>

<style scoped>
.content {
  width: 100%;
  height: 100%;
  padding: 16px;
  background: var(--color-fill-2);
}
</style>
```

### 固定宽度

```vue
<template>
  <a-resize-box :width="300" directions="bottom">
    <div class="content">固定宽度，可调整高度</div>
  </a-resize-box>
</template>
```

## 伸缩方向

### 单方向

```vue
<template>
  <a-space direction="vertical">
    <a-resize-box :width="300" directions="right">
      <div class="content">右侧伸缩</div>
    </a-resize-box>
    
    <a-resize-box :width="300" directions="left">
      <div class="content">左侧伸缩</div>
    </a-resize-box>
    
    <a-resize-box :width="300" :height="100" directions="bottom">
      <div class="content">底部伸缩</div>
    </a-resize-box>
    
    <a-resize-box :width="300" :height="100" directions="top">
      <div class="content">顶部伸缩</div>
    </a-resize-box>
  </a-space>
</template>
```

### 多方向

```vue
<template>
  <a-resize-box
    v-model:width="width"
    v-model:height="height"
    :directions="['right', 'bottom']"
  >
    <div class="content">
      右侧和底部伸缩
    </div>
  </a-resize-box>
</template>
```

### 四方向

```vue
<template>
  <a-resize-box
    v-model:width="width"
    v-model:height="height"
    :directions="['left', 'right', 'top', 'bottom']"
  >
    <div class="content">
      四方向伸缩
    </div>
  </a-resize-box>
</template>
```

## 最佳实践

### 1. 可调整面板

```vue
<template>
  <div class="panel-page">
    <a-row :gutter="16">
      <a-col :span="12">
        <div class="panel-wrapper">
          <div class="panel-header">代码编辑器</div>
          <a-resize-box
            v-model:width="editorWidth"
            v-model:height="editorHeight"
            directions="bottom"
            class="editor-box"
          >
            <div class="editor-content">
              <pre>// 代码内容</pre>
            </div>
          </a-resize-box>
        </div>
      </a-col>
      
      <a-col :span="12">
        <div class="panel-wrapper">
          <div class="panel-header">预览</div>
          <div class="preview-content">
            <!-- 预览内容 -->
          </div>
        </div>
      </a-col>
    </a-row>
  </div>
</template>

<script setup lang="ts">
const editorWidth = ref(400)
const editorHeight = ref(300)
</script>

<style scoped>
.panel-wrapper {
  border: 1px solid var(--color-border);
  border-radius: 4px;
}

.panel-header {
  padding: 12px 16px;
  border-bottom: 1px solid var(--color-border);
  font-weight: 500;
}

.editor-box {
  background: #1d2129;
}

.editor-content {
  width: 100%;
  height: 100%;
  padding: 16px;
  color: #fff;
  overflow: auto;
}

.preview-content {
  height: 300px;
  padding: 16px;
}
</style>
```

### 2. 日志面板

```vue
<template>
  <div class="log-page">
    <div class="main-content">
      <!-- 主内容 -->
    </div>
    
    <a-resize-box
      v-model:height="logHeight"
      directions="top"
      class="log-panel"
    >
      <div class="log-header">
        <span>日志</span>
        <a-space>
          <a-button size="small" @click="clearLogs">清除</a-button>
        </a-space>
      </div>
      <div class="log-content">
        <div v-for="(log, index) in logs" :key="index" class="log-item">
          {{ log }}
        </div>
      </div>
    </a-resize-box>
  </div>
</template>

<script setup lang="ts">
const logHeight = ref(200)
const logs = ref([
  '[2024-01-01 10:00:00] 系统启动',
  '[2024-01-01 10:00:01] 加载配置',
  '[2024-01-01 10:00:02] 服务就绪'
])

const clearLogs = () => {
  logs.value = []
}
</script>

<style scoped>
.log-page {
  display: flex;
  flex-direction: column;
  height: 100vh;
}

.main-content {
  flex: 1;
  overflow: auto;
}

.log-panel {
  background: #1d2129;
}

.log-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 8px 16px;
  background: #2d333b;
  color: #fff;
}

.log-content {
  height: calc(100% - 40px);
  overflow: auto;
  padding: 8px 16px;
}

.log-item {
  font-family: monospace;
  font-size: 12px;
  color: #adbac7;
  line-height: 1.8;
}
</style>
```

### 3. 侧边栏调整

```vue
<template>
  <div class="layout-page">
    <a-resize-box
      v-model:width="sidebarWidth"
      directions="right"
      class="sidebar"
    >
      <div class="sidebar-content">
        <a-menu>
          <a-menu-item key="1">菜单1</a-menu-item>
          <a-menu-item key="2">菜单2</a-menu-item>
          <a-menu-item key="3">菜单3</a-menu-item>
        </a-menu>
      </div>
    </a-resize-box>
    
    <div class="main-content">
      <!-- 主内容 -->
    </div>
  </div>
</template>

<script setup lang="ts">
const sidebarWidth = ref(200)
</script>

<style scoped>
.layout-page {
  display: flex;
  height: 100vh;
}

.sidebar {
  background: #fff;
  border-right: 1px solid var(--color-border);
}

.sidebar-content {
  width: 100%;
  height: 100%;
}

.main-content {
  flex: 1;
  overflow: auto;
}
</style>
```

## API

### Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| width | 宽度 | `number` | `-` |
| height | 高度 | `number` | `-` |
| component | 容器组件 | `string` | `'div'` |
| directions | 伸缩方向 | `('left' \| 'right' \| 'top' \| 'bottom')[]` | `['right']` |

### Events

| 事件名 | 说明 | 参数 |
|--------|------|------|
| update:width | 宽度变化时触发 | `width: number` |
| update:height | 高度变化时触发 | `height: number` |
| moving-start | 开始移动时触发 | `ev: MouseEvent` |
| moving | 移动时触发 | `{ width: number, height: number }, ev: MouseEvent` |
| moving-end | 移动结束时触发 | `ev: MouseEvent` |

## 相关资源

- [官方文档](https://arco.design/vue/component/resize-box)
