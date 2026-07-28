import React from 'react';
import { useTheme } from '../context/ThemeContext';
import { Settings, Moon, Sun, Shield, Bell } from 'lucide-react';

export const SettingsPage: React.FC = () => {
  const { theme, toggleTheme } = useTheme();

  return (
    <div className="space-y-6 max-w-2xl">
      <div>
        <h1 className="text-2xl font-extrabold text-slate-900 dark:text-white tracking-tight">
          System & Platform Settings
        </h1>
        <p className="text-xs text-slate-500 dark:text-slate-400 mt-1">
          Customize UI preferences, security parameters, and notification alerts.
        </p>
      </div>

      <div className="glass-card rounded-2xl p-6 border border-slate-800 space-y-4 text-xs">
        <div className="flex items-center justify-between p-4 glass-card rounded-xl">
          <div>
            <h3 className="font-bold text-white text-sm">Appearance Mode</h3>
            <p className="text-slate-400">Switch between dark mode and light mode themes</p>
          </div>
          <button
            onClick={toggleTheme}
            className="px-4 py-2 bg-slate-800 hover:bg-slate-700 text-brand-400 font-semibold rounded-xl flex items-center gap-2"
          >
            {theme === 'dark' ? <Sun className="w-4 h-4 text-amber-400" /> : <Moon className="w-4 h-4" />}
            {theme === 'dark' ? 'Light Theme' : 'Dark Theme'}
          </button>
        </div>

        <div className="flex items-center justify-between p-4 glass-card rounded-xl">
          <div>
            <h3 className="font-bold text-white text-sm">Security & Rate Limiting</h3>
            <p className="text-slate-400">JWT Token Expiry (24h) & Rate Limiter (120 req/min)</p>
          </div>
          <span className="px-3 py-1 bg-emerald-500/10 text-emerald-400 font-semibold rounded-lg">Enabled</span>
        </div>
      </div>
    </div>
  );
};
