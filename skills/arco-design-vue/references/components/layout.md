# Layout 布局

协助进行页面整体布局。

## 何时使用

- 典型页面布局。
- 需要页面整体框架时。

## 代码示例

### 基础用法

典型的页面布局。

```vue
<template>
  <a-layout style="height: 400px;">
    <a-layout-header>Header</a-layout-header>
    <a-layout-content>Content</a-layout-content>
    <a-layout-footer>Footer</a-layout-footer>
  </a-layout>
</template>

<style>
.arco-layout-header,
.arco-layout-footer {
  background: #001529;
  color: #fff;
  line-height: 60px;
  text-align: center;
}

.arco-layout-content {
  background: #f7f8fa;
  color: #1d2129;
  line-height: 160px;
  text-align: center;
}
</style>
```

### 侧边栏

左右结构。

```vue
<template>
  <a-layout style="height: 400px;">
    <a-layout-sider>Sider</a-layout-sider>
    <a-layout>
      <a-layout-header>Header</a-layout-header>
      <a-layout-content>Content</a-layout-content>
      <a-layout-footer>Footer</a-layout-footer>
    </a-layout>
  </a-layout>
</template>

<style>
.arco-layout-header,
.arco-layout-footer {
  background: #001529;
  color: #fff;
  line-height: 60px;
  text-align: center;
}

.arco-layout-sider {
  background: #232324;
  color: #fff;
  line-height: 200px;
  text-align: center;
}

.arco-layout-content {
  background: #f7f8fa;
  color: #1d2129;
  line-height: 160px;
  text-align: center;
}
</style>
```

### 可折叠侧边栏

可折叠的侧边栏。

```vue
<script setup lang="ts">
let collapsed = $ref(false)
</script>

<template>
  <a-layout style="height: 400px;">
    <a-layout-sider
      :collapsed="collapsed"
      collapsible
      @collapse="collapsed = $event"
    >
      <div v-if="!collapsed">侧边栏</div>
      <div v-else>栏</div>
    </a-layout-sider>
    <a-layout>
      <a-layout-header>Header</a-layout-header>
      <a-layout-content>Content</a-layout-content>
    </a-layout>
  </a-layout>
</template>

<style>
.arco-layout-header {
  background: #001529;
  color: #fff;
  line-height: 60px;
  text-align: center;
}

.arco-layout-sider {
  background: #232324;
  color: #fff;
  line-height: 200px;
  text-align: center;
}

.arco-layout-content {
  background: #f7f8fa;
  color: #1d2129;
  line-height: 200px;
  text-align: center;
}
</style>
```

### 响应式

响应式侧边栏。

```vue
<script setup lang="ts">
let collapsed = $ref(false)
</script>

<template>
  <a-layout style="height: 400px;">
    <a-layout-sider
      :collapsed="collapsed"
      breakpoint="lg"
      collapsible
      @collapse="collapsed = $event"
      @breakpoint="collapsed = $event"
    >
      <div v-if="!collapsed">侧边栏</div>
      <div v-else>栏</div>
    </a-layout-sider>
    <a-layout>
      <a-layout-header>Header</a-layout-header>
      <a-layout-content>Content</a-layout-content>
    </a-layout>
  </a-layout>
</template>
```

### 上下结构

上下结构布局。

```vue
<template>
  <a-layout style="height: 400px;">
    <a-layout-header>Header</a-layout-header>
    <a-layout>
      <a-layout-sider>Sider</a-layout-sider>
      <a-layout-content>Content</a-layout-content>
    </a-layout>
    <a-layout-footer>Footer</a-layout-footer>
  </a-layout>
</template>
```

## API

### Layout Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| has-sider | 是否包含侧边栏 | `boolean` | `false` |

### LayoutHeader Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| height | 高度 | `string \| number` | `60` |

### LayoutFooter Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| height | 高度 | `string \| number` | `60` |

### LayoutContent Props

无特殊属性

### LayoutSider Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| collapsed / v-model:collapsed | 是否折叠 | `boolean` | `false` |
| collapsible | 是否可折叠 | `boolean` | `false` |
| width | 宽度 | `number` | `200` |
| collapsed-width | 折叠宽度 | `number` | `48` |
| reverse-arrow | 翻转折叠提示箭头的方向 | `boolean` | `false` |
| breakpoint | 触发响应式布局的断点 | `'xxl' \| 'xl' \| 'lg' \| 'md' \| 'sm' \| 'xs'` | `-` |
| hide-trigger | 是否隐藏折叠触发器 | `boolean` | `false` |

### LayoutSider Events

| 事件名 | 说明 | 回调参数 |
|--------|------|----------|
| collapse | 折叠状态改变时触发 | collapsed: `boolean` |
| breakpoint | 响应式断点改变时触发 | broken: `boolean` |

### LayoutSider Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| trigger | 折叠触发器 | - |

## 最佳实践

### 1. 典型管理后台布局

```vue
<script setup lang="ts">
let collapsed = $ref(false)

const menuItems = $ref([
  { key: 'home', title: '首页', icon: 'home' },
  { key: 'user', title: '用户管理', icon: 'user' },
  { key: 'setting', title: '设置', icon: 'setting' },
])
</script>

<template>
  <a-layout style="height: 100vh;">
    <a-layout-sider
      v-model:collapsed="collapsed"
      :width="200"
      :collapsed-width="48"
      collapsible
      theme="dark"
    >
      <div class="logo" :style="{ height: '60px' }">
        {{ collapsed ? 'Logo' : '管理系统' }}
      </div>
      <a-menu theme="dark" :collapsed="collapsed">
        <a-menu-item
          v-for="item in menuItems"
          :key="item.key"
        >
          <template #icon>
            <i :class="`icon-park-outline:${item.icon}`" />
          </template>
          {{ item.title }}
        </a-menu-item>
      </a-menu>
    </a-layout-sider>
    <a-layout>
      <a-layout-header class="header">
        <a-button @click="collapsed = !collapsed">
          <i :class="collapsed ? 'icon-park-outline:right' : 'icon-park-outline:left'" />
        </a-button>
      </a-layout-header>
      <a-layout-content class="content">
        <router-view />
      </a-layout-content>
    </a-layout>
  </a-layout>
</template>

<style scoped>
.logo {
  display: flex;
  align-items: center;
  justify-content: center;
  color: #fff;
  font-size: 18px;
  font-weight: bold;
  background: rgba(255, 255, 255, 0.1);
}

.header {
  background: #fff;
  padding: 0 20px;
  display: flex;
  align-items: center;
  box-shadow: 0 1px 4px rgba(0, 21, 41, 0.08);
}

.content {
  padding: 20px;
  background: #f7f8fa;
  overflow: auto;
}
</style>
```

### 2. 响应式布局

```vue
<script setup lang="ts">
let collapsed = $ref(false)
</script>

<template>
  <a-layout style="height: 100vh;">
    <a-layout-sider
      v-model:collapsed="collapsed"
      breakpoint="lg"
      collapsible
      :width="220"
      :collapsed-width="0"
      @breakpoint="collapsed = $event"
    >
      <!-- 侧边栏内容 -->
    </a-layout-sider>
    <a-layout>
      <a-layout-header>
        <a-button
          v-if="collapsed"
          @click="collapsed = false"
        >
          展开菜单
        </a-button>
      </a-layout-header>
      <a-layout-content>
        <router-view />
      </a-layout-content>
    </a-layout>
  </a-layout>
</template>
```

### 3. 自定义触发器

```vue
<script setup lang="ts">
let collapsed = $ref(false)
</script>

<template>
  <a-layout style="height: 400px;">
    <a-layout-sider v-model:collapsed="collapsed" collapsible>
      <template #trigger="{ collapsed }">
        <i :class="collapsed ? 'icon-park-outline:right' : 'icon-park-outline:left'" />
      </template>
      侧边栏
    </a-layout-sider>
    <a-layout>
      <a-layout-content>内容</a-layout-content>
    </a-layout>
  </a-layout>
</template>
```

## 常见问题

### 1. 如何固定头部？

```vue
<template>
  <a-layout style="height: 100vh;">
    <a-layout-header style="position: fixed; top: 0; left: 0; right: 0; z-index: 100;">
      固定头部
    </a-layout-header>
    <a-layout style="margin-top: 60px;">
      <a-layout-sider>侧边栏</a-layout-sider>
      <a-layout-content>内容</a-layout-content>
    </a-layout>
  </a-layout>
</template>
```

### 2. 如何实现侧边栏高亮？

配合 Menu 使用：

```vue
<script setup lang="ts">
const selectedKeys = $ref(['home'])
</script>

<template>
  <a-layout-sider>
    <a-menu v-model:selected-keys="selectedKeys">
      <a-menu-item key="home">首页</a-menu-item>
      <a-menu-item key="about">关于</a-menu-item>
    </a-menu>
  </a-layout-sider>
</template>
```

### 3. 如何隐藏折叠按钮？

```vue
<template>
  <a-layout-sider hide-trigger>
    侧边栏
  </a-layout-sider>
</template>
```

## 与其他组件的配合

### 配合 Menu 使用

```vue
<script setup lang="ts">
let collapsed = $ref(false)
const selectedKeys = $ref(['home'])
</script>

<template>
  <a-layout style="height: 400px;">
    <a-layout-sider v-model:collapsed="collapsed" collapsible theme="dark">
      <a-menu
        v-model:selected-keys="selectedKeys"
        :collapsed="collapsed"
        theme="dark"
      >
        <a-menu-item key="home">
          <template #icon><i class="icon-park-outline:home" /></template>
          首页
        </a-menu-item>
        <a-menu-item key="user">
          <template #icon><i class="icon-park-outline:user" /></template>
          用户
        </a-menu-item>
      </a-menu>
    </a-layout-sider>
    <a-layout>
      <a-layout-content>
        内容区域
      </a-layout-content>
    </a-layout>
  </a-layout>
</template>
```

### 配合面包屑使用

```vue
<template>
  <a-layout>
    <a-layout-header>
      <a-breadcrumb>
        <a-breadcrumb-item>首页</a-breadcrumb-item>
        <a-breadcrumb-item>列表</a-breadcrumb-item>
      </a-breadcrumb>
    </a-layout-header>
    <a-layout-content>
      内容
    </a-layout-content>
  </a-layout>
</template>
```
