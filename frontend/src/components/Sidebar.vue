<template>
  <aside class="sidebar">
    <div class="sidebar-header">
      <div class="logo">
        <span class="logo-icon">🎓</span>
        <span class="logo-text">Campus AI</span>
      </div>
    </div>

    <nav class="sidebar-nav">
      <button
        v-for="item in navItems"
        :key="item.id"
        :class="['nav-item', { active: activeTab === item.id }]"
        @click="$emit('change-tab', item.id)"
      >
        <span class="nav-icon">{{ item.icon }}</span>
        <span class="nav-label">{{ item.label }}</span>
      </button>
    </nav>

    <div class="sidebar-footer">
      <button class="nav-item clear-btn" @click="$emit('clear-chat')">
        <span class="nav-icon">🗑️</span>
        <span class="nav-label">清除对话</span>
      </button>
    </div>
  </aside>
</template>

<script setup>
defineProps({
  activeTab: {
    type: String,
    default: 'chat',
  },
})

defineEmits(['change-tab', 'clear-chat'])

const navItems = [
  { id: 'chat', icon: '💬', label: '智能对话' },
  { id: 'knowledge', icon: '📚', label: '知识库' },
  { id: 'about', icon: 'ℹ️', label: '关于' },
]
</script>

<style scoped>
.sidebar {
  width: 220px;
  background: var(--bg-sidebar);
  display: flex;
  flex-direction: column;
  padding: 16px 12px;
  gap: 8px;
}

.sidebar-header {
  padding: 8px 12px 20px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
  margin-bottom: 8px;
}

.logo {
  display: flex;
  align-items: center;
  gap: 10px;
}

.logo-icon {
  font-size: 24px;
}

.logo-text {
  font-size: 18px;
  font-weight: 700;
  color: var(--text-white);
}

.sidebar-nav {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.nav-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 16px;
  border: none;
  background: transparent;
  color: rgba(255, 255, 255, 0.7);
  border-radius: 8px;
  cursor: pointer;
  font-size: 14px;
  transition: all 0.2s ease;
  text-align: left;
  width: 100%;
}

.nav-item:hover {
  background: rgba(255, 255, 255, 0.1);
  color: var(--text-white);
}

.nav-item.active {
  background: var(--primary);
  color: var(--text-white);
}

.nav-icon {
  font-size: 18px;
  width: 24px;
  text-align: center;
}

.nav-label {
  font-weight: 500;
}

.sidebar-footer {
  border-top: 1px solid rgba(255, 255, 255, 0.1);
  padding-top: 12px;
}

.clear-btn:hover {
  background: rgba(239, 68, 68, 0.2);
  color: #fca5a5;
}
</style>
