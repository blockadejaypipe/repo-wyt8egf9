<template>
  <div class="chat-container">
    <header class="chat-header">
      <h2>智能对话</h2>
      <span class="ai-badge" :class="{ online: aiMode !== 'offline' }">
        {{ aiMode === 'openai' ? 'AI 在线' : '本地知识库' }}
      </span>
    </header>

    <div class="messages-container" ref="messagesContainer">
      <div v-if="messages.length === 0" class="welcome-screen">
        <div class="welcome-icon">🤖</div>
        <h3>欢迎使用 Campus AI Agent</h3>
        <p>我是你的大学生活智能助手，可以帮你解答关于学习生活和交易平台的问题。</p>
        <div class="quick-actions">
          <button
            v-for="action in quickActions"
            :key="action"
            class="quick-action-btn"
            @click="sendQuickMessage(action)"
          >
            {{ action }}
          </button>
        </div>
      </div>

      <div
        v-for="(msg, index) in messages"
        :key="index"
        :class="['message', msg.role]"
      >
        <div class="message-avatar">
          {{ msg.role === 'user' ? '👤' : '🤖' }}
        </div>
        <div class="message-content" v-html="formatMessage(msg.content)"></div>
      </div>

      <div v-if="isLoading" class="message assistant">
        <div class="message-avatar">🤖</div>
        <div class="message-content loading">
          <span class="dot"></span>
          <span class="dot"></span>
          <span class="dot"></span>
        </div>
      </div>
    </div>

    <div class="input-container">
      <div class="input-wrapper">
        <textarea
          v-model="inputMessage"
          @keydown.enter.exact="handleSend"
          placeholder="输入你的问题...（Enter发送，Shift+Enter换行）"
          rows="1"
          ref="inputRef"
        ></textarea>
        <button
          class="send-btn"
          @click="handleSend"
          :disabled="!inputMessage.trim() || isLoading"
        >
          <span>发送</span>
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, nextTick, onMounted } from 'vue'
import { marked } from 'marked'
import { sendMessage, clearHistory } from '../services/api.js'

const messages = ref([])
const inputMessage = ref('')
const isLoading = ref(false)
const aiMode = ref('knowledge_base')
const messagesContainer = ref(null)
const inputRef = ref(null)

const quickActions = [
  '如何管理大学时间？',
  '有什么好的学习方法？',
  '推荐什么交易平台？',
  '给我一份日程安排模板',
  '投资新手应该注意什么？',
]

onMounted(() => {
  if (inputRef.value) {
    inputRef.value.focus()
  }
})

function formatMessage(content) {
  return marked.parse(content || '', { breaks: true })
}

async function handleSend(event) {
  if (event && event.shiftKey) return
  if (event) event.preventDefault()

  const message = inputMessage.value.trim()
  if (!message || isLoading.value) return

  messages.value.push({ role: 'user', content: message })
  inputMessage.value = ''
  isLoading.value = true
  await scrollToBottom()

  try {
    const data = await sendMessage(message)
    messages.value.push({ role: 'assistant', content: data.response })
    aiMode.value = data.ai_mode || 'knowledge_base'
  } catch (error) {
    messages.value.push({
      role: 'assistant',
      content: '抱歉，服务暂时不可用，请稍后再试。',
    })
  } finally {
    isLoading.value = false
    await scrollToBottom()
  }
}

function sendQuickMessage(message) {
  inputMessage.value = message
  handleSend()
}

async function scrollToBottom() {
  await nextTick()
  if (messagesContainer.value) {
    messagesContainer.value.scrollTop = messagesContainer.value.scrollHeight
  }
}

function clearMessages() {
  messages.value = []
  clearHistory().catch(() => {})
}

defineExpose({ clearMessages })
</script>

<style scoped>
.chat-container {
  display: flex;
  flex-direction: column;
  height: 100%;
  background: var(--bg-main);
}

.chat-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 16px 24px;
  background: var(--bg-chat);
  border-bottom: 1px solid var(--border);
}

.chat-header h2 {
  font-size: 18px;
  font-weight: 600;
}

.ai-badge {
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 12px;
  background: #fef3c7;
  color: #92400e;
}

.ai-badge.online {
  background: #d1fae5;
  color: #065f46;
}

.messages-container {
  flex: 1;
  overflow-y: auto;
  padding: 24px;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.welcome-screen {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  flex: 1;
  text-align: center;
  gap: 16px;
  padding: 40px;
}

.welcome-icon {
  font-size: 64px;
}

.welcome-screen h3 {
  font-size: 22px;
  color: var(--text-primary);
}

.welcome-screen p {
  color: var(--text-secondary);
  max-width: 400px;
  line-height: 1.6;
}

.quick-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  justify-content: center;
  margin-top: 16px;
}

.quick-action-btn {
  padding: 8px 16px;
  border: 1px solid var(--border);
  border-radius: 20px;
  background: var(--bg-chat);
  color: var(--text-primary);
  cursor: pointer;
  font-size: 13px;
  transition: all 0.2s;
}

.quick-action-btn:hover {
  background: var(--primary);
  color: var(--text-white);
  border-color: var(--primary);
}

.message {
  display: flex;
  gap: 12px;
  max-width: 80%;
  animation: fadeIn 0.3s ease;
}

.message.user {
  align-self: flex-end;
  flex-direction: row-reverse;
}

.message-avatar {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
  flex-shrink: 0;
  background: #f1f5f9;
}

.message.user .message-avatar {
  background: var(--primary);
}

.message-content {
  padding: 12px 16px;
  border-radius: var(--radius);
  line-height: 1.6;
  font-size: 14px;
}

.message.assistant .message-content {
  background: var(--bg-message-bot);
  color: var(--text-primary);
  border-bottom-left-radius: 4px;
}

.message.user .message-content {
  background: var(--bg-message-user);
  color: var(--text-white);
  border-bottom-right-radius: 4px;
}

.message-content :deep(p) {
  margin-bottom: 8px;
}

.message-content :deep(p:last-child) {
  margin-bottom: 0;
}

.message-content :deep(ul),
.message-content :deep(ol) {
  padding-left: 20px;
  margin-bottom: 8px;
}

.message-content :deep(li) {
  margin-bottom: 4px;
}

.message-content :deep(strong) {
  font-weight: 600;
}

.message-content :deep(code) {
  background: rgba(0, 0, 0, 0.06);
  padding: 2px 6px;
  border-radius: 4px;
  font-size: 13px;
}

.message-content.loading {
  display: flex;
  gap: 4px;
  padding: 16px 20px;
}

.dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--text-secondary);
  animation: bounce 1.4s infinite ease-in-out;
}

.dot:nth-child(1) { animation-delay: 0s; }
.dot:nth-child(2) { animation-delay: 0.2s; }
.dot:nth-child(3) { animation-delay: 0.4s; }

@keyframes bounce {
  0%, 80%, 100% { transform: scale(0.6); opacity: 0.4; }
  40% { transform: scale(1); opacity: 1; }
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

.input-container {
  padding: 16px 24px;
  background: var(--bg-chat);
  border-top: 1px solid var(--border);
}

.input-wrapper {
  display: flex;
  gap: 12px;
  align-items: flex-end;
  background: var(--bg-main);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 8px 12px;
  transition: border-color 0.2s;
}

.input-wrapper:focus-within {
  border-color: var(--primary);
}

.input-wrapper textarea {
  flex: 1;
  border: none;
  outline: none;
  background: transparent;
  font-size: 14px;
  line-height: 1.5;
  resize: none;
  min-height: 24px;
  max-height: 120px;
  font-family: inherit;
  color: var(--text-primary);
}

.send-btn {
  padding: 8px 20px;
  background: var(--primary);
  color: var(--text-white);
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  transition: all 0.2s;
  white-space: nowrap;
}

.send-btn:hover:not(:disabled) {
  background: var(--primary-dark);
}

.send-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}
</style>
