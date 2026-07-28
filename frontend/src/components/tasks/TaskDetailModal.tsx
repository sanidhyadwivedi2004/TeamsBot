import React, { useState } from 'react';
import { Task, TaskStatus, TaskPriority } from '../../types';
import { StatusBadge, PriorityBadge } from '../common/Badge';
import { X, Clock, MessageSquare, CheckSquare, Plus, Send, Play } from 'lucide-react';
import { api } from '../../services/api';

interface TaskDetailModalProps {
  task: Task | null;
  onClose: () => void;
  onUpdate: () => void;
}

export const TaskDetailModal: React.FC<TaskDetailModalProps> = ({ task, onClose, onUpdate }) => {
  if (!task) return null;

  const [commentText, setCommentText] = useState('');
  const [subtaskTitle, setSubtaskTitle] = useState('');
  const [hoursLogged, setHoursLogged] = useState(1);
  const [activeTab, setActiveTab] = useState<'details' | 'subtasks' | 'comments' | 'time'>('details');

  const handleStatusChange = async (newStatus: TaskStatus) => {
    try {
      await api.put(`/tasks/${task.id}`, { status: newStatus });
      onUpdate();
    } catch (e) {
      console.error(e);
    }
  };

  const handleAddComment = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!commentText.trim()) return;
    try {
      await api.post(`/tasks/${task.id}/comments`, { content: commentText });
      setCommentText('');
      onUpdate();
    } catch (e) {
      console.error(e);
    }
  };

  const handleAddSubtask = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!subtaskTitle.trim()) return;
    try {
      await api.post(`/tasks/${task.id}/subtasks`, { title: subtaskTitle, is_completed: false });
      setSubtaskTitle('');
      onUpdate();
    } catch (e) {
      console.error(e);
    }
  };

  const handleLogTime = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      await api.post(`/tasks/${task.id}/time-entries`, { hours_logged: Number(hoursLogged), description: 'Logged via detail panel' });
      onUpdate();
    } catch (e) {
      console.error(e);
    }
  };

  return (
    <div className="fixed inset-0 z-50 bg-black/60 backdrop-blur-sm flex items-center justify-center p-4">
      <div className="glass-card rounded-2xl w-full max-w-3xl max-h-[90vh] flex flex-col overflow-hidden shadow-2xl border border-slate-700/50 animate-in fade-in zoom-in-95 duration-200">
        {/* Header */}
        <div className="p-6 border-b border-slate-200 dark:border-slate-800 flex items-center justify-between">
          <div className="flex items-center gap-3">
            <span className="font-mono text-xs text-slate-400 font-bold">#{task.id}</span>
            <StatusBadge status={task.status} />
            <PriorityBadge priority={task.priority} />
          </div>
          <button onClick={onClose} className="p-2 rounded-xl text-slate-400 hover:bg-slate-800">
            <X className="w-5 h-5" />
          </button>
        </div>

        {/* Content Body */}
        <div className="p-6 overflow-y-auto space-y-6 flex-1">
          <div>
            <h2 className="text-xl font-bold text-slate-900 dark:text-white">{task.title}</h2>
            <p className="text-xs text-slate-500 dark:text-slate-400 mt-2 leading-relaxed whitespace-pre-wrap">
              {task.description || 'No description provided.'}
            </p>
          </div>

          {/* Quick Actions / Status Switcher */}
          <div className="flex items-center gap-2 pt-2 border-t border-slate-200 dark:border-slate-800">
            <span className="text-xs font-semibold text-slate-400">Change Status:</span>
            {(['TODO', 'IN_PROGRESS', 'IN_REVIEW', 'DONE'] as TaskStatus[]).map((st) => (
              <button
                key={st}
                onClick={() => handleStatusChange(st)}
                className={`px-3 py-1 rounded-lg text-xs font-medium transition-colors ${
                  task.status === st
                    ? 'bg-brand-600 text-white'
                    : 'bg-slate-100 dark:bg-slate-800 text-slate-400 hover:text-white'
                }`}
              >
                {st.replace('_', ' ')}
              </button>
            ))}
          </div>

          {/* Navigation Tabs */}
          <div className="flex items-center gap-4 border-b border-slate-200 dark:border-slate-800">
            {[
              { id: 'details', label: 'Details' },
              { id: 'subtasks', label: `Subtasks (${task.subtasks?.length || 0})` },
              { id: 'comments', label: `Comments (${task.comments?.length || 0})` },
              { id: 'time', label: 'Time Tracking' },
            ].map((tab) => (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id as any)}
                className={`pb-3 text-xs font-semibold transition-colors border-b-2 ${
                  activeTab === tab.id
                    ? 'border-brand-500 text-brand-500'
                    : 'border-transparent text-slate-400 hover:text-slate-200'
                }`}
              >
                {tab.label}
              </button>
            ))}
          </div>

          {/* Tab 1: Details */}
          {activeTab === 'details' && (
            <div className="grid grid-cols-2 gap-4 text-xs">
              <div className="glass-card p-4 rounded-xl">
                <span className="text-slate-400 block mb-1">Assignee</span>
                <span className="font-semibold text-slate-200">{task.assignee?.full_name || 'Unassigned'}</span>
              </div>
              <div className="glass-card p-4 rounded-xl">
                <span className="text-slate-400 block mb-1">Estimated vs Actual Hours</span>
                <span className="font-semibold text-slate-200">{task.estimated_hours}h est. / {task.actual_hours}h logged</span>
              </div>
            </div>
          )}

          {/* Tab 2: Subtasks */}
          {activeTab === 'subtasks' && (
            <div className="space-y-4">
              <form onSubmit={handleAddSubtask} className="flex gap-2">
                <input
                  type="text"
                  placeholder="Add a new subtask..."
                  value={subtaskTitle}
                  onChange={(e) => setSubtaskTitle(e.target.value)}
                  className="flex-1 glass-input px-3 py-2 rounded-xl text-xs"
                />
                <button type="submit" className="px-4 py-2 bg-brand-600 text-white rounded-xl text-xs font-semibold">
                  Add
                </button>
              </form>
              <div className="space-y-2">
                {task.subtasks?.map((st) => (
                  <div key={st.id} className="flex items-center gap-2 p-3 glass-card rounded-xl text-xs">
                    <CheckSquare className={`w-4 h-4 ${st.is_completed ? 'text-emerald-400' : 'text-slate-500'}`} />
                    <span className={st.is_completed ? 'line-through text-slate-500' : 'text-slate-200'}>{st.title}</span>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Tab 3: Comments */}
          {activeTab === 'comments' && (
            <div className="space-y-4">
              <form onSubmit={handleAddComment} className="flex gap-2">
                <input
                  type="text"
                  placeholder="Write a comment..."
                  value={commentText}
                  onChange={(e) => setCommentText(e.target.value)}
                  className="flex-1 glass-input px-3 py-2 rounded-xl text-xs"
                />
                <button type="submit" className="px-4 py-2 bg-brand-600 text-white rounded-xl text-xs font-semibold">
                  <Send className="w-3.5 h-3.5" />
                </button>
              </form>
              <div className="space-y-3">
                {task.comments?.map((c) => (
                  <div key={c.id} className="p-3 glass-card rounded-xl text-xs">
                    <p className="font-semibold text-brand-400">{c.author?.full_name || 'User'}</p>
                    <p className="text-slate-300 mt-1">{c.content}</p>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Tab 4: Time Tracking */}
          {activeTab === 'time' && (
            <form onSubmit={handleLogTime} className="flex items-center gap-3">
              <input
                type="number"
                step="0.5"
                min="0.5"
                value={hoursLogged}
                onChange={(e) => setHoursLogged(Number(e.target.value))}
                className="w-24 glass-input px-3 py-2 rounded-xl text-xs"
              />
              <span className="text-xs text-slate-400">hours</span>
              <button type="submit" className="px-4 py-2 bg-emerald-600 text-white rounded-xl text-xs font-semibold flex items-center gap-1.5">
                <Play className="w-3.5 h-3.5" /> Log Hours
              </button>
            </form>
          )}
        </div>
      </div>
    </div>
  );
};
