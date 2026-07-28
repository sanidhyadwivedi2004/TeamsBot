import React from 'react';
import { Download, FileSpreadsheet, FileText, BarChart2 } from 'lucide-react';

export const AnalyticsPage: React.FC = () => {
  const handleExportCSV = () => {
    window.open('/api/v1/exports/tasks/csv', '_blank');
  };

  const handleExportExcel = () => {
    window.open('/api/v1/exports/tasks/excel', '_blank');
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-extrabold text-slate-900 dark:text-white tracking-tight">
          Reports & Export Center
        </h1>
        <p className="text-xs text-slate-500 dark:text-slate-400 mt-1">
          Export enterprise task reports, metrics, and audit logs.
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="glass-card rounded-2xl p-6 border border-slate-800 space-y-4">
          <div className="flex items-center gap-3">
            <div className="p-3 rounded-xl bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
              <FileSpreadsheet className="w-6 h-6" />
            </div>
            <div>
              <h3 className="font-bold text-sm text-white">CSV Task Export</h3>
              <p className="text-xs text-slate-400">Download raw task metadata and timestamps in CSV format.</p>
            </div>
          </div>
          <button
            onClick={handleExportCSV}
            className="w-full py-2.5 bg-emerald-600 hover:bg-emerald-500 text-white font-bold rounded-xl text-xs flex items-center justify-center gap-2 transition-colors"
          >
            <Download className="w-4 h-4" /> Export CSV Report
          </button>
        </div>

        <div className="glass-card rounded-2xl p-6 border border-slate-800 space-y-4">
          <div className="flex items-center gap-3">
            <div className="p-3 rounded-xl bg-blue-500/10 text-blue-400 border border-blue-500/20">
              <FileSpreadsheet className="w-6 h-6" />
            </div>
            <div>
              <h3 className="font-bold text-sm text-white">Excel Spreadsheet Export</h3>
              <p className="text-xs text-slate-400">Download fully formatted .xlsx worksheet with task fields.</p>
            </div>
          </div>
          <button
            onClick={handleExportExcel}
            className="w-full py-2.5 bg-blue-600 hover:bg-blue-500 text-white font-bold rounded-xl text-xs flex items-center justify-center gap-2 transition-colors"
          >
            <Download className="w-4 h-4" /> Export Excel Sheet
          </button>
        </div>
      </div>
    </div>
  );
};
