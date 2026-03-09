# Drawer 抽屉组件

Drawer 是常用的侧边抽屉组件，用于展示详细信息或表单。

## 目录

- [基础用法](#基础用法)
- [抽屉位置](#抽屉位置)
- [抽屉配置](#抽屉配置)
- [函数调用](#函数调用)
- [最佳实践](#最佳实践)
- [常见问题](#常见问题)

## 基础用法

### 简单抽屉

```vue
<template>
  <div>
    <a-button @click="visible = true">打开抽屉</a-button>
    <a-drawer 
      v-model:visible="visible"
      title="抽屉标题"
    >
      <p>这是抽屉内容</p>
    </a-drawer>
  </div>
</template>

<script setup lang="ts">
const visible = ref(false)
</script>
```

### 无遮罩抽屉

```vue
<template>
  <div>
    <a-button @click="visible = true">打开抽屉</a-button>
    <a-drawer 
      v-model:visible="visible"
      title="无遮罩抽屉"
      :mask="false"
    >
      <p>点击外部区域不会关闭</p>
    </a-drawer>
  </div>
</template>
```

### 可关闭抽屉

```vue
<template>
  <div>
    <a-button @click="visible = true">打开抽屉</a-button>
    <a-drawer 
      v-model:visible="visible"
      title="可关闭抽屉"
      :closable="true"
      :mask-closable="true"
    >
      <p>点击遮罩或关闭按钮关闭</p>
    </a-drawer>
  </div>
</template>
```

## 抽屉位置

### 不同位置

```vue
<template>
  <a-space>
    <a-button @click="showDrawer('top')">顶部</a-button>
    <a-button @click="showDrawer('right')">右侧</a-button>
    <a-button @click="showDrawer('bottom')">底部</a-button>
    <a-button @click="showDrawer('left')">左侧</a-button>
  </a-space>
  
  <a-drawer 
    v-model:visible="visible"
    :placement="placement"
    title="抽屉标题"
  >
    <p>这是 {{ placement }} 位置的抽屉</p>
  </a-drawer>
</template>

<script setup lang="ts">
const visible = ref(false)
const placement = ref<'top' | 'right' | 'bottom' | 'left'>('right')

const showDrawer = (pos: 'top' | 'right' | 'bottom' | 'left') => {
  placement.value = pos
  visible.value = true
}
</script>
```

### 不同尺寸

```vue
<template>
  <a-space>
    <a-button @click="showDrawer(300)">小尺寸</a-button>
    <a-button @click="showDrawer(500)">中尺寸</a-button>
    <a-button @click="showDrawer(800)">大尺寸</a-button>
  </a-space>
  
  <a-drawer 
    v-model:visible="visible"
    :width="width"
    title="抽屉标题"
  >
    <p>宽度: {{ width }}px</p>
  </a-drawer>
</template>

<script setup lang="ts">
const visible = ref(false)
const width = ref(500)

const showDrawer = (w: number) => {
  width.value = w
  visible.value = true
}
</script>
```

## 抽屉配置

### 带底部按钮

```vue
<template>
  <div>
    <a-button @click="visible = true">打开抽屉</a-button>
    <a-drawer 
      v-model:visible="visible"
      title="带底部按钮"
    >
      <p>这是抽屉内容</p>
      
      <template #footer>
        <a-space>
          <a-button @click="visible = false">取消</a-button>
          <a-button type="primary" @click="handleOk">确定</a-button>
        </a-space>
      </template>
    </a-drawer>
  </div>
</template>

<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const visible = ref(false)

const handleOk = () => {
  Message.success('确定')
  visible.value = false
}
</script>
```

### 自定义头部

```vue
<template>
  <div>
    <a-button @click="visible = true">打开抽屉</a-button>
    <a-drawer 
      v-model:visible="visible"
    >
      <template #title>
        <div style="display: flex; align-items: center">
          <icon-settings style="margin-right: 8px" />
          自定义标题
        </div>
      </template>
      
      <p>这是抽屉内容</p>
    </a-drawer>
  </div>
</template>
```

### 无头部抽屉

```vue
<template>
  <div>
    <a-button @click="visible = true">打开抽屉</a-button>
    <a-drawer 
      v-model:visible="visible"
      :header="false"
    >
      <div>
        <p>无头部抽屉</p>
        <a-button @click="visible = false">关闭</a-button>
      </div>
    </a-drawer>
  </div>
</template>
```

## 函数调用

### 函数式调用

```vue
<template>
  <a-button @click="showDrawer">打开抽屉</a-button>
</template>

<script setup lang="ts">
import { Drawer } from '@arco-design/web-vue'

const showDrawer = () => {
  const drawer = Drawer.open({
    title: '函数式抽屉',
    content: '这是通过函数调用的抽屉',
    onOk: () => {
      console.log('确定')
    },
    onCancel: () => {
      console.log('取消')
    }
  })
  
  // 5秒后关闭
  setTimeout(() => {
    drawer.close()
  }, 5000)
}
</script>
```

### 更新抽屉配置

```vue
<template>
  <a-button @click="showDrawer">打开抽屉</a-button>
</template>

<script setup lang="ts">
import { Drawer } from '@arco-design/web-vue'

const showDrawer = () => {
  const drawer = Drawer.open({
    title: '抽屉标题',
    content: '加载中...',
    okLoading: true
  })
  
  // 模拟异步操作
  setTimeout(() => {
    drawer.update({
      content: '加载完成',
      okLoading: false
    })
  }, 2000)
}
</script>
```

## 最佳实践

### 1. 表单抽屉

```vue
<template>
  <div>
    <a-button type="primary" @click="handleAdd">
      <template #icon><icon-plus /></template>
      新增
    </a-button>
    
    <a-drawer 
      v-model:visible="visible"
      :title="form.id ? '编辑' : '新增'"
      width="500px"
    >
      <a-form 
        :model="form" 
        :rules="rules"
        layout="vertical"
      >
        <a-form-item field="name" label="名称">
          <a-input v-model="form.name" placeholder="请输入名称" />
        </a-form-item>
        
        <a-form-item field="email" label="邮箱">
          <a-input v-model="form.email" placeholder="请输入邮箱" />
        </a-form-item>
        
        <a-form-item field="phone" label="电话">
          <a-input v-model="form.phone" placeholder="请输入电话" />
        </a-form-item>
      </a-form>
      
      <template #footer>
        <a-space>
          <a-button @click="visible = false">取消</a-button>
          <a-button type="primary" :loading="loading" @click="handleSubmit">
            提交
          </a-button>
        </a-space>
      </template>
    </a-drawer>
  </div>
</template>

<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const visible = ref(false)
const loading = ref(false)

const form = reactive({
  id: null,
  name: '',
  email: '',
  phone: ''
})

const rules = {
  name: [{ required: true, message: '请输入名称' }],
  email: [{ required: true, message: '请输入邮箱' }]
}

const handleAdd = () => {
  Object.assign(form, {
    id: null,
    name: '',
    email: '',
    phone: ''
  })
  visible.value = true
}

const handleSubmit = async () => {
  loading.value = true
  try {
    await saveForm(form)
    Message.success('保存成功')
    visible.value = false
  } finally {
    loading.value = false
  }
}
</script>
```

### 2. 详情抽屉

```vue
<template>
  <div>
    <a-button @click="handleDetail">查看详情</a-button>
    
    <a-drawer 
      v-model:visible="visible"
      title="用户详情"
      width="600px"
    >
      <a-descriptions :column="1" bordered>
        <a-descriptions-item label="用户名">{{ user.name }}</a-descriptions-item>
        <a-descriptions-item label="邮箱">{{ user.email }}</a-descriptions-item>
        <a-descriptions-item label="电话">{{ user.phone }}</a-descriptions-item>
        <a-descriptions-item label="地址">{{ user.address }}</a-descriptions-item>
        <a-descriptions-item label="状态">
          <a-tag :color="user.status === 'active' ? 'green' : 'red'">
            {{ user.status === 'active' ? '激活' : '禁用' }}
          </a-tag>
        </a-descriptions-item>
        <a-descriptions-item label="创建时间">{{ user.createdAt }}</a-descriptions-item>
      </a-descriptions>
      
      <template #footer>
        <a-space>
          <a-button type="primary" @click="handleEdit">编辑</a-button>
          <a-button @click="visible = false">关闭</a-button>
        </a-space>
      </template>
    </a-drawer>
  </div>
</template>

<script setup lang="ts">
const visible = ref(false)

const user = reactive({
  name: '张三',
  email: 'zhangsan@example.com',
  phone: '13800138000',
  address: '北京市朝阳区',
  status: 'active',
  createdAt: '2024-01-01 12:00:00'
})

const handleDetail = () => {
  visible.value = true
}

const handleEdit = () => {
  console.log('编辑')
}
</script>
```

### 3. 多层抽屉

```vue
<template>
  <div>
    <a-button @click="visible1 = true">打开第一层</a-button>
    
    <a-drawer 
      v-model:visible="visible1"
      title="第一层抽屉"
      width="600px"
    >
      <p>这是第一层抽屉</p>
      <a-button @click="visible2 = true">打开第二层</a-button>
      
      <a-drawer 
        v-model:visible="visible2"
        title="第二层抽屉"
        width="500px"
      >
        <p>这是第二层抽屉</p>
      </a-drawer>
    </a-drawer>
  </div>
</template>

<script setup lang="ts">
const visible1 = ref(false)
const visible2 = ref(false)
</script>
```

### 4. 确认关闭

```vue
<template>
  <div>
    <a-button @click="visible = true">打开抽屉</a-button>
    <a-drawer 
      v-model:visible="visible"
      title="确认关闭"
      @before-close="handleBeforeClose"
    >
      <p>关闭时会提示确认</p>
    </a-drawer>
  </div>
</template>

<script setup lang="ts">
import { Modal } from '@arco-design/web-vue'

const visible = ref(false)

const handleBeforeClose = (done: (closed: boolean) => void) => {
  Modal.confirm({
    title: '确认关闭',
    content: '确定要关闭吗？',
    onOk: () => done(true),
    onCancel: () => done(false)
  })
}
</script>
```

## 常见问题

### 1. 抽屉不显示

**问题**: 抽屉打开但不显示

**解决**: 检查 v-model:visible

```vue
<template>
  <!-- ❌ 错误：使用 v-model -->
  <a-drawer v-model="visible" />
  
  <!-- ✅ 正确：使用 v-model:visible -->
  <a-drawer v-model:visible="visible" />
</template>
```

### 2. 抽屉宽度问题

**问题**: 抽屉宽度不正确

**解决**: 使用 width 属性

```vue
<template>
  <!-- 左右抽屉使用 width -->
  <a-drawer 
    v-model:visible="visible"
    placement="right"
    :width="500"
  />
  
  <!-- 上下抽屉使用 height -->
  <a-drawer 
    v-model:visible="visible"
    placement="top"
    :height="300"
  />
</template>
```

### 3. 抽屉滚动问题

**问题**: 抽屉内容无法滚动

**解决**: 设置抽屉样式

```vue
<template>
  <a-drawer 
    v-model:visible="visible"
    :drawer-style="{ maxHeight: '100vh' }"
  >
    <div style="height: 100%; overflow: auto">
      长内容...
    </div>
  </a-drawer>
</template>
```

### 4. 多层抽屉遮罩

**问题**: 多层抽屉遮罩重叠

**解决**: 设置内层抽屉无遮罩

```vue
<template>
  <a-drawer v-model:visible="visible1">
    <a-drawer 
      v-model:visible="visible2"
      :mask="false"
    />
  </a-drawer>
</template>
```

## 完整示例

```vue
<template>
  <div class="drawer-demo">
    <!-- 表单抽屉 -->
    <a-card title="表单抽屉" style="margin-bottom: 16px">
      <a-button type="primary" @click="handleAdd">
        <template #icon><icon-plus /></template>
        新增用户
      </a-button>
    </a-card>
    
    <!-- 详情抽屉 -->
    <a-card title="详情抽屉" style="margin-bottom: 16px">
      <a-table :data="tableData">
        <template #columns>
          <a-table-column title="姓名" data-index="name" />
          <a-table-column title="邮箱" data-index="email" />
          <a-table-column title="操作">
            <template #cell="{ record }">
              <a-button type="text" @click="handleDetail(record)">
                查看详情
              </a-button>
            </template>
          </a-table-column>
        </template>
      </a-table>
    </a-card>
    
    <!-- 表单抽屉 -->
    <a-drawer 
      v-model:visible="formVisible"
      :title="form.id ? '编辑用户' : '新增用户'"
      width="500px"
    >
      <a-form 
        :model="form" 
        :rules="rules"
        layout="vertical"
      >
        <a-form-item field="name" label="姓名">
          <a-input v-model="form.name" placeholder="请输入姓名" />
        </a-form-item>
        
        <a-form-item field="email" label="邮箱">
          <a-input v-model="form.email" placeholder="请输入邮箱" />
        </a-form-item>
        
        <a-form-item field="phone" label="电话">
          <a-input v-model="form.phone" placeholder="请输入电话" />
        </a-form-item>
      </a-form>
      
      <template #footer>
        <a-space>
          <a-button @click="formVisible = false">取消</a-button>
          <a-button type="primary" :loading="loading" @click="handleSubmit">
            提交
          </a-button>
        </a-space>
      </template>
    </a-drawer>
    
    <!-- 详情抽屉 -->
    <a-drawer 
      v-model:visible="detailVisible"
      title="用户详情"
      width="600px"
    >
      <a-descriptions :column="1" bordered>
        <a-descriptions-item label="姓名">{{ currentUser.name }}</a-descriptions-item>
        <a-descriptions-item label="邮箱">{{ currentUser.email }}</a-descriptions-item>
        <a-descriptions-item label="电话">{{ currentUser.phone }}</a-descriptions-item>
        <a-descriptions-item label="状态">
          <a-tag color="green">激活</a-tag>
        </a-descriptions-item>
      </a-descriptions>
      
      <template #footer>
        <a-space>
          <a-button type="primary" @click="handleEdit">编辑</a-button>
          <a-button @click="detailVisible = false">关闭</a-button>
        </a-space>
      </template>
    </a-drawer>
  </div>
</template>

<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const formVisible = ref(false)
const detailVisible = ref(false)
const loading = ref(false)

const form = reactive({
  id: null,
  name: '',
  email: '',
  phone: ''
})

const currentUser = reactive({
  name: '',
  email: '',
  phone: ''
})

const rules = {
  name: [{ required: true, message: '请输入姓名' }],
  email: [{ required: true, message: '请输入邮箱' }]
}

const tableData = [
  { id: 1, name: '张三', email: 'zhangsan@example.com', phone: '13800138000' },
  { id: 2, name: '李四', email: 'lisi@example.com', phone: '13900139000' }
]

const handleAdd = () => {
  Object.assign(form, {
    id: null,
    name: '',
    email: '',
    phone: ''
  })
  formVisible.value = true
}

const handleDetail = (record: any) => {
  Object.assign(currentUser, record)
  detailVisible.value = true
}

const handleEdit = () => {
  detailVisible.value = false
  Object.assign(form, currentUser)
  formVisible.value = true
}

const handleSubmit = async () => {
  loading.value = true
  try {
    await new Promise(resolve => setTimeout(resolve, 1000))
    Message.success('保存成功')
    formVisible.value = false
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.drawer-demo {
  padding: 20px;
}
</style>
```

## 相关资源

- [官方文档](https://arco.design/vue/component/drawer)
- [Drawer API](https://arco.design/vue/component/drawer#API)
- [类型定义](../../../node_modules/@arco-design/web-vue/es/drawer/interface.d.ts)
