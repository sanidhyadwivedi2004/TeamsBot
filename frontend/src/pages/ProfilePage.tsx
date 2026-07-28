import React from 'react';
import { useAuth } from '../context/AuthContext';
import { UserCheck, Mail, Shield, Briefcase } from 'lucide-react';

export const ProfilePage: React.FC = () => {
  const { user } = useAuth();

  return (
    <div className="space-y-6 max-w-2xl">
      <div>
        <h1 className="text-2xl font-extrabold text-slate-900 dark:text-white tracking-tight">
          User Profile
        </h1>
        <p className="text-xs text-slate-500 dark:text-slate-400 mt-1">
          Your corporate identity and security permissions.
        </p>
      </div>

      <div className="glass-card rounded-2xl p-6 border border-slate-800 space-y-6">
        <div className="flex items-center gap-4">
          <div className="w-16 h-16 rounded-2xl bg-gradient-to-tr from-brand-600 to-indigo-600 text-white font-black text-2xl flex items-center justify-center shadow-lg shadow-brand-500/30">
            {user?.full_name?.charAt(0) || 'U'}
          </div>
          <div>
            <h2 className="text-lg font-bold text-white">{user?.full_name}</h2>
            <p className="text-xs text-slate-400">{user?.job_title || 'Chief Technology Officer'}</p>
            <span className="inline-block mt-2 px-2.5 py-0.5 rounded-full bg-emerald-500/10 text-emerald-400 font-bold text-[10px]">
              Active User Account
            </span>
          </div>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 text-xs">
          <div className="p-4 glass-card rounded-xl">
            <span className="text-slate-400 flex items-center gap-1.5 mb-1"><Mail className="w-3.5 h-3.5 text-brand-400" /> Email</span>
            <span className="font-semibold text-slate-200">{user?.email}</span>
          </div>
          <div className="p-4 glass-card rounded-xl">
            <span className="text-slate-400 flex items-center gap-1.5 mb-1"><Shield className="w-3.5 h-3.5 text-brand-400" /> Assigned Roles</span>
            <span className="font-semibold text-slate-200">
              {user?.roles?.map((r) => r.name).join(', ') || 'Administrator'}
            </span>
          </div>
        </div>
      </div>
    </div>
  );
};
