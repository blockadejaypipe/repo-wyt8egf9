<template>
  <div class="app-container">
    <Sidebar
      :active-tab="activeTab"
      @change-tab="activeTab = $event"
      @clear-chat="clearChat"
    />
    <main class="main-content">
      <ChatView v-if="activeTab === 'chat'" ref="chatView" />
      <KnowledgeView v-else-if="activeTab === 'knowledge'" />
      <AboutView v-else-if="activeTab === 'about'" />
    </main>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import Sidebar from './components/Sidebar.vue'
import ChatView from './components/ChatView.vue'
import KnowledgeView from './components/KnowledgeView.vue'
import AboutView from './components/AboutView.vue'

const activeTab = ref('chat')
const chatView = ref(null)

function clearChat() {
  if (chatView.value) {
    chatView.value.clearMessages()
  }
}
</script>

<style scoped>
.app-container {
  display: flex;
  height: 100vh;
  width: 100%;
}

.main-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  overflow: hidden;
}
</style>
