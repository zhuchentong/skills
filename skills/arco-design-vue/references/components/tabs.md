# Tabs 标签页组件

Tabs 是常用的标签页组件，用于在不同内容之间切换。

## 目录

- [基础用法](#基础用法)
- [标签页类型](#标签页类型)
- [标签页位置](#标签页位置)
- [最佳实践](#最佳实践)
- [常见问题](#常见问题)

## 基础用法

### 简单标签页

```vue
<template>
  <a-tabs v-model:active-key="activeKey">
    <a-tab-pane key="1" title="标签1">
      这是标签1的内容
    </a-tab-pane>
    <a-tab-pane key="2" title="标签2">
      这是标签2的内容
    </a-tab-pane>
    <a-tab-pane key="3" title="标签3">
      这是标签3的内容
    </a-tab-pane>
  </a-tabs>
</template>

<script setup lang="ts">
const activeKey = ref('1')
</script>
```

### 禁用标签页

```vue
<template>
  <a-tabs v-model:active-key="activeKey">
    <a-tab-pane key="1" title="标签1">
      这是标签1的内容
    </a-tab-pane>
    <a-tab-pane key="2" title="标签2" disabled>
      这是标签2的内容（禁用）
    </a-tab-pane>
    <a-tab-pane key="3" title="标签3">
      这是标签3的内容
    </a-tab-pane>
  </a-tabs>
</template>
```

### 图标标签页

```vue
<template>
  <a-tabs v-model:active-key="activeKey">
    <a-tab-pane key="1">
      <template #title>
        <icon-user /> 用户
      </template>
      这是用户内容
    </a-tab-pane>
    <a-tab-pane key="2">
      <template #title>
        <icon-settings /> 设置
      </template>
      这是设置内容
    </a-tab-pane>
  </a-tabs>
</template>
```

## 标签页类型

### 线条型（默认）

```vue
<template>
  <a-tabs v-model:active-key="activeKey" type="line">
    <a-tab-pane key="1" title="标签1">内容1</a-tab-pane>
    <a-tab-pane key="2" title="标签2">内容2</a-tab-pane>
  </a-tabs>
</template>
```

### 卡片型

```vue
<template>
  <a-tabs v-model:active-key="activeKey" type="card">
    <a-tab-pane key="1" title="标签1">内容1</a-tab-pane>
    <a-tab-pane key="2" title="标签2">内容2</a-tab-pane>
  </a-tabs>
</template>
```

### 卡片间距型

```vue
<template>
  <a-tabs v-model:active-key="activeKey" type="card-gutter">
    <a-tab-pane key="1" title="标签1">内容1</a-tab-pane>
    <a-tab-pane key="2" title="标签2">内容2</a-tab-pane>
  </a-tabs>
</template>
```

### 文本型

```vue
<template>
  <a-tabs v-model:active-key="activeKey" type="text">
    <a-tab-pane key="1" title="标签1">内容1</a-tab-pane>
    <a-tab-pane key="2" title="标签2">内容2</a-tab-pane>
  </a-tabs>
</template>
```

### 圆角型

```vue
<template>
  <a-tabs v-model:active-key="activeKey" type="rounded">
    <a-tab-pane key="1" title="标签1">内容1</a-tab-pane>
    <a-tab-pane key="2" title="标签2">内容2</a-tab-pane>
  </a-tabs>
</template>
```

### 胶囊型

```vue
<template>
  <a-tabs v-model:active-key="activeKey" type="capsule">
    <a-tab-pane key="1" title="标签1">内容1</a-tab-pane>
    <a-tab-pane key="2" title="标签2">内容2</a-tab-pane>
  </a-tabs>
</template>
```

## 标签页位置

### 顶部（默认）

```vue
<template>
  <a-tabs v-model:active-key="activeKey" position="top">
    <a-tab-pane key="1" title="标签1">内容1</a-tab-pane>
    <a-tab-pane key="2" title="标签2">内容2</a-tab-pane>
  </a-tabs>
</template>
```

### 左侧

```vue
<template>
  <a-tabs v-model:active-key="activeKey" position="left">
    <a-tab-pane key="1" title="标签1">内容1</a-tab-pane>
    <a-tab-pane key="2" title="标签2">内容2</a-tab-pane>
  </a-tabs>
</template>
```

### 右侧

```vue
<template>
  <a-tabs v-model:active-key="activeKey" position="right">
    <a-tab-pane key="1" title="标签1">内容1</a-tab-pane>
    <a-tab-pane key="2" title="标签2">内容2</a-tab-pane>
  </a-tabs>
</template>
```

### 底部

```vue
<template>
  <a-tabs v-model:active-key="activeKey" position="bottom">
    <a-tab-pane key="1" title="标签1">内容1</a-tab-pane>
    <a-tab-pane key="2" title="标签2">内容2</a-tab-pane>
  </a-tabs>
</template>
```

## 最佳实践

### 1. 可关闭标签页

```vue
<template>
  <a-tabs 
    v-model:active-key="activeKey"
    type="card"
    editable
    @add="handleAdd"
    @delete="handleDelete"
  >
    <a-tab-pane 
      v-for="tab in tabs"
      :key="tab.key"
      :title="tab.title"
      :closable="tab.closable"
    >
      {{ tab.content }}
    </a-tab-pane>
  </a-tabs>
</template>

<script setup lang="ts">
const activeKey = ref('1')
const tabs = ref([
  { key: '1', title: '标签1', content: '内容1', closable: true },
  { key: '2', title: '标签2', content: '内容2', closable: true }
])

const handleAdd = () => {
  const key = Date.now().toString()
  tabs.value.push({
    key,
    title: `新标签${tabs.value.length + 1}`,
    content: `新内容${tabs.value.length + 1}`,
    closable: true
  })
  activeKey.value = key
}

const handleDelete = (key: string) => {
  const index = tabs.value.findIndex(t => t.key === key)
  if (index > -1) {
    tabs.value.splice(index, 1)
    if (activeKey.value === key && tabs.value.length > 0) {
      activeKey.value = tabs.value[Math.max(0, index - 1)].key
    }
  }
}
</script>
```

### 2. 懒加载标签页

```vue
<template>
  <a-tabs v-model:active-key="activeKey">
    <a-tab-pane key="1" title="标签1">
      <div v-if="activeKey === '1'">
        只有激活时才渲染
      </div>
    </a-tab-pane>
    <a-tab-pane key="2" title="标签2">
      <div v-if="activeKey === '2'">
        只有激活时才渲染
      </div>
    </a-tab-pane>
  </a-tabs>
</template>
```

### 3. 设置页面

```vue
<template>
  <a-card title="系统设置">
    <a-tabs v-model:active-key="activeKey" position="left">
      <a-tab-pane key="basic" title="基本设置">
        <a-form :model="form" layout="vertical">
          <a-form-item label="网站名称">
            <a-input v-model="form.siteName" />
          </a-form-item>
          <a-form-item label="网站描述">
            <a-textarea v-model="form.siteDescription" />
          </a-form-item>
        </a-form>
      </a-tab-pane>
      
      <a-tab-pane key="security" title="安全设置">
        <a-form :model="form" layout="vertical">
          <a-form-item label="密码强度">
            <a-select v-model="form.passwordStrength">
              <a-option value="low">低</a-option>
              <a-option value="medium">中</a-option>
              <a-option value="high">高</a-option>
            </a-select>
          </a-form-item>
        </a-form>
      </a-tab-pane>
      
      <a-tab-pane key="notification" title="通知设置">
        <a-form :model="form" layout="vertical">
          <a-form-item label="邮件通知">
            <a-switch v-model="form.emailNotification" />
          </a-form-item>
        </a-form>
      </a-tab-pane>
    </a-tabs>
  </a-card>
</template>

<script setup lang="ts">
const activeKey = ref('basic')

const form = reactive({
  siteName: 'My Site',
  siteDescription: 'This is my site',
  passwordStrength: 'medium',
  emailNotification: true
})
</script>
```

### 4. 数据详情

```vue
<template>
  <a-tabs v-model:active-key="activeKey">
    <a-tab-pane key="info" title="基本信息">
      <a-descriptions :column="2">
        <a-descriptions-item label="姓名">张三</a-descriptions-item>
        <a-descriptions-item label="年龄">28</a-descriptions-item>
        <a-descriptions-item label="邮箱">zhangsan@example.com</a-descriptions-item>
        <a-descriptions-item label="电话">13800138000</a-descriptions-item>
      </a-descriptions>
    </a-tab-pane>
    
    <a-tab-pane key="orders" title="订单记录">
      <a-table :data="orders">
        <template #columns>
          <a-table-column title="订单号" data-index="orderNo" />
          <a-table-column title="金额" data-index="amount" />
          <a-table-column title="状态" data-index="status" />
        </template>
      </a-table>
    </a-tab-pane>
    
    <a-tab-pane key="logs" title="操作日志">
      <a-timeline>
        <a-timeline-item v-for="log in logs" :key="log.id">
          {{ log.content }} - {{ log.time }}
        </a-timeline-item>
      </a-timeline>
    </a-tab-pane>
  </a-tabs>
</template>

<script setup lang="ts">
const activeKey = ref('info')

const orders = [
  { orderNo: '001', amount: 100, status: '已完成' },
  { orderNo: '002', amount: 200, status: '处理中' }
]

const logs = [
  { id: 1, content: '登录系统', time: '2024-01-01 10:00:00' },
  { id: 2, content: '修改资料', time: '2024-01-01 11:00:00' }
]
</script>
```

### 5. 悬停切换

```vue
<template>
  <a-tabs 
    v-model:active-key="activeKey"
    trigger="hover"
  >
    <a-tab-pane key="1" title="标签1">内容1</a-tab-pane>
    <a-tab-pane key="2" title="标签2">内容2</a-tab-pane>
    <a-tab-pane key="3" title="标签3">内容3</a-tab-pane>
  </a-tabs>
</template>
```

## 常见问题

### 1. 标签页不切换

**问题**: 点击标签页不切换内容

**解决**: 检查 v-model:active-key

```vue
<template>
  <!-- ❌ 错误：使用 v-model -->
  <a-tabs v-model="activeKey" />
  
  <!-- ✅ 正确：使用 v-model:active-key -->
  <a-tabs v-model:active-key="activeKey" />
</template>
```

### 2. 标签页 key 不唯一

**问题**: 标签页内容显示混乱

**解决**: 确保 key 唯一

```vue
<template>
  <!-- ❌ 错误：key 重复 -->
  <a-tabs>
    <a-tab-pane key="1" title="标签1">内容1</a-tab-pane>
    <a-tab-pane key="1" title="标签2">内容2</a-tab-pane>
  </a-tabs>
  
  <!-- ✅ 正确：key 唯一 -->
  <a-tabs>
    <a-tab-pane key="tab1" title="标签1">内容1</a-tab-pane>
    <a-tab-pane key="tab2" title="标签2">内容2</a-tab-pane>
  </a-tabs>
</template>
```

### 3. 标签页滚动问题

**问题**: 标签页太多无法滚动

**解决**: 使用 scrollPosition

```vue
<template>
  <a-tabs 
    v-model:active-key="activeKey"
    :scroll-position="'auto'"
  >
    <!-- 很多标签页 -->
  </a-tabs>
</template>
```

### 4. 标签页样式问题

**问题**: 标签页样式不符合预期

**解决**: 使用 type 属性

```vue
<template>
  <!-- 不同类型 -->
  <a-tabs type="line" />
  <a-tabs type="card" />
  <a-tabs type="card-gutter" />
  <a-tabs type="text" />
  <a-tabs type="rounded" />
  <a-tabs type="capsule" />
</template>
```

## 完整示例

```vue
<template>
  <div class="tabs-demo">
    <!-- 基础标签页 -->
    <a-card title="基础标签页" style="margin-bottom: 16px">
      <a-tabs v-model:active-key="activeKey1">
        <a-tab-pane key="1" title="用户管理">
          <a-table :data="users">
            <template #columns>
              <a-table-column title="姓名" data-index="name" />
              <a-table-column title="邮箱" data-index="email" />
            </template>
          </a-table>
        </a-tab-pane>
        
        <a-tab-pane key="2" title="角色管理">
          <a-table :data="roles">
            <template #columns>
              <a-table-column title="角色名" data-index="name" />
              <a-table-column title="描述" data-index="description" />
            </template>
          </a-table>
        </a-tab-pane>
        
        <a-tab-pane key="3" title="权限管理">
          <a-tree :data="permissions" />
        </a-tab-pane>
      </a-tabs>
    </a-card>
    
    <!-- 可编辑标签页 -->
    <a-card title="可编辑标签页" style="margin-bottom: 16px">
      <a-tabs 
        v-model:active-key="activeKey2"
        type="card"
        editable
        @add="handleAdd"
        @delete="handleDelete"
      >
        <a-tab-pane 
          v-for="tab in tabs"
          :key="tab.key"
          :title="tab.title"
          :closable="tab.closable"
        >
          {{ tab.content }}
        </a-tab-pane>
      </a-tabs>
    </a-card>
    
    <!-- 设置页面 -->
    <a-card title="系统设置">
      <a-tabs v-model:active-key="activeKey3" position="left">
        <a-tab-pane key="basic" title="基本设置">
          <a-form :model="form" layout="vertical">
            <a-form-item label="网站名称">
              <a-input v-model="form.siteName" />
            </a-form-item>
            <a-form-item label="网站描述">
              <a-textarea v-model="form.siteDescription" />
            </a-form-item>
          </a-form>
        </a-tab-pane>
        
        <a-tab-pane key="security" title="安全设置">
          <a-form :model="form" layout="vertical">
            <a-form-item label="密码强度">
              <a-select v-model="form.passwordStrength">
                <a-option value="low">低</a-option>
                <a-option value="medium">中</a-option>
                <a-option value="high">高</a-option>
              </a-select>
            </a-form-item>
          </a-form>
        </a-tab-pane>
        
        <a-tab-pane key="notification" title="通知设置">
          <a-form :model="form" layout="vertical">
            <a-form-item label="邮件通知">
              <a-switch v-model="form.emailNotification" />
            </a-form-item>
          </a-form>
        </a-tab-pane>
      </a-tabs>
    </a-card>
  </div>
</template>

<script setup lang="ts">
const activeKey1 = ref('1')
const activeKey2 = ref('1')
const activeKey3 = ref('basic')

const users = [
  { name: '张三', email: 'zhangsan@example.com' },
  { name: '李四', email: 'lisi@example.com' }
]

const roles = [
  { name: '管理员', description: '拥有所有权限' },
  { name: '用户', description: '拥有基本权限' }
]

const permissions = [
  {
    title: '系统管理',
    children: [
      { title: '用户管理' },
      { title: '角色管理' }
    ]
  }
]

const tabs = ref([
  { key: '1', title: '标签1', content: '内容1', closable: true },
  { key: '2', title: '标签2', content: '内容2', closable: true }
])

const handleAdd = () => {
  const key = Date.now().toString()
  tabs.value.push({
    key,
    title: `新标签${tabs.value.length + 1}`,
    content: `新内容${tabs.value.length + 1}`,
    closable: true
  })
  activeKey2.value = key
}

const handleDelete = (key: string) => {
  const index = tabs.value.findIndex(t => t.key === key)
  if (index > -1) {
    tabs.value.splice(index, 1)
    if (activeKey2.value === key && tabs.value.length > 0) {
      activeKey2.value = tabs.value[Math.max(0, index - 1)].key
    }
  }
}

const form = reactive({
  siteName: 'My Site',
  siteDescription: 'This is my site',
  passwordStrength: 'medium',
  emailNotification: true
})
</script>

<style scoped>
.tabs-demo {
  padding: 20px;
}
</style>
```

## 相关资源

- [官方文档](https://arco.design/vue/component/tabs)
- [Tabs API](https://arco.design/vue/component/tabs#API)
- [类型定义](../../../node_modules/@arco-design/web-vue/es/tabs/interface.d.ts)
