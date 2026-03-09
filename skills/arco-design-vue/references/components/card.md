# Card 卡片组件

Card 是常用的容器组件，用于展示相关内容的集合。

## 目录

- [基础用法](#基础用法)
- [卡片类型](#卡片类型)
- [卡片操作](#卡片操作)
- [最佳实践](#最佳实践)
- [常见问题](#常见问题)

## 基础用法

### 简单卡片

```vue
<template>
  <a-card title="卡片标题">
    <p>这是卡片内容</p>
  </a-card>
</template>
```

### 无标题卡片

```vue
<template>
  <a-card>
    <p>这是无标题卡片内容</p>
  </a-card>
</template>
```

### 带边框的卡片

```vue
<template>
  <a-card title="卡片标题" bordered>
    <p>这是带边框的卡片</p>
  </a-card>
</template>
```

### 可悬浮的卡片

```vue
<template>
  <a-card title="可悬浮卡片" hoverable>
    <p>鼠标悬停时有阴影效果</p>
  </a-card>
</template>
```

## 卡片类型

### 基础卡片

```vue
<template>
  <a-card title="基础卡片">
    <p>这是基础卡片的内容</p>
  </a-card>
</template>
```

### 带图片的卡片

```vue
<template>
  <a-card 
    :style="{ width: '360px' }"
    :cover="coverImage"
    hoverable
  >
    <template #title>
      卡片标题
    </template>
    <template #description>
      这是卡片的描述信息
    </template>
    <p>这是卡片内容</p>
    <template #actions>
      <a-button type="text">操作1</a-button>
      <a-button type="text">操作2</a-button>
    </template>
  </a-card>
</template>

<script setup lang="ts">
const coverImage = 'https://example.com/image.jpg'
</script>
```

### 网格卡片

```vue
<template>
  <a-card title="网格卡片" :bordered="false">
    <a-row :gutter="16">
      <a-col :span="8" v-for="i in 6" :key="i">
        <a-card :style="{ marginBottom: '16px' }">
          <div>网格项 {{ i }}</div>
        </a-card>
      </a-col>
    </a-row>
  </a-card>
</template>
```

### 内嵌卡片

```vue
<template>
  <a-card title="外层卡片">
    <a-card title="内层卡片" :style="{ marginTop: '16px' }">
      <p>这是内嵌卡片的内容</p>
    </a-card>
  </a-card>
</template>
```

## 卡片操作

### 卡片头部操作

```vue
<template>
  <a-card title="卡片标题">
    <template #extra>
      <a-button type="link">更多</a-button>
    </template>
    <p>这是卡片内容</p>
  </a-card>
</template>
```

### 卡片底部操作

```vue
<template>
  <a-card title="卡片标题">
    <p>这是卡片内容</p>
    <template #actions>
      <a-space>
        <a-button type="primary">确认</a-button>
        <a-button>取消</a-button>
      </a-space>
    </template>
  </a-card>
</template>
```

### 可加载的卡片

```vue
<template>
  <a-card title="加载状态" :loading="loading">
    <p>这是卡片内容</p>
  </a-card>
  
  <a-button @click="toggleLoading">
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

## 最佳实践

### 1. 信息卡片

```vue
<template>
  <a-card :title="user.name">
    <template #extra>
      <a-tag color="blue">在线</a-tag>
    </template>
    
    <a-descriptions :column="1">
      <a-descriptions-item label="邮箱">{{ user.email }}</a-descriptions-item>
      <a-descriptions-item label="电话">{{ user.phone }}</a-descriptions-item>
      <a-descriptions-item label="地址">{{ user.address }}</a-descriptions-item>
    </a-descriptions>
    
    <template #actions>
      <a-button type="primary" size="small">编辑</a-button>
      <a-button size="small">删除</a-button>
    </template>
  </a-card>
</template>

<script setup lang="ts">
const user = {
  name: '张三',
  email: 'zhangsan@example.com',
  phone: '13800138000',
  address: '北京市朝阳区'
}
</script>
```

### 2. 统计卡片

```vue
<template>
  <a-row :gutter="16">
    <a-col :span="6" v-for="stat in statistics" :key="stat.title">
      <a-card>
        <a-statistic 
          :title="stat.title"
          :value="stat.value"
          :prefix="stat.prefix"
          :suffix="stat.suffix"
        />
      </a-card>
    </a-col>
  </a-row>
</template>

<script setup lang="ts">
const statistics = [
  { title: '总用户', value: 12345, prefix: '' },
  { title: '总收入', value: 500000, prefix: '¥' },
  { title: '订单数', value: 890, suffix: '单' },
  { title: '转化率', value: 78.5, suffix: '%' }
]
</script>
```

### 3. 列表卡片

```vue
<template>
  <a-card title="最近动态">
    <template #extra>
      <a-link>查看全部</a-link>
    </template>
    
    <a-list :data="activities" :bordered="false">
      <template #item="{ item }">
        <a-list-item>
          <a-list-item-meta
            :title="item.title"
            :description="item.description"
          />
          <template #actions>
            <span>{{ item.time }}</span>
          </template>
        </a-list-item>
      </template>
    </a-list>
  </a-card>
</template>

<script setup lang="ts">
const activities = [
  {
    title: '用户注册',
    description: '新用户 张三 完成注册',
    time: '3分钟前'
  },
  {
    title: '订单创建',
    description: '订单 #12345 已创建',
    time: '10分钟前'
  }
]
</script>
```

### 4. 卡片栅格

```vue
<template>
  <a-row :gutter="16">
    <a-col :span="8" v-for="item in items" :key="item.id">
      <a-card hoverable>
        <template #cover>
          <img :src="item.image" :alt="item.title" />
        </template>
        <a-card-meta :title="item.title" :description="item.description" />
        <template #actions>
          <icon-eye />
          <icon-edit />
          <icon-delete />
        </template>
      </a-card>
    </a-col>
  </a-row>
</template>

<script setup lang="ts">
const items = [
  {
    id: 1,
    title: '项目1',
    description: '这是项目1的描述',
    image: 'https://example.com/image1.jpg'
  },
  {
    id: 2,
    title: '项目2',
    description: '这是项目2的描述',
    image: 'https://example.com/image2.jpg'
  }
]
</script>
```

### 5. 折叠卡片

```vue
<template>
  <a-card title="可折叠卡片">
    <template #extra>
      <a-button 
        type="text"
        @click="collapsed = !collapsed"
      >
        {{ collapsed ? '展开' : '收起' }}
      </a-button>
    </template>
    
    <div v-show="!collapsed">
      <p>这是可折叠的内容</p>
    </div>
  </a-card>
</template>

<script setup lang="ts">
const collapsed = ref(false)
</script>
```

## 常见问题

### 1. 卡片宽度问题

**问题**: 卡片宽度不正确

**解决**: 使用 style 设置宽度

```vue
<template>
  <!-- 固定宽度 -->
  <a-card :style="{ width: '300px' }">
    内容
  </a-card>
  
  <!-- 100% 宽度 -->
  <a-card :style="{ width: '100%' }">
    内容
  </a-card>
</template>
```

### 2. 卡片间距问题

**问题**: 多个卡片之间没有间距

**解决**: 使用 Space 或 Row/Col

```vue
<template>
  <!-- 使用 Space -->
  <a-space direction="vertical">
    <a-card>卡片1</a-card>
    <a-card>卡片2</a-card>
  </a-space>
  
  <!-- 使用 Row/Col -->
  <a-row :gutter="16">
    <a-col :span="12">
      <a-card>卡片1</a-card>
    </a-col>
    <a-col :span="12">
      <a-card>卡片2</a-card>
    </a-col>
  </a-row>
</template>
```

### 3. 卡片内容溢出

**问题**: 卡片内容太长溢出

**解决**: 使用 CSS 控制溢出

```vue
<template>
  <a-card>
    <div style="max-height: 200px; overflow: auto">
      长内容...
    </div>
  </a-card>
</template>
```

### 4. 卡片阴影问题

**问题**: 卡片阴影不显示

**解决**: 使用 hoverable 或 bordered

```vue
<template>
  <!-- 悬停时显示阴影 -->
  <a-card hoverable>
    内容
  </a-card>
  
  <!-- 始终显示边框 -->
  <a-card bordered>
    内容
  </a-card>
</template>
```

## 完整示例

```vue
<template>
  <div class="card-demo">
    <!-- 统计卡片 -->
    <a-row :gutter="16" style="margin-bottom: 16px">
      <a-col :span="6" v-for="stat in statistics" :key="stat.title">
        <a-card>
          <a-statistic 
            :title="stat.title"
            :value="stat.value"
            :prefix="stat.prefix"
            :suffix="stat.suffix"
          />
        </a-card>
      </a-col>
    </a-row>
    
    <!-- 内容卡片 -->
    <a-row :gutter="16">
      <!-- 用户信息 -->
      <a-col :span="8">
        <a-card title="用户信息">
          <template #extra>
            <a-button type="text" size="small">编辑</a-button>
          </template>
          
          <a-space direction="vertical" fill>
            <div>
              <strong>姓名：</strong>{{ user.name }}
            </div>
            <div>
              <strong>邮箱：</strong>{{ user.email }}
            </div>
            <div>
              <strong>电话：</strong>{{ user.phone }}
            </div>
            <div>
              <strong>地址：</strong>{{ user.address }}
            </div>
          </a-space>
        </a-card>
      </a-col>
      
      <!-- 最近动态 -->
      <a-col :span="16">
        <a-card title="最近动态">
          <template #extra>
            <a-link>查看全部</a-link>
          </template>
          
          <a-list :data="activities" :bordered="false">
            <template #item="{ item }">
              <a-list-item>
                <a-list-item-meta
                  :title="item.title"
                  :description="item.description"
                />
                <template #actions>
                  <span>{{ item.time }}</span>
                </template>
              </a-list-item>
            </template>
          </a-list>
        </a-card>
      </a-col>
    </a-row>
  </div>
</template>

<script setup lang="ts">
const statistics = [
  { title: '总用户', value: 12345 },
  { title: '总收入', value: 500000, prefix: '¥' },
  { title: '订单数', value: 890, suffix: '单' },
  { title: '转化率', value: 78.5, suffix: '%' }
]

const user = {
  name: '张三',
  email: 'zhangsan@example.com',
  phone: '13800138000',
  address: '北京市朝阳区'
}

const activities = [
  {
    title: '用户注册',
    description: '新用户 张三 完成注册',
    time: '3分钟前'
  },
  {
    title: '订单创建',
    description: '订单 #12345 已创建',
    time: '10分钟前'
  },
  {
    title: '支付成功',
    description: '订单 #12345 支付成功',
    time: '15分钟前'
  }
]
</script>

<style scoped>
.card-demo {
  padding: 20px;
}
</style>
```

## 相关资源

- [官方文档](https://arco.design/vue/component/card)
- [Card API](https://arco.design/vue/component/card#API)
