# Menu 菜单

收纳、排列并展示一系列选项的列表。

## 何时使用

导航菜单是一个网站的灵魂，用户依赖它进行页面跳转。

## 代码示例

### 基础用法

基础的菜单使用。

```vue
<script setup lang="ts">
const selectedKeys = $ref(['1'])
</script>

<template>
  <a-menu
    v-model:selected-keys="selectedKeys"
    style="width: 200px;"
  >
    <a-menu-item key="1">菜单 1</a-menu-item>
    <a-menu-item key="2">菜单 2</a-menu-item>
    <a-menu-item key="3">菜单 3</a-menu-item>
  </a-menu>
</template>
```

### 水平菜单

水平模式的菜单。

```vue
<script setup lang="ts">
const selectedKeys = $ref(['1'])
</script>

<template>
  <a-menu
    v-model:selected-keys="selectedKeys"
    mode="horizontal"
  >
    <a-menu-item key="1">首页</a-menu-item>
    <a-menu-item key="2">解决方案</a-menu-item>
    <a-menu-item key="3">产品</a-menu-item>
    <a-menu-item key="4">文档</a-menu-item>
  </a-menu>
</template>
```

### 子菜单

包含子菜单的菜单。

```vue
<script setup lang="ts">
const selectedKeys = $ref(['1-1'])
const openKeys = $ref(['1'])
</script>

<template>
  <a-menu
    v-model:selected-keys="selectedKeys"
    v-model:open-keys="openKeys"
    style="width: 200px;"
  >
    <a-sub-menu key="1">
      <template #title>子菜单 1</template>
      <a-menu-item key="1-1">菜单 1-1</a-menu-item>
      <a-menu-item key="1-2">菜单 1-2</a-menu-item>
    </a-sub-menu>
    <a-sub-menu key="2">
      <template #title>子菜单 2</template>
      <a-menu-item key="2-1">菜单 2-1</a-menu-item>
      <a-menu-item key="2-2">菜单 2-2</a-menu-item>
    </a-sub-menu>
    <a-menu-item key="3">菜单 3</a-menu-item>
  </a-menu>
</template>
```

### 菜单组

菜单项分组。

```vue
<script setup lang="ts">
const selectedKeys = $ref(['1'])
</script>

<template>
  <a-menu
    v-model:selected-keys="selectedKeys"
    style="width: 200px;"
  >
    <a-menu-item-group title="分组 1">
      <a-menu-item key="1">菜单 1</a-menu-item>
      <a-menu-item key="2">菜单 2</a-menu-item>
    </a-menu-item-group>
    <a-menu-item-group title="分组 2">
      <a-menu-item key="3">菜单 3</a-menu-item>
      <a-menu-item key="4">菜单 4</a-menu-item>
    </a-menu-item-group>
  </a-menu>
</template>
```

### 深色主题

深色主题的菜单。

```vue
<script setup lang="ts">
const selectedKeys = $ref(['1'])
</script>

<template>
  <a-menu
    v-model:selected-keys="selectedKeys"
    theme="dark"
    style="width: 200px; background: #232324;"
  >
    <a-menu-item key="1">菜单 1</a-menu-item>
    <a-menu-item key="2">菜单 2</a-menu-item>
    <a-menu-item key="3">菜单 3</a-menu-item>
  </a-menu>
</template>
```

### 图标

带图标的菜单。

```vue
<script setup lang="ts">
const selectedKeys = $ref(['1'])
</script>

<template>
  <a-menu
    v-model:selected-keys="selectedKeys"
    style="width: 200px;"
  >
    <a-menu-item key="1">
      <template #icon><i class="icon-park-outline:home" /></template>
      首页
    </a-menu-item>
    <a-menu-item key="2">
      <template #icon><i class="icon-park-outline:setting" /></template>
      设置
    </a-menu-item>
    <a-menu-item key="3">
      <template #icon><i class="icon-park-outline:user" /></template>
      用户
    </a-menu-item>
  </a-menu>
</template>
```

### 折叠

折叠菜单。

```vue
<script setup lang="ts">
const selectedKeys = $ref(['1'])
let collapsed = $ref(false)
</script>

<template>
  <div style="width: 200px;">
    <a-button @click="collapsed = !collapsed">
      {{ collapsed ? '展开' : '折叠' }}
    </a-button>
    <a-menu
      v-model:selected-keys="selectedKeys"
      :collapsed="collapsed"
      style="width: 100%;"
    >
      <a-menu-item key="1">
        <template #icon><i class="icon-park-outline:home" /></template>
        首页
      </a-menu-item>
      <a-menu-item key="2">
        <template #icon><i class="icon-park-outline:setting" /></template>
        设置
      </a-menu-item>
      <a-menu-item key="3">
        <template #icon><i class="icon-park-outline:user" /></template>
        用户
      </a-menu-item>
    </a-menu>
  </div>
</template>
```

### 手风琴

手风琴模式，只支持展开一个子菜单。

```vue
<script setup lang="ts">
const selectedKeys = $ref(['1'])
const openKeys = $ref(['1'])
</script>

<template>
  <a-menu
    v-model:selected-keys="selectedKeys"
    v-model:open-keys="openKeys"
    accordion
    style="width: 200px;"
  >
    <a-sub-menu key="1">
      <template #title>子菜单 1</template>
      <a-menu-item key="1-1">菜单 1-1</a-menu-item>
      <a-menu-item key="1-2">菜单 1-2</a-menu-item>
    </a-sub-menu>
    <a-sub-menu key="2">
      <template #title>子菜单 2</template>
      <a-menu-item key="2-1">菜单 2-1</a-menu-item>
      <a-menu-item key="2-2">菜单 2-2</a-menu-item>
    </a-sub-menu>
  </a-menu>
</template>
```

## API

### Menu Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| mode | 模式 | `'vertical' \| 'horizontal' \| 'pop' \| 'popButton'` | `'vertical'` |
| theme | 主题 | `'light' \| 'dark'` | `'light'` |
| collapsed | 是否折叠 | `boolean` | `false` |
| accordion | 是否开启手风琴模式 | `boolean` | `false` |
| auto-open | 是否自动展开子菜单 | `boolean` | `false` |
| auto-open-selected | 是否自动展开选中的子菜单 | `boolean` | `false` |
| selected-keys / v-model:selected-keys | 选中的菜单项 key 数组 | `string[]` | `-` |
| open-keys / v-model:open-keys | 展开的子菜单 key 数组 | `string[]` | `-` |
| default-selected-keys | 默认选中的菜单项 key 数组 | `string[]` | `-` |
| default-open-keys | 默认展开的子菜单 key 数组 | `string[]` | `-` |
| level-indent | 层级缩进 | `number` | `-` |
| collapsed-width | 折叠宽度 | `number` | `-` |
| show-collapse-button | 是否显示折叠按钮 | `boolean` | `false` |

### Menu Events

| 事件名 | 说明 | 回调参数 |
|--------|------|----------|
| menu-item-click | 点击菜单项时触发 | key: `string` |
| sub-menu-click | 点击子菜单时触发 | key: `string`, openKeys: `string[]` |

### MenuItem Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| key | 唯一标识 | `string` | `-` |
| disabled | 是否禁用 | `boolean` | `false` |

### SubMenu Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| key | 唯一标识 | `string` | `-` |
| title | 标题 | `string` | `-` |
| selectable | 是否可选中 | `boolean` | `false` |
| popup | 是否使用弹出模式 | `boolean \| ((level: number) => boolean)` | `-` |
| popup-max-height | 弹出层最大高度 | `boolean \| number` | `-` |

### MenuItemGroup Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| title | 标题 | `string` | `-` |

### Menu Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| icon | 图标 | - |

### MenuItem Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| icon | 图标 | - |
| default | 内容 | - |

### SubMenu Slots

| 插槽名 | 说明 | 参数 |
|--------|------|------|
| icon | 图标 | - |
| title | 标题 | - |
| default | 内容 | - |

## 最佳实践

### 1. 侧边栏导航

```vue
<script setup lang="ts">
const selectedKeys = $ref(['home'])
const openKeys = $ref(['system'])

const menuItems = $ref([
  { key: 'home', icon: 'home', title: '首页' },
  {
    key: 'system',
    icon: 'setting',
    title: '系统管理',
    children: [
      { key: 'user', icon: 'user', title: '用户管理' },
      { key: 'role', icon: 'people', title: '角色管理' },
      { key: 'permission', icon: 'lock', title: '权限管理' },
    ],
  },
  {
    key: 'content',
    icon: 'file',
    title: '内容管理',
    children: [
      { key: 'article', icon: 'edit', title: '文章管理' },
      { key: 'category', icon: 'folder', title: '分类管理' },
    ],
  },
])
</script>

<template>
  <a-menu
    v-model:selected-keys="selectedKeys"
    v-model:open-keys="openKeys"
    style="width: 200px;"
  >
    <template v-for="item in menuItems" :key="item.key">
      <a-sub-menu v-if="item.children" :key="item.key">
        <template #icon>
          <i :class="`icon-park-outline:${item.icon}`" />
        </template>
        <template #title>{{ item.title }}</template>
        <a-menu-item
          v-for="child in item.children"
          :key="child.key"
        >
          <template #icon>
            <i :class="`icon-park-outline:${child.icon}`" />
          </template>
          {{ child.title }}
        </a-menu-item>
      </a-sub-menu>
      <a-menu-item v-else :key="item.key">
        <template #icon>
          <i :class="`icon-park-outline:${item.icon}`" />
        </template>
        {{ item.title }}
      </a-menu-item>
    </template>
  </a-menu>
</template>
```

### 2. 顶部导航

```vue
<script setup lang="ts">
const selectedKeys = $ref(['home'])

const menuItems = $ref([
  { key: 'home', title: '首页' },
  { key: 'product', title: '产品' },
  { key: 'solution', title: '解决方案' },
  { key: 'docs', title: '文档' },
  { key: 'about', title: '关于我们' },
])
</script>

<template>
  <a-menu
    v-model:selected-keys="selectedKeys"
    mode="horizontal"
  >
    <a-menu-item
      v-for="item in menuItems"
      :key="item.key"
    >
      {{ item.title }}
    </a-menu-item>
  </a-menu>
</template>
```

### 3. 响应式导航

```vue
<script setup lang="ts">
import { useWindowSize } from '@vueuse/core'

const { width } = useWindowSize()
const selectedKeys = $ref(['home'])

const isMobile = computed(() => width.value < 768)
</script>

<template>
  <a-menu
    v-model:selected-keys="selectedKeys"
    :mode="isMobile ? 'vertical' : 'horizontal'"
  >
    <a-menu-item key="home">首页</a-menu-item>
    <a-menu-item key="product">产品</a-menu-item>
    <a-menu-item key="docs">文档</a-menu-item>
  </a-menu>
</template>
```

### 4. 动态菜单

```vue
<script setup lang="ts">
interface MenuItem {
  key: string
  title: string
  icon?: string
  children?: MenuItem[]
}

const menuItems = $ref<MenuItem[]>([])

onMounted(async () => {
  // 从后端获取菜单数据
  menuItems = await fetchMenuData()
})
</script>

<template>
  <a-menu v-model:selected-keys="selectedKeys">
    <template v-for="item in menuItems" :key="item.key">
      <a-sub-menu v-if="item.children" :key="item.key">
        <template #icon>
          <i v-if="item.icon" :class="`icon-park-outline:${item.icon}`" />
        </template>
        <template #title>{{ item.title }}</template>
        <a-menu-item
          v-for="child in item.children"
          :key="child.key"
        >
          {{ child.title }}
        </a-menu-item>
      </a-sub-menu>
      <a-menu-item v-else :key="item.key">
        <template #icon>
          <i v-if="item.icon" :class="`icon-park-outline:${item.icon}`" />
        </template>
        {{ item.title }}
      </a-menu-item>
    </template>
  </a-menu>
</template>
```

## 常见问题

### 1. 如何与 Vue Router 配合使用？

```vue
<script setup lang="ts">
import { useRouter, useRoute } from 'vue-router'

const router = useRouter()
const route = useRoute()

const selectedKeys = computed(() => [route.path])

const menuItems = $ref([
  { key: '/home', title: '首页' },
  { key: '/about', title: '关于' },
])

function handleMenuItemClick(key: string) {
  router.push(key)
}
</script>

<template>
  <a-menu
    v-model:selected-keys="selectedKeys"
    @menu-item-click="handleMenuItemClick"
  >
    <a-menu-item
      v-for="item in menuItems"
      :key="item.key"
    >
      {{ item.title }}
    </a-menu-item>
  </a-menu>
</template>
```

### 2. 如何禁用某个菜单项？

```vue
<template>
  <a-menu>
    <a-menu-item key="1">可用菜单</a-menu-item>
    <a-menu-item key="2" disabled>禁用菜单</a-menu-item>
  </a-menu>
</template>
```

### 3. 如何默认展开所有子菜单？

```vue
<script setup lang="ts">
const openKeys = $ref(['1', '2', '3'])
</script>

<template>
  <a-menu
    v-model:open-keys="openKeys"
    auto-open
  >
    <!-- 菜单项 -->
  </a-menu>
</template>
```

### 4. 如何自定义折叠按钮？

```vue
<script setup lang="ts">
let collapsed = $ref(false)
</script>

<template>
  <div>
    <div class="collapse-btn" @click="collapsed = !collapsed">
      <i :class="collapsed ? 'icon-park-outline:right' : 'icon-park-outline:left'" />
    </div>
    <a-menu :collapsed="collapsed">
      <!-- 菜单项 -->
    </a-menu>
  </div>
</template>

<style scoped>
.collapse-btn {
  padding: 16px;
  cursor: pointer;
  text-align: center;
}

.collapse-btn:hover {
  background: #f7f8fa;
}
</style>
```

## 与其他组件的配合

### 配合 Layout 使用

```vue
<script setup lang="ts">
const selectedKeys = $ref(['home'])
let collapsed = $ref(false)
</script>

<template>
  <a-layout style="height: 100vh;">
    <a-layout-sider :collapsed="collapsed" :width="200">
      <a-menu
        v-model:selected-keys="selectedKeys"
        :collapsed="collapsed"
        theme="dark"
      >
        <a-menu-item key="home">
          <template #icon><i class="icon-park-outline:home" /></template>
          首页
        </a-menu-item>
        <a-menu-item key="about">
          <template #icon><i class="icon-park-outline:info" /></template>
          关于
        </a-menu-item>
      </a-menu>
    </a-layout-sider>
    <a-layout>
      <a-layout-header>
        <a-button @click="collapsed = !collapsed">
          {{ collapsed ? '展开' : '折叠' }}
        </a-button>
      </a-layout-header>
      <a-layout-content>
        内容区域
      </a-layout-content>
    </a-layout>
  </a-layout>
</template>
```

### 配合面包屑使用

```vue
<script setup lang="ts">
import { useRoute } from 'vue-router'

const route = useRoute()

const breadcrumbs = computed(() => {
  return route.matched
    .filter(r => r.meta.title)
    .map(r => ({
      key: r.path,
      title: r.meta.title as string,
    }))
})
</script>

<template>
  <div>
    <a-breadcrumb>
      <a-breadcrumb-item
        v-for="item in breadcrumbs"
        :key="item.key"
      >
        {{ item.title }}
      </a-breadcrumb-item>
    </a-breadcrumb>
    
    <a-menu>
      <!-- 菜单项 -->
    </a-menu>
  </div>
</template>
```
