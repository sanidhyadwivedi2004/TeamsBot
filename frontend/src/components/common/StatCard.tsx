import React from 'react';
import { LucideIcon } from 'lucide-react';

interface StatCardProps {
  title: string;
  value: string | number;
  subtitle?: string;
  icon: LucideIcon;
  color: 'blue' | 'emerald' | 'amber' | 'purple' | 'rose';
  trend?: string;
}

export const StatCard: React.FC<StatCardProps> = ({ title, value, subtitle, icon: Icon, color, trend }) => {
  const colors = {
    blue: 'from-blue-500/20 to-indigo-500/10 text-blue-500 border-blue-500/20',
    emerald: 'from-emerald-500/20 to-teal-500/10 text-emerald-500 border-emerald-500/20',
    amber: 'from-amber-500/20 to-orange-500/10 text-amber-500 border-amber-500/20',
    purple: 'from-purple-500/20 to-violet-500/10 text-purple-500 border-purple-500/20',
    rose: 'from-rose-500/20 to-red-500/10 text-rose-500 border-rose-500/20',
  };

  return (
    <div className="glass-card rounded-2xl p-5 hover:translate-y-[-2px] transition-all duration-300">
      <div className="flex items-center justify-between">
        <div>
          <p className="text-xs font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">{title}</p>
          <h3 className="text-3xl font-bold mt-1 text-slate-900 dark:text-white tracking-tight">{value}</h3>
          {subtitle && <p className="text-xs text-slate-500 dark:text-slate-400 mt-1">{subtitle}</p>}
        </div>
        <div className={`p-3.5 rounded-xl bg-gradient-to-br border ${colors[color]}`}>
          <Icon className="w-6 h-6" />
        </div>
      </div>
      {trend && (
        <div className="mt-3 pt-3 border-t border-slate-200/60 dark:border-slate-700/50 flex items-center text-xs font-medium text-emerald-500">
          <span>{trend}</span>
        </div>
      )}
    </div>
  );
};
