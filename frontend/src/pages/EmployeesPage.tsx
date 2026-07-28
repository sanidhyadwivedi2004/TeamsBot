import React, { useEffect, useState } from 'react';
import { User } from '../types';
import { api } from '../services/api';
import { Users, Mail, Briefcase, Shield } from 'lucide-react';

export const EmployeesPage: React.FC = () => {
  const [employees, setEmployees] = useState<User[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchEmployees();
  }, []);

  const fetchEmployees = async () => {
    try {
      const res: any = await api.get('/users?page_size=50');
      if (res.success && res.data) {
        setEmployees(res.data.items || []);
      }
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-extrabold text-slate-900 dark:text-white tracking-tight">
          Employee & Corporate Directory
        </h1>
        <p className="text-xs text-slate-500 dark:text-slate-400 mt-1">
          Manage team members, roles, and department allocations.
        </p>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
        {employees.map((emp) => (
          <div key={emp.id} className="glass-card rounded-2xl p-5 border border-slate-200/80 dark:border-slate-800 flex items-start gap-4">
            <div className="w-12 h-12 rounded-2xl bg-gradient-to-tr from-brand-600 to-indigo-600 text-white font-extrabold flex items-center justify-center text-base shadow-lg shadow-brand-500/20">
              {emp.full_name.charAt(0)}
            </div>
            <div className="flex-1 space-y-1 text-xs">
              <h3 className="font-bold text-slate-900 dark:text-white text-sm">{emp.full_name}</h3>
              <p className="text-slate-400 flex items-center gap-1">
                <Briefcase className="w-3.5 h-3.5 text-brand-400" /> {emp.job_title || 'Software Engineer'}
              </p>
              <p className="text-slate-400 flex items-center gap-1">
                <Mail className="w-3.5 h-3.5 text-slate-500" /> {emp.email}
              </p>
              <div className="pt-2 flex items-center gap-1.5">
                {emp.roles?.map((r) => (
                  <span key={r.id} className="px-2 py-0.5 rounded-full bg-brand-500/10 text-brand-400 font-semibold text-[10px]">
                    {r.name}
                  </span>
                ))}
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};
