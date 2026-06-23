<template>
  <div class="about-container">
    <div class="about-content">
      <div class="about-header">
        <div class="app-icon">🎓</div>
        <h1>Campus AI Agent</h1>
        <p class="version">v1.0.0</p>
        <p class="subtitle">大学生智能助手</p>
      </div>

      <div class="about-section">
        <h3>功能介绍</h3>
        <div class="feature-grid">
          <div class="feature-card">
            <span class="feature-icon">📚</span>
            <h4>学习生活</h4>
            <p>时间管理、学习方法、考试技巧、校园生活建议</p>
          </div>
          <div class="feature-card">
            <span class="feature-icon">📈</span>
            <h4>交易咨询</h4>
            <p>平台介绍、入门知识、风险提示、理财规划</p>
          </div>
          <div class="feature-card">
            <span class="feature-icon">🤖</span>
            <h4>智能对话</h4>
            <p>内置知识库 + 可选AI增强，随时解答你的疑问</p>
          </div>
          <div class="feature-card">
            <span class="feature-icon">📅</span>
            <h4>日程模板</h4>
            <p>提供科学的作息和学习计划模板参考</p>
          </div>
        </div>
      </div>

      <div class="about-section">
        <h3>配置说明</h3>
        <div class="config-info">
          <p>本应用支持两种运行模式：</p>
          <ul>
            <li><strong>本地模式：</strong>使用内置知识库回答问题，无需网络</li>
            <li><strong>AI增强模式：</strong>配置OpenAI API Key后，获得更智能的对话体验</li>
          </ul>
          <div class="config-hint">
            <p>💡 在应用根目录创建 <code>.env</code> 文件：</p>
            <pre>OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-3.5-turbo
OPENAI_BASE_URL=https://api.openai.com/v1</pre>
          </div>
        </div>
      </div>

      <div class="about-section">
        <h3>技术栈</h3>
        <div class="tech-stack">
          <span class="tech-badge">Python</span>
          <span class="tech-badge">Flask</span>
          <span class="tech-badge">Vue 3</span>
          <span class="tech-badge">Vite</span>
          <span class="tech-badge">pywebview</span>
          <span class="tech-badge">OpenAI</span>
          <span class="tech-badge">PyInstaller</span>
        </div>
      </div>

      <div class="about-footer">
        <p>MIT License &copy; 2024</p>
      </div>
    </div>
  </div>
</template>

<script setup>
</script>

<style scoped>
.about-container {
  flex: 1;
  overflow-y: auto;
  padding: 32px;
  background: var(--bg-main);
}

.about-content {
  max-width: 700px;
  margin: 0 auto;
}

.about-header {
  text-align: center;
  margin-bottom: 40px;
}

.app-icon {
  font-size: 64px;
  margin-bottom: 12px;
}

.about-header h1 {
  font-size: 28px;
  font-weight: 700;
  color: var(--text-primary);
}

.version {
  color: var(--text-secondary);
  font-size: 14px;
  margin-top: 4px;
}

.subtitle {
  color: var(--primary);
  font-size: 16px;
  font-weight: 500;
  margin-top: 8px;
}

.about-section {
  margin-bottom: 32px;
}

.about-section h3 {
  font-size: 18px;
  font-weight: 600;
  margin-bottom: 16px;
  color: var(--text-primary);
}

.feature-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 16px;
}

.feature-card {
  background: var(--bg-chat);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 20px;
  text-align: center;
}

.feature-icon {
  font-size: 32px;
  display: block;
  margin-bottom: 8px;
}

.feature-card h4 {
  font-size: 15px;
  font-weight: 600;
  margin-bottom: 6px;
}

.feature-card p {
  font-size: 13px;
  color: var(--text-secondary);
  line-height: 1.5;
}

.config-info {
  background: var(--bg-chat);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 20px;
}

.config-info p {
  font-size: 14px;
  margin-bottom: 12px;
}

.config-info ul {
  padding-left: 20px;
  margin-bottom: 16px;
}

.config-info li {
  font-size: 14px;
  margin-bottom: 8px;
  line-height: 1.5;
}

.config-hint {
  background: var(--bg-main);
  border-radius: 8px;
  padding: 16px;
}

.config-hint code {
  background: rgba(79, 70, 229, 0.1);
  padding: 2px 6px;
  border-radius: 4px;
  font-size: 13px;
  color: var(--primary);
}

.config-hint pre {
  background: #1e293b;
  color: #e2e8f0;
  padding: 12px 16px;
  border-radius: 8px;
  font-size: 13px;
  margin-top: 8px;
  overflow-x: auto;
}

.tech-stack {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.tech-badge {
  padding: 6px 14px;
  background: rgba(79, 70, 229, 0.1);
  color: var(--primary);
  border-radius: 20px;
  font-size: 13px;
  font-weight: 500;
}

.about-footer {
  text-align: center;
  padding-top: 24px;
  border-top: 1px solid var(--border);
  color: var(--text-secondary);
  font-size: 13px;
}
</style>
