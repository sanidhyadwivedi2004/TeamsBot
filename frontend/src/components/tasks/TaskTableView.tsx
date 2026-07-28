import React from 'react';
import { Task } from '../../types';
import { StatusBadge, PriorityBadge } from '../common/Badge';
import { Calendar, User, Clock } from 'lucide-react';

interface TaskTableViewProps {
  tasks: Task[];
  onTaskClick: (task: Task) => void;
}

export const TaskTableView: React.FC<TaskTableViewProps> = ({ tasks, onTaskClick }) => {
  return (
    <div className="glass-card rounded-2xl overflow-hidden border border-slate-200/80 dark:border-slate-800">
      <div className="overflow-x-auto">
        <table className="w-full text-left border-collapse">
          <thead>
            <tr className="border-b border-slate-200 dark:border-slate-800 bg-slate-100/50 dark:bg-slate-800/50 text-[11px] font-semibold text-slate-500 uppercase tracking-wider">
              <th className="p-4">ID</th>
              <th className="p-4">Title</th>
              <th className="p-4">Status</th>
              <th className="p-4">Priority</th>
              <th className="p-4">Assignee</th>
              <th className="p-4">Due Date</th>
              <th className="p-4">Progress</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-200/60 dark:divide-slate-800 text-xs">
            {tasks.map((task) => (
              <tr
                key={task.id}
                onClick={() => onTaskClick(task)}
                className="hover:bg-brand-500/5 cursor-pointer transition-colors duration-150"
              >
                <td className="p-4 font-mono text-slate-400 font-semibold">#{task.id}</td>
                <td className="p-4 font-medium text-slate-900 dark:text-white max-w-xs truncate">
                  {task.title}
                </td>
                <td className="p-4">
                  <StatusBadge status={task.status} />
                </td>
                <td className="p-4">
                  <PriorityBadge priority={task.priority} />
                </td>
                <td className="p-4">
                  {task.assignee ? (
                    <div className="flex items-center gap-2">
                      <div className="w-5 h-5 rounded-full bg-brand-600 text-white font-bold flex items-center justify-center text-[10px]">
                        {task.assignee.full_name.charAt(0)}
                      </div>
                      <span className="text-slate-700 dark:text-slate-300">{task.assignee.full_name}</span>
                    </div>
                  ) : (
                    <span className="text-slate-400 italic">Unassigned</span>
                  )}
                </td>
                <td className="p-4 text-slate-500">
                  {task.due_date ? new Date(task.due_date).toLocaleDateString() : '-'}
                </td>
                <td className="p-4">
                  <div className="flex items-center gap-2 w-24">
                    <div className="w-full bg-slate-200 dark:bg-slate-700 h-1.5 rounded-full overflow-hidden">
                      <div
                        className="bg-brand-500 h-full rounded-full"
                        style={{ width: `${task.progress_percentage || 0}%` }}
                      ></div>
                    </div>
                    <span className="text-[10px] font-mono">{task.progress_percentage || 0}%</span>
                  </div>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};
