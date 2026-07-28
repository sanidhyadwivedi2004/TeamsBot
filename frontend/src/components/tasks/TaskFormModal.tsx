import React, { useState } from 'react';
import { TaskStatus, TaskPriority } from '../../types';
import { X } from 'lucide-react';
import { api } from '../../services/api';

interface TaskFormModalProps {
  isOpen: boolean;
  onClose: () => void;
  onSuccess: () => void;
}

export const TaskFormModal: React.FC<TaskFormModalProps> = ({ isOpen, onClose, onSuccess }) => {
  if (!isOpen) return null;

  const [title, setTitle] = useState('');
  const [description, setDescription] = useState('');
  const [priority, setPriority] = useState<TaskPriority>('MEDIUM');
  const [estimatedHours, setEstimatedHours] = useState(4);
  const [dueDate, setDueDate] = useState('');

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      await api.post('/tasks', {
        title,
        description,
        priority,
        estimated_hours: Number(estimatedHours),
        due_date: dueDate ? new Date(dueDate).toISOString() : null,
      });
      onSuccess();
      onClose();
    } catch (e) {
      console.error(e);
    }
  };

  return (
    <div className="fixed inset-0 z-50 bg-black/60 backdrop-blur-sm flex items-center justify-center p-4">
      <div className="glass-card rounded-2xl w-full max-w-lg p-6 space-y-4 shadow-2xl border border-slate-700">
        <div className="flex items-center justify-between border-b border-slate-800 pb-3">
          <h3 className="font-bold text-base text-white">Create New Task</h3>
          <button onClick={onClose} className="p-1 text-slate-400 hover:text-white">
            <X className="w-5 h-5" />
          </button>
        </div>

        <form onSubmit={handleSubmit} className="space-y-4 text-xs">
          <div>
            <label className="block text-slate-300 font-semibold mb-1">Title</label>
            <input
              type="text"
              required
              placeholder="e.g. Implement JWT Refresh Tokens"
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              className="w-full glass-input px-3 py-2.5 rounded-xl"
            />
          </div>

          <div>
            <label className="block text-slate-300 font-semibold mb-1">Description</label>
            <textarea
              rows={3}
              placeholder="Describe the task scope..."
              value={description}
              onChange={(e) => setDescription(e.target.value)}
              className="w-full glass-input px-3 py-2.5 rounded-xl"
            />
          </div>

          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="block text-slate-300 font-semibold mb-1">Priority</label>
              <select
                value={priority}
                onChange={(e) => setPriority(e.target.value as TaskPriority)}
                className="w-full glass-input px-3 py-2.5 rounded-xl bg-slate-900"
              >
                <option value="LOW">LOW</option>
                <option value="MEDIUM">MEDIUM</option>
                <option value="HIGH">HIGH</option>
                <option value="URGENT">URGENT</option>
              </select>
            </div>

            <div>
              <label className="block text-slate-300 font-semibold mb-1">Est. Hours</label>
              <input
                type="number"
                value={estimatedHours}
                onChange={(e) => setEstimatedHours(Number(e.target.value))}
                className="w-full glass-input px-3 py-2.5 rounded-xl"
              />
            </div>
          </div>

          <div>
            <label className="block text-slate-300 font-semibold mb-1">Due Date</label>
            <input
              type="date"
              value={dueDate}
              onChange={(e) => setDueDate(e.target.value)}
              className="w-full glass-input px-3 py-2.5 rounded-xl"
            />
          </div>

          <div className="flex justify-end gap-3 pt-4 border-t border-slate-800">
            <button type="button" onClick={onClose} className="px-4 py-2 text-slate-400 font-semibold">
              Cancel
            </button>
            <button type="submit" className="px-5 py-2 bg-brand-600 hover:bg-brand-500 text-white font-semibold rounded-xl">
              Create Task
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};
