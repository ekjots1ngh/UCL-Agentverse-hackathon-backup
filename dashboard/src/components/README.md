# Minimal React Components

Drop-in, reusable React components for the BranchMind dashboard.

## Installation

All components are already included in `src/components/`. Import them like this:

```jsx
import { Kpi, TaskCard, Button } from './components';
// or
import Kpi from './components/Kpi';
```

## Components

### 🔢 Kpi

Key performance indicator card with optional icon and hint.

```jsx
import Kpi from './components/Kpi';
import { Target } from 'lucide-react';

<Kpi 
  label="Tasks Done" 
  value="12 / 27" 
  hint="+3 this week"
  icon={<Target className="w-4 h-4" />}
/>
```

**Props:**
- `label` (string): Metric label
- `value` (string|number): Metric value
- `hint` (string): Optional hint text
- `icon` (ReactNode): Optional icon component

---

### 📋 TaskCard

Task/ticket card with progress, priority, and actions.

```jsx
import TaskCard from './components/TaskCard';

<TaskCard
  jiraKey="BRANCH-123"
  title="Login page"
  status="In Progress"
  percent={65}
  priority="High"
  assignee="alice"
  lastCommit={{ sha: "a1b2c3", message: "feat: add validation" }}
  onViewTrace={() => setSelectedTrace(task)}
  onApprove={() => handleApprove(task.jiraKey)}
/>
```

**Props:**
- `jiraKey` (string): Task identifier
- `title` (string): Task title
- `status` (string): To Do | In Progress | In Review | Done
- `percent` (number): Completion 0-100
- `priority` (string): High | Medium | Low
- `assignee` (string): Assignee name
- `lastCommit` (object): { sha, message }
- `onViewTrace` (function): Trace view handler
- `onApprove` (function): Approve handler (In Review only)

---

### 📊 KanbanColumn

Vertical column for Kanban board layout.

```jsx
import KanbanColumn from './components/KanbanColumn';

<KanbanColumn title="In Progress" count={5}>
  {tasks.map(task => <TaskCard key={task.jiraKey} {...task} />)}
</KanbanColumn>
```

**Props:**
- `title` (string): Column title
- `count` (number): Item count badge
- `children` (ReactNode): Task cards

---

### 🎯 TraceDrawer

Right slide-over panel for trace timeline.

```jsx
import TraceDrawer from './components/TraceDrawer';

<TraceDrawer
  open={!!selectedTrace}
  onClose={() => setSelectedTrace(null)}
  jiraKey="BRANCH-123"
  title="Login page"
  traces={[
    { step: "webhook_received", detail: "Git push detected", ts: "2025-11-01T10:10:00Z" }
  ]}
/>
```

**Props:**
- `open` (boolean): Drawer open state
- `onClose` (function): Close handler
- `jiraKey` (string): Task identifier
- `title` (string): Task title
- `traces` (array): Trace events [{ step, detail, ts }]

---

### 📝 InputPanel

Reusable input panel with action button.

```jsx
import InputPanel from './components/InputPanel';

<InputPanel
  title="GitLab Repository"
  placeholder="https://gitlab.com/org/repo"
  buttonText="Ingest"
  buttonColor="blue"
  value={gitlabUrl}
  onChange={setGitlabUrl}
  onSubmit={handleIngest}
  loading={loading}
>
  {/* Optional children - displayed below button */}
  {readmeSummary && <div>...</div>}
</InputPanel>
```

**Props:**
- `title` (string): Panel title
- `placeholder` (string): Input placeholder
- `buttonText` (string): Button label
- `buttonColor` (string): blue | purple | green | gray
- `value` (string): Input value
- `onChange` (function): Change handler
- `onSubmit` (function): Submit handler
- `loading` (boolean): Loading state
- `children` (ReactNode): Optional content below

---

### 🏷️ Badge

Small colored pill for status/priority.

```jsx
import Badge from './components/Badge';
import { Wifi } from 'lucide-react';

<Badge variant="success" icon={<Wifi className="w-3 h-3" />}>
  Connected
</Badge>
```

**Props:**
- `variant` (string): success | warning | error | info | gray
- `icon` (ReactNode): Optional icon
- `children` (ReactNode): Badge content

---

### 🔘 Button

Reusable button with variants and loading state.

```jsx
import Button from './components/Button';
import { Send } from 'lucide-react';

<Button 
  variant="primary" 
  size="md"
  loading={false}
  icon={<Send className="w-4 h-4" />}
  onClick={handleSubmit}
>
  Submit
</Button>
```

**Props:**
- `variant` (string): primary | secondary | success | danger | ghost
- `size` (string): sm | md | lg
- `loading` (boolean): Show spinner
- `disabled` (boolean): Disable button
- `icon` (ReactNode): Optional icon
- `onClick` (function): Click handler
- `className` (string): Additional classes

---

### 📈 ChartContainer

Wrapper for chart visualizations.

```jsx
import ChartContainer from './components/ChartContainer';
import { LineChart, Line } from 'recharts';

<ChartContainer title="Velocity Trend">
  <ResponsiveContainer width="100%" height={200}>
    <LineChart data={data}>
      <Line dataKey="commits" stroke="#3B82F6" />
    </LineChart>
  </ResponsiveContainer>
</ChartContainer>
```

**Props:**
- `title` (string): Chart title
- `children` (ReactNode): Chart component

---

### � VelocityChart

Line chart showing commit velocity over time.

```jsx
import VelocityChart from './components/VelocityChart';

const data = [
  { date: "2025-10-20", commits: 6 },
  { date: "2025-10-27", commits: 8 },
  { date: "2025-11-03", commits: 9 }
];

<VelocityChart data={data} />
```

**Props:**
- `data` (array): Chart data `[{date, commits}, ...]`
- `darkMode` (boolean): Optional, auto-detects if not provided

**Features:**
- Auto dark mode support
- Custom tooltips
- Smooth line animation
- Responsive sizing (200px height)

---

### 🥧 StatusPieChart

Pie chart showing task status distribution.

```jsx
import StatusPieChart from './components/StatusPieChart';

const data = [
  { name: "To Do", value: 3 },
  { name: "In Progress", value: 5 },
  { name: "In Review", value: 2 },
  { name: "Done", value: 12 }
];

<StatusPieChart data={data} />
```

**Props:**
- `data` (array): Chart data `[{name, value}, ...]`
- `darkMode` (boolean): Optional, auto-detects if not provided

**Features:**
- Color-coded by status (Gray, Blue, Yellow, Green)
- Auto dark mode support
- Custom tooltips
- Labels show count when value > 0

---

### �💡 InsightPanel

AI insights panel with gradient background.

```jsx
import InsightPanel from './components/InsightPanel';

<InsightPanel 
  insights={[
    "Sprint velocity improving by 12% this week",
    "Docs are lagging in 2 tickets moving to review"
  ]} 
/>
```

**Props:**
- `insights` (array): Array of insight strings

---

## Dark Mode Support

All components support dark mode using Tailwind's `dark:` variant. Toggle dark mode by adding/removing the `dark` class on the root element:

```jsx
document.documentElement.classList.toggle('dark', isDarkMode);
```

## Styling

Components use Tailwind CSS classes and support:
- ✅ Light/Dark themes
- ✅ Responsive design
- ✅ Hover states
- ✅ Smooth transitions
- ✅ Custom color schemes

## Usage Example

Full dashboard example with charts:

```jsx
import { 
  Kpi, 
  TaskCard, 
  KanbanColumn, 
  TraceDrawer, 
  InputPanel,
  VelocityChart,
  StatusPieChart,
  InsightPanel
} from './components';
import { Target, Users, TrendingUp } from 'lucide-react';

function Dashboard() {
  const velocityData = [
    { date: "2025-10-20", commits: 6 },
    { date: "2025-10-27", commits: 8 },
    { date: "2025-11-03", commits: 9 }
  ];

  const statusData = [
    { name: "To Do", value: 3 },
    { name: "In Progress", value: 5 },
    { name: "In Review", value: 2 },
    { name: "Done", value: 12 }
  ];

  const insights = [
    "Sprint velocity improving by 12% this week",
    "Docs are lagging in 2 tickets moving to review"
  ];

  return (
    <div className="p-6 space-y-6">
      {/* KPIs */}
      <div className="grid grid-cols-3 gap-4">
        <Kpi label="Tasks Done" value="12 / 27" icon={<Target />} />
        <Kpi label="Active Assignees" value="5" icon={<Users />} />
        <Kpi label="Velocity" value="+12%" icon={<TrendingUp />} />
      </div>

      {/* Input Panels */}
      <div className="grid grid-cols-3 gap-4">
        <InputPanel title="JIRA Sync" buttonText="Sync" {...props} />
      </div>

      {/* Charts */}
      <div className="grid grid-cols-2 gap-6">
        <VelocityChart data={velocityData} />
        <StatusPieChart data={statusData} />
      </div>

      {/* Insights */}
      <InsightPanel insights={insights} />

      {/* Kanban Board */}
      <div className="flex gap-4">
        <KanbanColumn title="To Do" count={3}>
          {tasks.map(task => <TaskCard key={task.id} {...task} />)}
        </KanbanColumn>
      </div>

      {/* Trace Drawer */}
      <TraceDrawer {...traceProps} />
    </div>
  );
}
```

## Chart Data Formats

### VelocityChart

```javascript
[
  { date: "2025-10-20", commits: 6 },
  { date: "2025-10-27", commits: 8 },
  { date: "2025-11-03", commits: 9 }
]
```

### StatusPieChart

```javascript
[
  { name: "To Do", value: 3 },
  { name: "In Progress", value: 5 },
  { name: "In Review", value: 2 },
  { name: "Done", value: 12 }
]
```

## API Integration

```jsx
import { VelocityChart, StatusPieChart } from './components';
import { useState, useEffect } from 'react';

function LiveDashboard() {
  const [metrics, setMetrics] = useState(null);

  useEffect(() => {
    async function fetchMetrics() {
      const res = await fetch('http://127.0.0.1:8000/metrics');
      const data = await res.json();
      setMetrics(data);
    }
    fetchMetrics();
    const interval = setInterval(fetchMetrics, 10000); // Refresh every 10s
    return () => clearInterval(interval);
  }, []);

  if (!metrics) return <div>Loading...</div>;

  return (
    <div className="grid grid-cols-2 gap-6">
      <VelocityChart data={metrics.timeSeries.velocity} />
      <StatusPieChart data={yourStatusData} />
    </div>
  );
}
```
