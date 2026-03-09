# Spin 加载组件

Spin 是常用的加载指示器组件，用于展示加载状态。

## 目录

- [基础用法](#基础用法)
- [加载类型](#加载类型)
- [加载配置](#加载配置)
- [最佳实践](#最佳实践)
- [常见问题](#常见问题)

## 基础用法

### 简单加载

```vue
<template>
  <a-spin />
</template>
```

### 带提示文字

```vue
<template>
  <a-spin tip="加载中..." />
</template>
```

### 不同尺寸

```vue
<template>
  <a-space>
    <a-spin :size="20" />
    <a-spin :size="30" />
    <a-spin :size="40" />
  </a-space>
</template>
```

### 包裹内容

```vue
<template>
  <a-spin :loading="loading" tip="加载中...">
    <div style="padding: 20px">
      这是要加载的内容区域
    </div>
  </a-spin>
  
  <a-button @click="toggleLoading" style="margin-top: 16px">
    {{ loading ? '停止加载' : '开始加载' }}
  </a-button>
</template>

<script setup lang="ts">
const loading = ref(false)

const toggleLoading = () => {
  loading.value = !loading.value
}
</script>
```

## 加载类型

### 圆点加载

```vue
<template>
  <a-spin type="dot" />
</template>
```

### 默认加载

```vue
<template>
  <a-spin type="circle" />
</template>
```

## 加载配置

### 自定义颜色

```vue
<template>
  <a-space>
    <a-spin :size="30" color="#165dff" />
    <a-spin :size="30" color="#00b42a" />
    <a-spin :size="30" color="#f53f3f" />
  </a-space>
</template>
```

### 延迟加载

```vue
<template>
  <a-spin :loading="loading" :delay="500">
    <div>内容</div>
  </a-spin>
</template>

<script setup lang="ts">
const loading = ref(true)
</script>
```

### 全屏加载

```vue
<template>
  <a-button @click="showFullscreen">显示全屏加载</a-button>
</template>

<script setup lang="ts">
import { Spin } from '@arco-design/web-vue'

const showFullscreen = () => {
  const spin = Spin.open({
    tip: '加载中...'
  })
  
  setTimeout(() => {
    spin.close()
  }, 2000)
}
</script>
```

## 最佳实践

### 1. 容器加载

```vue
<template>
  <a-spin :loading="loading" tip="加载中...">
    <a-card title="数据卡片">
      <a-list :data="data">
        <template #item="{ item }">
          <a-list-item>{{ item.title }}</a-list-item>
        </template>
      </a-list>
    </a-card>
  </a-spin>
  
  <a-button @click="loadData" style="margin-top: 16px">加载数据</a-button>
</template>

<script setup lang="ts">
const loading = ref(false)
const data = ref([])

const loadData = async () => {
  loading.value = true
  try {
    await new Promise(resolve => setTimeout(resolve, 2000))
    data.value = [
      { title: '项目1' },
      { title: '项目2' },
      { title: '项目3' }
    ]
  } finally {
    loading.value = false
  }
}
</script>
```

### 2. 表格加载

```vue
<template>
  <a-spin :loading="loading" tip="加载表格数据...">
    <a-table :data="tableData">
      <template #columns>
        <a-table-column title="姓名" data-index="name" />
        <a-table-column title="邮箱" data-index="email" />
      </template>
    </a-table>
  </a-spin>
</template>

<script setup lang="ts">
const loading = ref(false)
const tableData = ref([])

const loadTableData = async () => {
  loading.value = true
  try {
    await new Promise(resolve => setTimeout(resolve, 2000))
    tableData.value = [
      { name: '张三', email: 'zhangsan@example.com' },
      { name: '李四', email: 'lisi@example.com' }
    ]
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  loadTableData()
})
</script>
```

### 3. 按钮加载

```vue
<template>
  <a-button 
    type="primary" 
    :loading="loading"
    @click="handleSubmit"
  >
    提交
  </a-button>
</template>

<script setup lang="ts">
import { Message } from '@arco-design/web-vue'

const loading = ref(false)

const handleSubmit = async () => {
  loading.value = true
  try {
    await new Promise(resolve => setTimeout(resolve, 2000))
    Message.success('提交成功')
  } finally {
    loading.value = false
  }
}
</script>
```

### 4. 分段加载

```vue
<template>
  <div>
    <a-spin :loading="loading1" tip="加载第一部分...">
      <a-card title="第一部分">
        {{ data1 }}
      </a-card>
    </a-spin>
    
    <a-spin :loading="loading2" tip="加载第二部分..." style="margin-top: 16px">
      <a-card title="第二部分">
        {{ data2 }}
      </a-card>
    </a-spin>
  </div>
</template>

<script setup lang="ts">
const loading1 = ref(false)
const loading2 = ref(false)
const data1 = ref('')
const data2 = ref('')

const loadData = async () => {
  loading1.value = true
  loading2.value = true
  
  // 加载第一部分
  setTimeout(() => {
    data1.value = '第一部分数据'
    loading1.value = false
  }, 1000)
  
  // 加载第二部分
  setTimeout(() => {
    data2.value = '第二部分数据'
    loading2.value = false
  }, 2000)
}

onMounted(() => {
  loadData()
})
</script>
```

### 5. 空状态加载

```vue
<template>
  <a-spin :loading="loading">
    <div v-if="!loading && data.length === 0">
      <a-empty description="暂无数据" />
    </div>
    <div v-else>
      <a-list :data="data">
        <template #item="{ item }">
          <a-list-item>{{ item.title }}</a-list-item>
        </template>
      </a-list>
    </div>
  </a-spin>
</template>

<script setup lang="ts">
const loading = ref(true)
const data = ref([])

const loadData = async () => {
  loading.value = true
  try {
    await new Promise(resolve => setTimeout(resolve, 2000))
    // data.value = [{ title: '项目1' }]
    data.value = []
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  loadData()
})
</script>
```

## 常见问题

### 1. 加载不显示

**问题**: loading 设置为 true 但不显示

**解决**: 检查 loading 属性

```vue
<template>
  <!-- ❌ 错误：没有 loading 属性 -->
  <a-spin />
  
  <!-- ✅ 正确：有 loading 属性 -->
  <a-spin :loading="true" />
</template>
```

### 2. 加载覆盖问题

**问题**: 加载遮罩不覆盖内容

**解决**: 包裹需要加载的内容

```vue
<template>
  <!-- ❌ 错误：没有包裹内容 -->
  <a-spin :loading="loading" />
  <div>内容</div>
  
  <!-- ✅ 正确：包裹内容 -->
  <a-spin :loading="loading">
    <div>内容</div>
  </a-spin>
</template>
```

### 3. 加载尺寸问题

**问题**: 加载图标太大或太小

**解决**: 使用 size 属性

```vue
<template>
  <a-spin :size="20" />
  <a-spin :size="30" />
  <a-spin :size="40" />
</template>
```

### 4. 加载状态不更新

**问题**: loading 状态改变但界面不更新

**解决**: 确保使用响应式数据

```vue
<script setup lang="ts">
// ❌ 错误：普通变量
let loading = false

// ✅ 正确：响应式数据
const loading = ref(false)
</script>
```

## 完整示例

```vue
<template>
  <div class="spin-demo">
    <!-- 基础加载 -->
    <a-card title="基础加载" style="margin-bottom: 16px">
      <a-space>
        <a-spin />
        <a-spin :size="30" />
        <a-spin :size="40" color="#165dff" />
      </a-space>
    </a-card>
    
    <!-- 带提示文字 -->
    <a-card title="带提示文字" style="margin-bottom: 16px">
      <a-spin tip="加载中..." />
    </a-card>
    
    <!-- 容器加载 -->
    <a-card title="容器加载" style="margin-bottom: 16px">
      <a-spin :loading="loading1" tip="加载数据中...">
        <a-list :data="data1">
          <template #item="{ item }">
            <a-list-item>{{ item.title }}</a-list-item>
          </template>
        </a-list>
      </a-spin>
      
      <a-button 
        type="primary" 
        style="margin-top: 16px"
        @click="loadData1"
      >
        加载数据
      </a-button>
    </a-card>
    
    <!-- 表格加载 -->
    <a-card title="表格加载" style="margin-bottom: 16px">
      <a-spin :loading="loading2" tip="加载表格数据...">
        <a-table :data="data2">
          <template #columns>
            <a-table-column title="姓名" data-index="name" />
            <a-table-column title="邮箱" data-index="email" />
            <a-table-column title="状态" data-index="status" />
          </template>
        </a-table>
      </a-spin>
      
      <a-button 
        type="primary" 
        style="margin-top: 16px"
        @click="loadData2"
      >
        加载表格
      </a-button>
    </a-card>
    
    <!-- 全屏加载 -->
    <a-card title="全屏加载">
      <a-button type="primary" @click="showFullscreen">
        显示全屏加载
      </a-button>
    </a-card>
  </div>
</template>

<script setup lang="ts">
import { Spin, Message } from '@arco-design/web-vue'

const loading1 = ref(false)
const loading2 = ref(false)
const data1 = ref([])
const data2 = ref([])

const loadData1 = async () => {
  loading1.value = true
  try {
    await new Promise(resolve => setTimeout(resolve, 2000))
    data1.value = [
      { title: '项目1' },
      { title: '项目2' },
      { title: '项目3' }
    ]
    Message.success('加载成功')
  } finally {
    loading1.value = false
  }
}

const loadData2 = async () => {
  loading2.value = true
  try {
    await new Promise(resolve => setTimeout(resolve, 2000))
    data2.value = [
      { name: '张三', email: 'zhangsan@example.com', status: '激活' },
      { name: '李四', email: 'lisi@example.com', status: '禁用' }
    ]
    Message.success('加载成功')
  } finally {
    loading2.value = false
  }
}

const showFullscreen = () => {
  const spin = Spin.open({
    tip: '全屏加载中...'
  })
  
  setTimeout(() => {
    spin.close()
    Message.success('加载完成')
  }, 2000)
}
</script>

<style scoped>
.spin-demo {
  padding: 20px;
}
</style>
```

## 相关资源

- [官方文档](https://arco.design/vue/component/spin)
- [Spin API](https://arco.design/vue/component/spin#API)
