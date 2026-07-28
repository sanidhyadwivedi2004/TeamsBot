import React, { useEffect, useState } from 'react';
import { Department } from '../types';
import { api } from '../services/api';
import { Building2, Users, Code, FolderKanban } from 'lucide-react';

export const DepartmentsPage: React.FC = () => {
  const [departments, setDepartments] = useState<Department[]>([]);

  useEffect(() => {
    fetchDepartments();
  }, []);

  const fetchDepartments = async () => {
    try {
      const res: any = await api.get('/departments');
      if (res.success) {
        setDepartments(res.data || []);
      }
    } catch (e) {
      console.error(e);
    }
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-extrabold text-slate-900 dark:text-white tracking-tight">
          Department Hierarchy
        </h1>
        <p className="text-xs text-slate-500 dark:text-slate-400 mt-1">
          Corporate organization structure and team distribution.
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {departments.map((dept) => (
          <div key={dept.id} className="glass-card rounded-2xl p-6 border border-slate-200/80 dark:border-slate-800 space-y-3">
            <div className="flex items-center justify-between">
              <div className="p-3 rounded-xl bg-brand-500/10 text-brand-400 border border-brand-500/20">
                <Building2 className="w-6 h-6" />
              </div>
              <span className="font-mono text-xs text-brand-400 font-bold px-2 py-1 bg-brand-500/10 rounded-lg">
                {dept.code}
              </span>
            </div>
            <h3 className="font-bold text-base text-slate-900 dark:text-white">{dept.name}</h3>
            <p className="text-xs text-slate-400 leading-relaxed">
              {dept.description || 'Department responsible for enterprise operations and engineering.'}
            </p>
            <div className="pt-3 border-t border-slate-800 flex items-center justify-between text-xs text-slate-400 font-semibold">
              <span className="flex items-center gap-1.5"><Users className="w-4 h-4 text-brand-400" /> {dept.member_count} Members</span>
              <span>Active Dept</span>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};
