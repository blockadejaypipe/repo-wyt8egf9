<template>
  <div class="knowledge-container">
    <header class="knowledge-header">
      <h2>知识库</h2>
      <div class="tab-bar">
        <button
          :class="['tab-btn', { active: activeSection === 'university' }]"
          @click="activeSection = 'university'"
        >
          📚 大学生活
        </button>
        <button
          :class="['tab-btn', { active: activeSection === 'trading' }]"
          @click="activeSection = 'trading'"
        >
          📈 交易平台
        </button>
      </div>
    </header>

    <div class="knowledge-content">
      <!-- University Section -->
      <div v-if="activeSection === 'university'" class="section">
        <div
          v-for="(tips, category) in universityTips"
          :key="category"
          class="card"
        >
          <h3 class="card-title" @click="toggleCard(category)">
            <span>{{ getCategoryIcon(category) }} {{ category }}</span>
            <span class="toggle-icon">{{ expandedCards[category] ? '▼' : '▶' }}</span>
          </h3>
          <ul v-show="expandedCards[category]" class="tip-list">
            <li v-for="(tip, idx) in tips" :key="idx">{{ tip }}</li>
          </ul>
        </div>

        <div class="card schedule-card">
          <h3 class="card-title" @click="toggleCard('schedule')">
            <span>📅 日程模板</span>
            <span class="toggle-icon">{{ expandedCards['schedule'] ? '▼' : '▶' }}</span>
          </h3>
          <div v-show="expandedCards['schedule']" class="schedule-content">
            <div
              v-for="(schedule, name) in scheduleTemplates"
              :key="name"
              class="schedule-block"
            >
              <h4>{{ name }}</h4>
              <table class="schedule-table">
                <tr v-for="(activity, time) in schedule" :key="time">
                  <td class="time-cell">{{ time }}</td>
                  <td class="activity-cell">{{ activity }}</td>
                </tr>
              </table>
            </div>
          </div>
        </div>
      </div>

      <!-- Trading Section -->
      <div v-if="activeSection === 'trading'" class="section">
        <div class="risk-banner">
          <span class="risk-icon">⚠️</span>
          <p>投资有风险，入市需谨慎。以下信息仅供参考，不构成投资建议。</p>
        </div>

        <div
          v-for="(platforms, category) in tradingPlatforms"
          :key="category"
          class="card"
        >
          <h3 class="card-title" @click="toggleCard('trading_' + category)">
            <span>📊 {{ category }}</span>
            <span class="toggle-icon">{{ expandedCards['trading_' + category] ? '▼' : '▶' }}</span>
          </h3>
          <div v-show="expandedCards['trading_' + category]" class="platform-list">
            <div
              v-for="(info, name) in platforms"
              :key="name"
              class="platform-item"
            >
              <h4>{{ name }}</h4>
              <div v-if="typeof info === 'object'" class="platform-details">
                <p v-for="(value, key) in info" :key="key">
                  <strong>{{ key }}：</strong>{{ value }}
                </p>
              </div>
              <p v-else>{{ info }}</p>
            </div>
          </div>
        </div>

        <div
          v-for="(tips, category) in tradingBasics"
          :key="category"
          class="card"
        >
          <h3 class="card-title" @click="toggleCard('basics_' + category)">
            <span>💡 {{ category }}</span>
            <span class="toggle-icon">{{ expandedCards['basics_' + category] ? '▼' : '▶' }}</span>
          </h3>
          <ul v-show="expandedCards['basics_' + category]" class="tip-list">
            <li v-for="(tip, idx) in tips" :key="idx">{{ tip }}</li>
          </ul>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { getUniversityTips, getTradingInfo } from '../services/api.js'

const activeSection = ref('university')
const universityTips = ref({})
const scheduleTemplates = ref({})
const tradingPlatforms = ref({})
const tradingBasics = ref({})
const expandedCards = reactive({})

const categoryIcons = {
  '时间管理': '⏰',
  '学习方法': '📖',
  '考试准备': '✍️',
  '校园生活': '🏫',
  '职业规划': '💼',
}

function getCategoryIcon(category) {
  return categoryIcons[category] || '📌'
}

function toggleCard(key) {
  expandedCards[key] = !expandedCards[key]
}

onMounted(async () => {
  try {
    const uniData = await getUniversityTips()
    universityTips.value = uniData.tips
    scheduleTemplates.value = uniData.schedules

    const tradingData = await getTradingInfo()
    tradingPlatforms.value = tradingData.platforms
    tradingBasics.value = tradingData.basics
  } catch (error) {
    console.error('Failed to load knowledge base:', error)
  }

  // Expand first items by default
  const firstUniCategory = Object.keys(universityTips.value)[0]
  if (firstUniCategory) expandedCards[firstUniCategory] = true
})
</script>

<style scoped>
.knowledge-container {
  display: flex;
  flex-direction: column;
  height: 100%;
}

.knowledge-header {
  padding: 16px 24px;
  background: var(--bg-chat);
  border-bottom: 1px solid var(--border);
}

.knowledge-header h2 {
  font-size: 18px;
  font-weight: 600;
  margin-bottom: 12px;
}

.tab-bar {
  display: flex;
  gap: 8px;
}

.tab-btn {
  padding: 8px 16px;
  border: 1px solid var(--border);
  border-radius: 8px;
  background: var(--bg-main);
  cursor: pointer;
  font-size: 14px;
  transition: all 0.2s;
}

.tab-btn.active {
  background: var(--primary);
  color: var(--text-white);
  border-color: var(--primary);
}

.tab-btn:hover:not(.active) {
  background: #e2e8f0;
}

.knowledge-content {
  flex: 1;
  overflow-y: auto;
  padding: 24px;
}

.section {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.card {
  background: var(--bg-chat);
  border-radius: var(--radius);
  border: 1px solid var(--border);
  overflow: hidden;
}

.card-title {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 20px;
  cursor: pointer;
  font-size: 15px;
  font-weight: 600;
  transition: background 0.2s;
}

.card-title:hover {
  background: var(--bg-main);
}

.toggle-icon {
  font-size: 12px;
  color: var(--text-secondary);
}

.tip-list {
  padding: 0 20px 16px 44px;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.tip-list li {
  font-size: 14px;
  line-height: 1.6;
  color: var(--text-primary);
}

.risk-banner {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 14px 20px;
  background: #fef3c7;
  border: 1px solid #fcd34d;
  border-radius: var(--radius);
}

.risk-icon {
  font-size: 20px;
}

.risk-banner p {
  font-size: 14px;
  color: #92400e;
  font-weight: 500;
}

.platform-list {
  padding: 0 20px 16px;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.platform-item {
  padding: 12px 16px;
  background: var(--bg-main);
  border-radius: 8px;
}

.platform-item h4 {
  font-size: 14px;
  font-weight: 600;
  margin-bottom: 8px;
  color: var(--primary);
}

.platform-details p {
  font-size: 13px;
  margin-bottom: 4px;
  color: var(--text-primary);
}

.schedule-content {
  padding: 0 20px 16px;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.schedule-block h4 {
  font-size: 14px;
  font-weight: 600;
  margin-bottom: 8px;
  color: var(--primary);
}

.schedule-table {
  width: 100%;
  border-collapse: collapse;
}

.schedule-table tr:nth-child(even) {
  background: var(--bg-main);
}

.time-cell {
  padding: 8px 12px;
  font-size: 13px;
  font-weight: 500;
  color: var(--primary);
  white-space: nowrap;
  width: 120px;
}

.activity-cell {
  padding: 8px 12px;
  font-size: 13px;
  color: var(--text-primary);
}
</style>
