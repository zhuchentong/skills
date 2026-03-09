# Tag 标签组件

Tag 是常用的标记组件，用于展示标签或进行标记选择。

## 目录

- [基础用法](#基础用法)
- [标签颜色](#标签颜色)
- [可关闭标签](#可关闭标签)
- [可选择标签](#可选择标签)
- [最佳实践](#最佳实践)
- [常见问题](#常见问题)

## 基础用法

### 简单标签

```vue
<template>
  <a-tag>标签</a-tag>
</template>
```

### 不同颜色

```vue
<template>
  <a-space>
    <a-tag color="red">红色</a-tag>
    <a-tag color="green">绿色</a-tag>
    <a-tag color="blue">蓝色</a-tag>
    <a-tag color="orange">橙色</a-tag>
    <a-tag color="purple">紫色</a-tag>
  </a-space>
</template>
```

### 不同尺寸

```vue
<template>
  <a-space>
    <a-tag size="small">小标签</a-tag>
    <a-tag size="medium">中标签</a-tag>
    <a-tag size="large">大标签</a-tag>
  </a-space>
</template>
```

### 可关闭标签

```vue
<template>
  <a-space>
    <a-tag 
      v-for="tag in tags"
      :key="tag"
      closable
      @close="handleClose(tag)"
    >
      {{ tag }}
    </a-tag>
  </a-space>
</template>

<script setup lang="ts">
const tags = ref(['标签1', '标签2', '标签3'])

const handleClose = (tag: string) => {
  tags.value = tags.value.filter(t => t !== tag)
}
</script>
```

## 标签颜色

### 预设颜色

```vue
<template>
  <a-space wrap>
    <a-tag color="red">红色</a-tag>
    <a-tag color="orangered">橙红色</a-tag>
    <a-tag color="orange">橙色</a-tag>
    <a-tag color="gold">金色</a-tag>
    <a-tag color="lime">青柠色</a-tag>
    <a-tag color="green">绿色</a-tag>
    <a-tag color="cyan">青色</a-tag>
    <a-tag color="blue">蓝色</a-tag>
    <a-tag color="arcoblue">极客蓝</a-tag>
    <a-tag color="purple">紫色</a-tag>
    <a-tag color="pinkpurple">粉紫色</a-tag>
    <a-tag color="magenta">洋红色</a-tag>
    <a-tag color="gray">灰色</a-tag>
  </a-space>
</template>
```

### 自定义颜色

```vue
<template>
  <a-space>
    <a-tag color="#f53f3f">自定义红色</a-tag>
    <a-tag color="#00b42a">自定义绿色</a-tag>
    <a-tag color="#165dff">自定义蓝色</a-tag>
  </a-space>
</template>
```

### 半透明标签

```vue
<template>
  <a-space>
    <a-tag color="red" bordered>红色</a-tag>
    <a-tag color="green" bordered>绿色</a-tag>
    <a-tag color="blue" bordered>蓝色</a-tag>
  </a-space>
</template>
```

## 可关闭标签

### 基础可关闭

```vue
<template>
  <a-tag closable>可关闭标签</a-tag>
</template>
```

### 动态添加删除

```vue
<template>
  <div>
    <a-space wrap>
      <a-tag 
        v-for="tag in tags"
        :key="tag"
        closable
        color="blue"
        @close="handleClose(tag)"
      >
        {{ tag }}
      </a-tag>
      <a-input
        v-if="inputVisible"
        ref="inputRef"
        v-model="inputValue"
        size="small"
        style="width: 100px"
        @blur="handleInputConfirm"
        @press-enter="handleInputConfirm"
      />
      <a-tag 
        v-else
        style="border-style: dashed; cursor: pointer"
        @click="showInput"
      >
        <icon-plus /> 添加标签
      </a-tag>
    </a-space>
  </div>
</template>

<script setup lang="ts">
const tags = ref(['标签1', '标签2', '标签3'])
const inputVisible = ref(false)
const inputValue = ref('')
const inputRef = ref()

const handleClose = (tag: string) => {
  tags.value = tags.value.filter(t => t !== tag)
}

const showInput = () => {
  inputVisible.value = true
  nextTick(() => {
    inputRef.value?.focus()
  })
}

const handleInputConfirm = () => {
  if (inputValue.value && !tags.value.includes(inputValue.value)) {
    tags.value.push(inputValue.value)
  }
  inputVisible.value = false
  inputValue.value = ''
}
</script>
```

## 可选择标签

### 基础选择

```vue
<template>
  <a-tag 
    checkable
    :checked="checked"
    @change="checked = $event"
  >
    可选择标签
  </a-tag>
</template>

<script setup lang="ts">
const checked = ref(false)
</script>
```

### 多选标签

```vue
<template>
  <a-space>
    <a-tag 
      v-for="tag in tags"
      :key="tag.value"
      checkable
      :checked="selectedTags.includes(tag.value)"
      @change="(checked) => handleTagChange(tag.value, checked)"
    >
      {{ tag.label }}
    </a-tag>
  </a-space>
  <p>已选: {{ selectedTags.join(', ') }}</p>
</template>

<script setup lang="ts">
const tags = [
  { value: 'frontend', label: '前端' },
  { value: 'backend', label: '后端' },
  { value: 'devops', label: '运维' }
]

const selectedTags = ref(['frontend'])

const handleTagChange = (value: string, checked: boolean) => {
  if (checked) {
    selectedTags.value.push(value)
  } else {
    selectedTags.value = selectedTags.value.filter(t => t !== value)
  }
}
</script>
```

## 最佳实践

### 1. 状态标签

```vue
<template>
  <a-space direction="vertical">
    <div v-for="item in data" :key="item.id">
      <span>{{ item.name }}</span>
      <a-tag :color="getStatusColor(item.status)">
        {{ getStatusText(item.status) }}
      </a-tag>
    </div>
  </a-space>
</template>

<script setup lang="ts">
const data = [
  { id: 1, name: '任务1', status: 'pending' },
  { id: 2, name: '任务2', status: 'processing' },
  { id: 3, name: '任务3', status: 'completed' },
  { id: 4, name: '任务4', status: 'failed' }
]

const getStatusColor = (status: string) => {
  const colors = {
    pending: 'gray',
    processing: 'blue',
    completed: 'green',
    failed: 'red'
  }
  return colors[status]
}

const getStatusText = (status: string) => {
  const texts = {
    pending: '待处理',
    processing: '处理中',
    completed: '已完成',
    failed: '失败'
  }
  return texts[status]
}
</script>
```

### 2. 文章标签

```vue
<template>
  <a-card>
    <template #title>
      文章标题
    </template>
    <template #extra>
      <a-space>
        <a-tag v-for="tag in tags" :key="tag" color="arcoblue">
          {{ tag }}
        </a-tag>
      </a-space>
    </template>
    <p>文章内容...</p>
  </a-card>
</template>

<script setup lang="ts">
const tags = ['Vue', 'TypeScript', '前端']
</script>
```

### 3. 用户标签

```vue
<template>
  <a-space>
    <a-avatar>A</a-avatar>
    <div>
      <div>用户名</div>
      <a-space>
        <a-tag v-for="role in roles" :key="role" size="small">
          {{ role }}
        </a-tag>
      </a-space>
    </div>
  </a-space>
</template>

<script setup lang="ts">
const roles = ['管理员', '开发者']
</script>
```

### 4. 筛选标签

```vue
<template>
  <div>
    <div style="margin-bottom: 16px">筛选条件：</div>
    <a-space wrap>
      <a-tag 
        v-for="filter in filters"
        :key="filter.key"
        closable
        @close="handleRemoveFilter(filter.key)"
      >
        {{ filter.label }}: {{ filter.value }}
      </a-tag>
      <a-button size="small" @click="clearFilters">清除全部</a-button>
    </a-space>
  </div>
</template>

<script setup lang="ts">
const filters = ref([
  { key: 'status', label: '状态', value: '已完成' },
  { key: 'date', label: '日期', value: '2024-01-01' },
  { key: 'category', label: '分类', value: '前端' }
])

const handleRemoveFilter = (key: string) => {
  filters.value = filters.value.filter(f => f.key !== key)
}

const clearFilters = () => {
  filters.value = []
}
</script>
```

### 5. 数量标签

```vue
<template>
  <a-space>
    <a-badge :count="5">
      <a-button>消息</a-button>
    </a-badge>
    <a-tag color="red">{{ count }}</a-tag>
  </a-space>
</template>

<script setup lang="ts">
const count = ref(99)
</script>
```

## 常见问题

### 1. 标签颜色不生效

**问题**: 自定义颜色不显示

**解决**: 使用正确的颜色格式

```vue
<template>
  <!-- ❌ 错误：颜色名称错误 -->
  <a-tag color="primary">标签</a-tag>
  
  <!-- ✅ 正确：使用预设颜色 -->
  <a-tag color="blue">标签</a-tag>
  
  <!-- ✅ 正确：使用十六进制颜色 -->
  <a-tag color="#165dff">标签</a-tag>
</template>
```

### 2. 标签换行问题

**问题**: 多个标签不换行

**解决**: 使用 Space 组件

```vue
<template>
  <!-- ❌ 错误：不换行 -->
  <span>
    <a-tag>标签1</a-tag>
    <a-tag>标签2</a-tag>
  </span>
  
  <!-- ✅ 正确：自动换行 -->
  <a-space wrap>
    <a-tag>标签1</a-tag>
    <a-tag>标签2</a-tag>
  </a-space>
</template>
```

### 3. 可关闭标签事件

**问题**: 关闭事件不触发

**解决**: 使用 @close 事件

```vue
<template>
  <!-- ❌ 错误：没有监听 close 事件 -->
  <a-tag closable>标签</a-tag>
  
  <!-- ✅ 正确：监听 close 事件 -->
  <a-tag closable @close="handleClose">标签</a-tag>
</template>
```

### 4. 标签尺寸问题

**问题**: 标签尺寸不符合预期

**解决**: 使用 size 属性

```vue
<template>
  <a-tag size="small">小标签</a-tag>
  <a-tag size="medium">中标签</a-tag>
  <a-tag size="large">大标签</a-tag>
</template>
```

## 完整示例

```vue
<template>
  <div class="tag-demo">
    <!-- 预设颜色 -->
    <a-card title="预设颜色" style="margin-bottom: 16px">
      <a-space wrap>
        <a-tag color="red">红色</a-tag>
        <a-tag color="orangered">橙红色</a-tag>
        <a-tag color="orange">橙色</a-tag>
        <a-tag color="gold">金色</a-tag>
        <a-tag color="lime">青柠色</a-tag>
        <a-tag color="green">绿色</a-tag>
        <a-tag color="cyan">青色</a-tag>
        <a-tag color="blue">蓝色</a-tag>
        <a-tag color="arcoblue">极客蓝</a-tag>
        <a-tag color="purple">紫色</a-tag>
      </a-space>
    </a-card>
    
    <!-- 状态标签 -->
    <a-card title="状态标签" style="margin-bottom: 16px">
      <a-space direction="vertical">
        <div v-for="item in data" :key="item.id">
          <span style="margin-right: 8px">{{ item.name }}</span>
          <a-tag :color="getStatusColor(item.status)" size="small">
            {{ getStatusText(item.status) }}
          </a-tag>
        </div>
      </a-space>
    </a-card>
    
    <!-- 可关闭标签 -->
    <a-card title="可关闭标签" style="margin-bottom: 16px">
      <a-space wrap>
        <a-tag 
          v-for="tag in tags"
          :key="tag"
          closable
          color="blue"
          @close="handleClose(tag)"
        >
          {{ tag }}
        </a-tag>
        <a-input
          v-if="inputVisible"
          ref="inputRef"
          v-model="inputValue"
          size="small"
          style="width: 100px"
          @blur="handleInputConfirm"
          @press-enter="handleInputConfirm"
        />
        <a-tag 
          v-else
          style="border-style: dashed; cursor: pointer"
          @click="showInput"
        >
          <icon-plus /> 添加标签
        </a-tag>
      </a-space>
    </a-card>
    
    <!-- 可选择标签 -->
    <a-card title="可选择标签">
      <a-space wrap>
        <a-tag 
          v-for="tag in selectableTags"
          :key="tag.value"
          checkable
          :checked="selectedTags.includes(tag.value)"
          :color="selectedTags.includes(tag.value) ? 'blue' : 'gray'"
          @change="(checked) => handleTagChange(tag.value, checked)"
        >
          {{ tag.label }}
        </a-tag>
      </a-space>
      <p style="margin-top: 16px">已选: {{ selectedTags.join(', ') }}</p>
    </a-card>
  </div>
</template>

<script setup lang="ts">
const data = [
  { id: 1, name: '任务1', status: 'pending' },
  { id: 2, name: '任务2', status: 'processing' },
  { id: 3, name: '任务3', status: 'completed' },
  { id: 4, name: '任务4', status: 'failed' }
]

const getStatusColor = (status: string) => {
  const colors = {
    pending: 'gray',
    processing: 'blue',
    completed: 'green',
    failed: 'red'
  }
  return colors[status]
}

const getStatusText = (status: string) => {
  const texts = {
    pending: '待处理',
    processing: '处理中',
    completed: '已完成',
    failed: '失败'
  }
  return texts[status]
}

const tags = ref(['标签1', '标签2', '标签3'])
const inputVisible = ref(false)
const inputValue = ref('')
const inputRef = ref()

const handleClose = (tag: string) => {
  tags.value = tags.value.filter(t => t !== tag)
}

const showInput = () => {
  inputVisible.value = true
  nextTick(() => {
    inputRef.value?.focus()
  })
}

const handleInputConfirm = () => {
  if (inputValue.value && !tags.value.includes(inputValue.value)) {
    tags.value.push(inputValue.value)
  }
  inputVisible.value = false
  inputValue.value = ''
}

const selectableTags = [
  { value: 'frontend', label: '前端' },
  { value: 'backend', label: '后端' },
  { value: 'devops', label: '运维' },
  { value: 'design', label: '设计' }
]

const selectedTags = ref(['frontend'])

const handleTagChange = (value: string, checked: boolean) => {
  if (checked) {
    selectedTags.value.push(value)
  } else {
    selectedTags.value = selectedTags.value.filter(t => t !== value)
  }
}
</script>

<style scoped>
.tag-demo {
  max-width: 800px;
  margin: 0 auto;
  padding: 20px;
}
</style>
```

## 相关资源

- [官方文档](https://arco.design/vue/component/tag)
- [Tag API](https://arco.design/vue/component/tag#API)
- [类型定义](../../../node_modules/@arco-design/web-vue/es/tag/interface.d.ts)
