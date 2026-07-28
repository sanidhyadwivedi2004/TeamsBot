import React from 'react';
import { Task, TaskStatus } from '../../types';
import { StatusBadge, PriorityBadge } from '../common/Badge';
import { Clock, MessageSquare, Paperclip, CheckSquare, Plus } from 'lucide-react';
import { motion } from 'framer-motion';

interface KanbanBoardProps {
  tasks: Task[];
  onTaskClick: (task: Task) => void;
  onStatusChange: (taskId: number, newStatus: TaskStatus) => void;
  onCreateClick: () => void;
}

const COLUMNS: { status: TaskStatus; title: string; color: string }[] = [
  { status: 'TODO', title: 'To Do', color: 'border-slate-500' },
  { status: 'IN_PROGRESS', title: 'In Progress', color: 'border-blue-500' },
  { status: 'IN_REVIEW', title: 'In Review', color: 'border-purple-500' },
  { status: 'DONE', title: 'Done', color: 'border-emerald-500' },
  { status: 'BLOCKED', title: 'Blocked', color: 'border-rose-500' },
];

export const KanbanBoard: React.FC<KanbanBoardProps> = ({
  tasks,
  onTaskClick,
  onStatusChange,
  onCreateClick,
}) => {
  return (
    <div className="grid grid-cols-1 md:grid-cols-5 gap-4 overflow-x-auto pb-4">
      {COLUMNS.map((col) => {
        const columnTasks = tasks.filter((t) => t.status === col.status);
        return (
          <div
            key={col.status}
            className="glass-card rounded-2xl p-4 min-w-[260px] flex flex-col justify-between"
          >
            <div>
              {/* Column Header */}
              <div className={`flex items-center justify-between pb-3 mb-3 border-b-2 ${col.color}`}>
                <div className="flex items-center gap-2">
                  <h3 className="font-semibold text-sm text-slate-800 dark:text-white">{col.title}</h3>
                  <span className="px-2 py-0.5 text-xs rounded-full bg-slate-200 dark:bg-slate-700 text-slate-700 dark:text-slate-300 font-bold">
                    {columnTasks.length}
                  </span>
                </div>
                <button
                  onClick={onCreateClick}
                  className="p-1 rounded-lg hover:bg-slate-200 dark:hover:bg-slate-700 text-slate-500"
                >
                  <Plus className="w-4 h-4" />
                </button>
              </div>

              {/* Column Task Cards */}
              <div className="space-y-3 min-h-[350px]">
                {columnTasks.map((task) => (
                  <motion.div
                    key={task.id}
                    layout
                    initial={{ opacity: 0, y: 10 }}
                    animate={{ opacity: 1, y: 0 }}
                    onClick={() => onTaskClick(task)}
                    className="p-4 rounded-xl bg-white dark:bg-slate-800/90 border border-slate-200/80 dark:border-slate-700/70 shadow-sm hover:shadow-md hover:border-brand-500/50 cursor-pointer transition-all duration-200 group"
                  >
                    <div className="flex items-center justify-between gap-2 mb-2">
                      <PriorityBadge priority={task.priority} />
                      <span className="text-[10px] text-slate-400 font-mono">#{task.id}</span>
                    </div>

                    <h4 className="font-medium text-xs text-slate-900 dark:text-white group-hover:text-brand-500 transition-colors line-clamp-2">
                      {task.title}
                    </h4>

                    {/* Progress Bar */}
                    <div className="w-full bg-slate-100 dark:bg-slate-700 h-1.5 rounded-full mt-3 overflow-hidden">
                      <div
                        className="bg-brand-500 h-full rounded-full transition-all duration-300"
                        style={{ width: `${task.progress_percentage || 0}%` }}
                      ></div>
                    </div>

                    {/* Footer Details */}
                    <div className="flex items-center justify-between mt-3 text-[11px] text-slate-500 dark:text-slate-400">
                      <div className="flex items-center gap-2">
                        {task.comments?.length > 0 && (
                          <span className="flex items-center gap-1">
                            <MessageSquare className="w-3 h-3" /> {task.comments.length}
                          </span>
                        )}
                        {task.subtasks?.length > 0 && (
                          <span className="flex items-center gap-1">
                            <CheckSquare className="w-3 h-3" /> {task.subtasks.length}
                          </span>
                        )}
                      </div>

                      {task.assignee && (
                        <div
                          className="w-6 h-6 rounded-full bg-brand-600 text-white font-bold flex items-center justify-center text-[10px]"
                          title={task.assignee.full_name}
                        >
                          {task.assignee.full_name.charAt(0)}
                        </div>
                      )}
                    </div>
                  </motion.div>
                ))}
              </div>
            </div>
          </div>
        );
      })}
    </div>
  );
};
