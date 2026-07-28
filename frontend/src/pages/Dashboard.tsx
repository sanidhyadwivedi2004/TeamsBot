import React, { useEffect, useState } from 'react';
import { StatCard } from '../components/common/StatCard';
import { DashboardStats } from '../types';
import { api } from '../services/api';
import {
  CheckSquare,
  Clock,
  AlertTriangle,
  Users,
  TrendingUp,
  Award,
  Layers
} from 'lucide-react';
import {
  AreaChart,
  Area,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell
} from 'recharts';

const COLORS = ['#3B82F6', '#8B5CF6', '#10B981', '#F59E0B', '#EF4444'];

export const Dashboard: React.FC = () => {
  const [stats, setStats] = useState<DashboardStats | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchDashboardStats();
  }, []);

  const fetchDashboardStats = async () => {
    try {
      const res: any = await api.get('/analytics/dashboard');
      if (res.success) {
        setStats(res.data);
      }
    } catch (e) {
      console.error('Failed to fetch analytics:', e);
    } finally {
      setLoading(false);
    }
  };

  if (loading || !stats) {
    return (
      <div className="p-8 text-center text-slate-400 animate-pulse">
        Loading Executive Analytics Dashboard...
      </div>
    );
  }

  return (
    <div className="space-y-6">
      {/* Top Banner */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-extrabold text-slate-900 dark:text-white tracking-tight">
            Executive Analytics Dashboard
          </h1>
          <p className="text-xs text-slate-500 dark:text-slate-400 mt-1">
            Real-time insights across tasks, workload distribution, and team productivity.
          </p>
        </div>
        <div className="flex items-center gap-2 px-3 py-1.5 rounded-xl bg-brand-500/10 border border-brand-500/30 text-brand-400 text-xs font-semibold">
          <TrendingUp className="w-4 h-4" /> Live Sync Active
        </div>
      </div>

      {/* KPI Stat Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <StatCard
          title="Total Tasks"
          value={stats.total_tasks}
          icon={CheckSquare}
          color="blue"
          trend="+12% from last week"
        />
        <StatCard
          title="Completion Rate"
          value={`${stats.completion_rate}%`}
          subtitle={`${stats.completed_tasks} completed`}
          icon={Award}
          color="emerald"
        />
        <StatCard
          title="In Progress"
          value={stats.in_progress_tasks}
          icon={Clock}
          color="purple"
        />
        <StatCard
          title="Overdue Risk"
          value={stats.overdue_tasks}
          subtitle="Action required"
          icon={AlertTriangle}
          color="rose"
        />
      </div>

      {/* Charts Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Trend Area Chart */}
        <div className="lg:col-span-2 glass-card rounded-2xl p-6 border border-slate-200/80 dark:border-slate-800">
          <h3 className="text-sm font-bold text-slate-900 dark:text-white mb-4">7-Day Task Completion Trend</h3>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={stats.recent_trend}>
                <defs>
                  <linearGradient id="completedGrad" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#10B981" stopOpacity={0.4} />
                    <stop offset="95%" stopColor="#10B981" stopOpacity={0} />
                  </linearGradient>
                  <linearGradient id="createdGrad" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#3B82F6" stopOpacity={0.4} />
                    <stop offset="95%" stopColor="#3B82F6" stopOpacity={0} />
                  </linearGradient>
                </defs>
                <XAxis dataKey="date" stroke="#64748b" fontSize={11} />
                <YAxis stroke="#64748b" fontSize={11} />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: 'none', borderRadius: '12px' }} />
                <Area type="monotone" dataKey="completed" stroke="#10B981" fillOpacity={1} fill="url(#completedGrad)" strokeWidth={2} />
                <Area type="monotone" dataKey="created" stroke="#3B82F6" fillOpacity={1} fill="url(#createdGrad)" strokeWidth={2} />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Status Distribution Pie Chart */}
        <div className="glass-card rounded-2xl p-6 border border-slate-200/80 dark:border-slate-800 flex flex-col justify-between">
          <h3 className="text-sm font-bold text-slate-900 dark:text-white mb-2">Status Breakdown</h3>
          <div className="h-48">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={stats.status_distribution}
                  dataKey="count"
                  nameKey="status"
                  cx="50%"
                  cy="50%"
                  innerRadius={50}
                  outerRadius={75}
                  paddingAngle={5}
                >
                  {stats.status_distribution.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                  ))}
                </Pie>
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: 'none', borderRadius: '12px' }} />
              </PieChart>
            </ResponsiveContainer>
          </div>
          <div className="space-y-1 mt-2">
            {stats.status_distribution.map((st, i) => (
              <div key={st.status} className="flex items-center justify-between text-xs">
                <div className="flex items-center gap-2">
                  <span className="w-2.5 h-2.5 rounded-full" style={{ backgroundColor: COLORS[i % COLORS.length] }}></span>
                  <span className="text-slate-400">{st.status}</span>
                </div>
                <span className="font-semibold text-slate-200">{st.count}</span>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Team Workload & Department Productivity */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Department Productivity Bar Chart */}
        <div className="glass-card rounded-2xl p-6 border border-slate-200/80 dark:border-slate-800">
          <h3 className="text-sm font-bold text-slate-900 dark:text-white mb-4">Department Productivity (%)</h3>
          <div className="h-56">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={stats.department_productivity}>
                <XAxis dataKey="department_name" stroke="#64748b" fontSize={11} />
                <YAxis stroke="#64748b" fontSize={11} domain={[0, 100]} />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: 'none', borderRadius: '12px' }} />
                <Bar dataKey="completion_rate" fill="#3B82F6" radius={[6, 6, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Employee Workload Roster */}
        <div className="glass-card rounded-2xl p-6 border border-slate-200/80 dark:border-slate-800">
          <h3 className="text-sm font-bold text-slate-900 dark:text-white mb-4">Employee Workload Index</h3>
          <div className="space-y-3 max-h-56 overflow-y-auto pr-1">
            {stats.team_workload.map((emp) => (
              <div key={emp.employee_id} className="p-3 glass-card rounded-xl text-xs flex items-center justify-between">
                <div className="flex items-center gap-3">
                  <div className="w-7 h-7 rounded-full bg-brand-600 text-white font-bold flex items-center justify-center">
                    {emp.employee_name.charAt(0)}
                  </div>
                  <div>
                    <p className="font-semibold text-slate-200">{emp.employee_name}</p>
                    <p className="text-[10px] text-slate-400">{emp.assigned_tasks_count} assigned / {emp.completed_tasks_count} completed</p>
                  </div>
                </div>
                <div className="text-right">
                  <span className="font-bold text-brand-400">{emp.workload_percentage}%</span>
                  <div className="w-20 bg-slate-700 h-1.5 rounded-full mt-1 overflow-hidden">
                    <div className="bg-brand-500 h-full rounded-full" style={{ width: `${emp.workload_percentage}%` }}></div>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};
