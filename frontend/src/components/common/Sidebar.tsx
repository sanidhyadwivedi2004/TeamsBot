import React from 'react';
import { NavLink } from 'react-router-dom';
import {
  LayoutDashboard,
  CheckSquare,
  Users,
  Building2,
  BarChart3,
  Bell,
  Settings,
  UserCheck,
  Zap,
  FileSpreadsheet
} from 'lucide-react';

export const Sidebar: React.FC = () => {
  const navItems = [
    { name: 'Dashboard', path: '/', icon: LayoutDashboard },
    { name: 'Tasks Workspace', path: '/tasks', icon: CheckSquare },
    { name: 'Employees', path: '/employees', icon: Users },
    { name: 'Departments', path: '/departments', icon: Building2 },
    { name: 'Analytics', path: '/analytics', icon: BarChart3 },
    { name: 'Notifications', path: '/notifications', icon: Bell },
    { name: 'Profile', path: '/profile', icon: UserCheck },
    { name: 'Settings', path: '/settings', icon: Settings },
  ];

  return (
    <aside className="w-64 glass-card border-r border-slate-200/80 dark:border-slate-800 h-screen sticky top-0 flex flex-col justify-between p-4 z-20">
      <div>
        {/* Brand Logo */}
        <div className="flex items-center gap-3 px-3 py-3 mb-6 border-b border-slate-200/60 dark:border-slate-800">
          <div className="w-9 h-9 rounded-xl bg-gradient-to-tr from-brand-600 to-indigo-500 flex items-center justify-center text-white shadow-lg shadow-brand-500/30">
            <Zap className="w-5 h-5 fill-current" />
          </div>
          <div>
            <h1 className="font-extrabold text-lg tracking-tight bg-clip-text text-transparent bg-gradient-to-r from-slate-900 via-brand-600 to-indigo-500 dark:from-white dark:via-slate-200 dark:to-brand-400">
              TaskPulse
            </h1>
            <span className="text-[10px] uppercase font-bold tracking-widest text-brand-600 dark:text-brand-400 block -mt-1">
              Enterprise SaaS
            </span>
          </div>
        </div>

        {/* Navigation Links */}
        <nav className="space-y-1">
          {navItems.map((item) => {
            const Icon = item.icon;
            return (
              <NavLink
                key={item.path}
                to={item.path}
                className={({ isActive }) =>
                  `flex items-center gap-3 px-3.5 py-2.5 rounded-xl text-sm font-medium transition-all duration-200 ${
                    isActive
                      ? 'bg-brand-600 text-white shadow-md shadow-brand-500/20 font-semibold'
                      : 'text-slate-600 dark:text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-800/60 hover:text-slate-900 dark:hover:text-white'
                  }`
                }
              >
                <Icon className="w-4 h-4" />
                {item.name}
              </NavLink>
            );
          })}
        </nav>
      </div>

      {/* Footer Upgrade Banner */}
      <div className="p-3.5 rounded-xl bg-gradient-to-r from-brand-900/40 to-slate-900/60 border border-brand-500/30 text-white">
        <div className="flex items-center gap-2 mb-1">
          <FileSpreadsheet className="w-4 h-4 text-brand-400" />
          <p className="text-xs font-semibold">Enterprise Active</p>
        </div>
        <p className="text-[11px] text-slate-300">v1.0.0 • 100k User Ready</p>
      </div>
    </aside>
  );
};
