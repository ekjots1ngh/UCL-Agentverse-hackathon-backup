# 🎤 2-Minute Judge Demo Script

## Setup (Before Judges Arrive)
```powershell
# Terminal 1: Backend
cd 'c:\Users\LENOVO\Documents\hackathons\UCL agentverse hackathon'
.venv\Scripts\python -m uvicorn backend.app:app --reload --port 8000

# Terminal 2: Frontend  
cd dashboard
npm run dev
```

Open browser: http://localhost:5175

---

## The Pitch (30 seconds)

> **"Hi! I'm [Your Name], and this is AgentVerse—a multi-agent AI system that builds software autonomously.**
> 
> **What makes us different? Our demo shows AgentVerse building itself. Every task you'll see is from its own development—from multi-agent orchestration to this very dashboard.**
> 
> **We use smart heuristics to generate AI insights in under 1 millisecond, at zero API cost. Let me show you."**

---

## The Demo (90 seconds)

### **Act 1: Visual Polish** (0:00 - 0:20)

👉 **Action:** Toggle dark mode button (top right)
> "First, you'll notice production-grade polish: dark mode, skeleton loaders, rounded cards, and consistent iconography."

👉 **Action:** Refresh page to show skeleton loaders
> "Watch the smooth loading states—these are the small touches that make users happy."

---

### **Act 2: Intelligence** (0:20 - 0:50)

👉 **Action:** Scroll to "AI Insights" panel (middle of page)
> "Here's where it gets smart. These 7 insights are generated in real-time using 10 heuristics—blocked tasks, velocity trends, review bottlenecks."

👉 **Action:** Point at insights (no need to click)
> "Notice: 'High-priority task AGV-102 at risk.' That's the code review agent—73% done, on track. Zero API calls, zero cost."

👉 **Action:** Scroll up to charts
> "Velocity chart and status distribution update automatically. This is a living dashboard."

---

### **Act 3: Storytelling** (0:50 - 1:30)

👉 **Action:** Scroll to Kanban board
> "Now the fun part: these 6 tasks are AgentVerse building itself."

👉 **Action:** Point at AGV-101 (Done column)
> "Task 1: Multi-agent orchestration—✅ done. The foundation."

👉 **Action:** Point at AGV-102 (In Progress column)
> "Task 2: Smart code review with GPT-4—73% complete, 1.8 days to finish."

👉 **Action:** Point at AGV-103 (In Review column)
> "Task 3: This dashboard—95% done, ready for you to judge right now."

👉 **Action:** Click "View Trace" on AGV-103
> "Here's the agent timeline: webhook received → code agent analyzed → JIRA updated → ready for demo."

👉 **Action:** Close trace drawer (X button)

---

### **Act 4: Technical Depth** (1:30 - 2:00)

👉 **Action:** Open new tab: http://127.0.0.1:8000/docs
> "Full FastAPI backend with 8 RESTful endpoints. Everything auto-documented."

👉 **Action:** Expand GET /metrics in Swagger UI
> "The /metrics endpoint powers the dashboard: KPIs, time series, and AI insights—all in one call."

👉 **Action:** Switch back to dashboard tab
> "Built by 4 developers in parallel using our own coordination system. Full-stack, production-ready, and it tells a story."

---

## The Close (10 seconds)

> **"That's AgentVerse: AI that builds AI. Polish, intelligence, and a meta-narrative judges won't forget. Questions?"**

---

## 🎯 Key Talking Points (If Asked)

### **"How does the AI work?"**
> "We use 10 rule-based heuristics—no LLM calls. Things like: tasks with no progress in 3+ days, high-priority items below 50% completion, review queues over 30%. It's smart, fast, and free."

### **"How long did this take?"**
> "We split the work across 4 developers using our own task coordination docs. Frontend team did dashboard + components, backend team did API + insights. Built in [X hours/days]."

### **"Why the meta-narrative?"**
> "Most demos show fake login tasks. We wanted to demonstrate our product by showing it build itself. Every task is real work we did—it's authentic and memorable."

### **"What's the tech stack?"**
> "FastAPI backend with Python 3.12, React 18 with Vite 5 for hot reload, Tailwind CSS 3 for styling, Recharts for visualizations. All Dockerized for easy deployment."

### **"Can we try the 'Ask Agent' feature?"**
> "Absolutely!" [Type: "What's blocking the sprint?"]
> "It analyzes tasks and gives contextual answers. Right now it's using our insights engine, but we can plug in any LLM."

### **"What's next for AgentVerse?"**
> "We want to add real-time collaboration, GitHub/GitLab webhooks, Slack notifications, and human-in-the-loop approval flows. This is the MVP—imagine it managing a whole team's workflow."

---

## 🚨 Common Pitfalls to Avoid

❌ **Don't** ramble about every feature
✅ **Do** focus on: Polish, Intelligence, Storytelling

❌ **Don't** apologize for missing features
✅ **Do** emphasize what works brilliantly

❌ **Don't** get lost in code details
✅ **Do** show visual results and user value

❌ **Don't** forget to breathe and smile
✅ **Do** make eye contact and tell the story

---

## 🎬 Backup Demos (If Something Breaks)

### **If Backend Crashes**
1. Show API docs offline: Open `backend/app.py` in VS Code
2. Walk through code: "Here's the insights generator—10 heuristic functions"
3. Show demo_data.py: "Here's the AgentVerse narrative"

### **If Frontend Crashes**
1. Show components folder: 13 reusable React components
2. Open LoadingSpinner.jsx: "Skeleton loaders for polish"
3. Show UX_CHECKLIST.md: "Production-ready design system"

### **If Both Crash (Worst Case)**
1. Open WOW_FACTORS.md: Comprehensive written demo
2. Walk through architecture diagrams
3. Show TEAM_SPLIT.md: "Here's how we coordinated 4 developers"

---

## ✅ Pre-Demo Checklist

- [ ] Both servers running (check terminals)
- [ ] Browser tab open at localhost:5175
- [ ] API docs tab ready: localhost:8000/docs
- [ ] Dark mode tested (toggle works)
- [ ] Trace drawer tested (opens/closes smoothly)
- [ ] Practiced script 2-3 times
- [ ] Water nearby (don't let your mouth dry out!)
- [ ] Confident smile ready 😊

---

## 🏆 Remember

**Judges are tired.** They've seen 50 projects today.

**Make them remember you:**
1. **Visual polish** - Looks finished, not rushed
2. **Smart intelligence** - Works without API costs
3. **Compelling story** - AgentVerse building itself

**You've got this! Go win! 🚀**
