import React, { useEffect, useState } from 'react';
import { NotificationItem } from '../types';
import { api } from '../services/api';
import { Bell, Check, CheckCheck } from 'lucide-react';

export const NotificationsPage: React.FC = () => {
  const [notifications, setNotifications] = useState<NotificationItem[]>([]);

  useEffect(() => {
    fetchNotifications();
  }, []);

  const fetchNotifications = async () => {
    try {
      const res: any = await api.get('/notifications');
      if (res.success) {
        setNotifications(res.data || []);
      }
    } catch (e) {
      console.error(e);
    }
  };

  const handleMarkAllRead = async () => {
    try {
      await api.put('/notifications/read-all');
      fetchNotifications();
    } catch (e) {
      console.error(e);
    }
  };

  return (
    <div className="space-y-6 max-w-3xl">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-extrabold text-slate-900 dark:text-white tracking-tight">
            Notification Center
          </h1>
          <p className="text-xs text-slate-500 dark:text-slate-400 mt-1">
            Real-time deadline alerts, status updates, and task assignments.
          </p>
        </div>
        <button
          onClick={handleMarkAllRead}
          className="px-3.5 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-xs font-semibold text-brand-400 flex items-center gap-1.5"
        >
          <CheckCheck className="w-4 h-4" /> Mark All Read
        </button>
      </div>

      <div className="space-y-3">
        {notifications.length === 0 ? (
          <div className="p-8 text-center text-slate-500 glass-card rounded-2xl text-xs">
            No notifications available.
          </div>
        ) : (
          notifications.map((n) => (
            <div
              key={n.id}
              className={`p-4 glass-card rounded-2xl border flex items-start gap-4 transition-colors ${
                n.is_read ? 'border-slate-800/50 opacity-75' : 'border-brand-500/30 bg-brand-500/5'
              }`}
            >
              <div className="p-2.5 rounded-xl bg-brand-500/10 text-brand-400">
                <Bell className="w-4 h-4" />
              </div>
              <div className="flex-1 text-xs space-y-1">
                <h4 className="font-bold text-white">{n.title}</h4>
                <p className="text-slate-300">{n.message}</p>
                <p className="text-[10px] text-slate-500 pt-1">{new Date(n.created_at).toLocaleString()}</p>
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  );
};
