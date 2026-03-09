# Comment 评论组件

Comment 组件用于展示评论信息，支持头像、作者、内容、时间等信息的展示。

## 目录

- [基础用法](#基础用法)
- [评论布局](#评论布局)
- [嵌套评论](#嵌套评论)
- [评论列表](#评论列表)
- [最佳实践](#最佳实践)

## 基础用法

### 简单评论

```vue
<template>
  <a-comment
    author="张三"
    content="这是一条评论内容"
    datetime="2024-01-01 12:00"
  />
</template>
```

### 带头像的评论

```vue
<template>
  <a-comment
    author="李四"
    avatar="https://example.com/avatar.jpg"
    content="这是带头像的评论"
    datetime="1 小时前"
  />
</template>
```

### 使用插槽

```vue
<template>
  <a-comment>
    <template #author>
      <a-space>
        <span>王五</span>
        <a-tag size="small" color="arcoblue">管理员</a-tag>
      </a-space>
    </template>
    <template #avatar>
      <a-avatar :style="{ backgroundColor: '#3370ff' }">W</a-avatar>
    </template>
    <template #content>
      <p>这是评论内容，可以包含复杂的 HTML 结构。</p>
      <p>支持多段落展示。</p>
    </template>
    <template #datetime>
      <a-space>
        <span>2024-01-01</span>
        <a-tooltip content="IP: 192.168.1.1">
          <i class="icon-park-outline:info" />
        </a-tooltip>
      </a-space>
    </template>
  </a-comment>
</template>
```

## 评论布局

### 对齐方式

```vue
<template>
  <a-space direction="vertical" :size="16">
    <!-- 左对齐（默认） -->
    <a-comment
      author="左对齐"
      content="评论内容"
      align="left"
    />
    
    <!-- 右对齐 -->
    <a-comment
      author="右对齐"
      content="评论内容"
      align="right"
    />
  </a-space>
</template>
```

### 操作按钮

```vue
<template>
  <a-comment author="用户A" content="评论内容">
    <template #actions>
      <a-space>
        <a-button type="text" size="small">
          <template #icon><i class="icon-park-outline:like" /></template>
          点赞
        </a-button>
        <a-button type="text" size="small">
          <template #icon><i class="icon-park-outline:comment" /></template>
          回复
        </a-button>
        <a-button type="text" size="small">
          <template #icon><i class="icon-park-outline:more" /></template>
        </a-button>
      </a-space>
    </template>
  </a-comment>
</template>
```

## 嵌套评论

### 评论回复

```vue
<template>
  <a-comment author="用户A" content="这是一条评论">
    <template #actions>
      <a-button type="text" size="small">回复</a-button>
    </template>
    
    <a-comment author="用户B" content="这是回复内容">
      <template #actions>
        <a-button type="text" size="small">回复</a-button>
      </template>
      
      <a-comment author="用户A" content="回复的回复">
        <template #actions>
          <a-button type="text" size="small">回复</a-button>
        </template>
      </a-comment>
    </a-comment>
  </a-comment>
</template>
```

### 评论树

```vue
<template>
  <a-comment
    v-for="comment in comments"
    :key="comment.id"
    :author="comment.author"
    :content="comment.content"
    :datetime="comment.datetime"
  >
    <template #actions>
      <a-button type="text" size="small" @click="handleReply(comment)">
        回复
      </a-button>
    </template>
    
    <a-comment
      v-for="reply in comment.replies"
      :key="reply.id"
      :author="reply.author"
      :content="reply.content"
      :datetime="reply.datetime"
    >
      <template #actions>
        <a-button type="text" size="small" @click="handleReply(reply)">
          回复
        </a-button>
      </template>
    </a-comment>
  </a-comment>
</template>

<script setup lang="ts">
const comments = ref([
  {
    id: 1,
    author: '用户A',
    content: '这是一条评论',
    datetime: '2 小时前',
    replies: [
      { id: 11, author: '用户B', content: '回复1', datetime: '1 小时前' },
      { id: 12, author: '用户C', content: '回复2', datetime: '30 分钟前' }
    ]
  }
])

const handleReply = (comment: any) => {
  console.log('回复:', comment)
}
</script>
```

## 评论列表

### 完整评论列表

```vue
<template>
  <div class="comment-list">
    <a-comment
      v-for="comment in comments"
      :key="comment.id"
      :author="comment.author"
      :datetime="comment.datetime"
    >
      <template #avatar>
        <a-avatar :style="{ backgroundColor: comment.color }">
          {{ comment.author.charAt(0) }}
        </a-avatar>
      </template>
      <template #content>
        <p>{{ comment.content }}</p>
      </template>
      <template #actions>
        <a-space>
          <a-button type="text" size="small" @click="handleLike(comment)">
            <template #icon><i class="icon-park-outline:like" /></template>
            {{ comment.likes }}
          </a-button>
          <a-button type="text" size="small" @click="handleReply(comment)">
            回复
          </a-button>
        </a-space>
      </template>
    </a-comment>
  </div>
</template>

<script setup lang="ts">
const comments = ref([
  {
    id: 1,
    author: '张三',
    content: '非常好的文章！',
    datetime: '2024-01-01 10:00',
    color: '#3370ff',
    likes: 10
  },
  {
    id: 2,
    author: '李四',
    content: '学习了，感谢分享！',
    datetime: '2024-01-01 11:00',
    color: '#00b42a',
    likes: 5
  }
])

const handleLike = (comment: any) => {
  comment.likes++
}

const handleReply = (comment: any) => {
  console.log('回复:', comment)
}
</script>
```

### 带分页的评论列表

```vue
<template>
  <div class="comment-page">
    <a-comment
      v-for="comment in commentList"
      :key="comment.id"
      :author="comment.author"
      :content="comment.content"
      :datetime="comment.datetime"
    />
    
    <a-pagination
      v-model:current="pagination.current"
      :total="pagination.total"
      :page-size="pagination.pageSize"
      @change="loadComments"
    />
  </div>
</template>

<script setup lang="ts">
const commentList = ref([])
const pagination = reactive({
  current: 1,
  pageSize: 10,
  total: 0
})

const loadComments = async () => {
  // 加载评论数据
}

onMounted(() => {
  loadComments()
})
</script>
```

## 最佳实践

### 1. 评论表单

```vue
<template>
  <div class="comment-form">
    <a-comment>
      <template #avatar>
        <a-avatar :style="{ backgroundColor: '#3370ff' }">
          {{ user.name.charAt(0) }}
        </a-avatar>
      </template>
      <template #content>
        <a-form :model="form" @submit="handleSubmit">
          <a-form-item>
            <a-textarea
              v-model="form.content"
              placeholder="写下你的评论..."
              :auto-size="{ minRows: 3, maxRows: 6 }"
              :max-length="500"
              show-word-limit
            />
          </a-form-item>
          <a-form-item>
            <a-space>
              <a-button type="primary" html-type="submit" :loading="loading">
                发表评论
              </a-button>
            </a-space>
          </a-form-item>
        </a-form>
      </template>
    </a-comment>
  </div>
</template>

<script setup lang="ts">
const user = reactive({ name: '用户' })
const loading = ref(false)
const form = reactive({ content: '' })

const handleSubmit = async () => {
  if (!form.content.trim()) {
    Message.warning('请输入评论内容')
    return
  }
  
  loading.value = true
  try {
    // 提交评论
    Message.success('评论发表成功')
    form.content = ''
  } finally {
    loading.value = false
  }
}
</script>
```

### 2. 评论状态

```vue
<template>
  <a-comment
    :author="comment.author"
    :content="comment.content"
    :datetime="comment.datetime"
  >
    <template #actions>
      <a-space>
        <a-button
          type="text"
          size="small"
          :class="{ 'liked': comment.liked }"
          @click="toggleLike"
        >
          <template #icon>
            <i :class="comment.liked ? 'icon-park-outline:like' : 'icon-park-outline:like'" />
          </template>
          {{ comment.likes }}
        </a-button>
        <a-button type="text" size="small" @click="showReplyInput = true">
          回复
        </a-button>
        <a-popconfirm
          v-if="comment.canDelete"
          content="确定删除这条评论吗？"
          @ok="handleDelete"
        >
          <a-button type="text" size="small" status="danger">
            删除
          </a-button>
        </a-popconfirm>
      </a-space>
    </template>
    
    <template v-if="showReplyInput">
      <a-input
        v-model="replyContent"
        placeholder="输入回复..."
        @press-enter="submitReply"
      >
        <template #append>
          <a-button type="primary" size="small" @click="submitReply">
            发送
          </a-button>
        </template>
      </a-input>
    </template>
  </a-comment>
</template>

<script setup lang="ts">
const comment = reactive({
  author: '用户',
  content: '评论内容',
  datetime: '1 小时前',
  likes: 10,
  liked: false,
  canDelete: true
})

const showReplyInput = ref(false)
const replyContent = ref('')

const toggleLike = () => {
  comment.liked = !comment.liked
  comment.likes += comment.liked ? 1 : -1
}

const handleDelete = () => {
  console.log('删除评论')
}

const submitReply = () => {
  if (!replyContent.value.trim()) return
  console.log('提交回复:', replyContent.value)
  replyContent.value = ''
  showReplyInput.value = false
}
</script>
```

## API

### Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| author | 作者名 | `string` | `-` |
| avatar | 头像地址 | `string` | `-` |
| content | 评论内容 | `string` | `-` |
| datetime | 时间描述 | `string` | `-` |
| align | 对齐方式 | `'left' \| 'right' \| object` | `'left'` |

### Slots

| 插槽名 | 说明 |
|--------|------|
| author | 作者信息 |
| avatar | 头像 |
| content | 内容 |
| datetime | 时间 |
| actions | 操作按钮 |

## 相关资源

- [官方文档](https://arco.design/vue/component/comment)
