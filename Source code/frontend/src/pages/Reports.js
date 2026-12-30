import React from 'react';
import { FileText, Download, Calendar, User } from 'lucide-react';

const Reports = () => {
  // Mock data for demonstration
  const reports = [
    {
      id: 1,
      patient_name: 'John Doe',
      scan_type: 'image',
      disease_found: 'Polyps',
      confidence: 85.2,
      severity: 4.2,
      generated_at: '2024-01-15T10:30:00Z',
      generated_by: 'Dr. Smith'
    },
    {
      id: 2,
      patient_name: 'Jane Smith',
      scan_type: 'video',
      disease_found: 'Normal',
      confidence: 95.8,
      severity: 0,
      generated_at: '2024-01-14T14:20:00Z',
      generated_by: 'Dr. Johnson'
    },
    {
      id: 3,
      patient_name: 'Mike Wilson',
      scan_type: 'image',
      disease_found: 'Ulcerative Colitis',
      confidence: 78.9,
      severity: 6.1,
      generated_at: '2024-01-13T09:15:00Z',
      generated_by: 'Dr. Brown'
    }
  ];

  const getSeverityColor = (severity) => {
    if (severity === 0) return 'text-green-600 bg-green-100';
    if (severity <= 3) return 'text-yellow-600 bg-yellow-100';
    if (severity <= 6) return 'text-orange-600 bg-orange-100';
    return 'text-red-600 bg-red-100';
  };

  const getSeverityLabel = (severity) => {
    if (severity === 0) return 'Normal';
    if (severity <= 3) return 'Mild';
    if (severity <= 6) return 'Moderate';
    return 'Severe';
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="bg-white rounded-lg shadow p-6">
        <div className="flex items-center justify-between">
          <div>
            <h2 className="text-lg font-medium text-gray-900">Medical Reports</h2>
            <p className="text-sm text-gray-500 mt-1">
              Generated diagnostic reports from AI analysis
            </p>
          </div>
          <div className="flex space-x-3">
            <button className="px-4 py-2 border border-gray-300 rounded-md text-sm font-medium text-gray-700 hover:bg-gray-50">
              Filter
            </button>
            <button className="px-4 py-2 bg-blue-600 text-white rounded-md text-sm font-medium hover:bg-blue-700">
              Export All
            </button>
          </div>
        </div>
      </div>

      {/* Reports List */}
      <div className="bg-white rounded-lg shadow overflow-hidden">
        <div className="px-6 py-4 border-b border-gray-200">
          <h3 className="text-md font-medium text-gray-900">Recent Reports</h3>
        </div>
        
        <div className="divide-y divide-gray-200">
          {reports.map((report) => (
            <div key={report.id} className="p-6 hover:bg-gray-50">
              <div className="flex items-center justify-between">
                <div className="flex items-center space-x-4">
                  <div className="flex-shrink-0">
                    <div className="h-10 w-10 bg-blue-100 rounded-lg flex items-center justify-center">
                      <FileText className="h-5 w-5 text-blue-600" />
                    </div>
                  </div>
                  
                  <div className="flex-1 min-w-0">
                    <div className="flex items-center space-x-3">
                      <p className="text-sm font-medium text-gray-900">
                        {report.patient_name}
                      </p>
                      <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${
                        getSeverityColor(report.severity)
                      }`}>
                        {getSeverityLabel(report.severity)}
                      </span>
                    </div>
                    
                    <div className="mt-1 flex items-center space-x-4 text-sm text-gray-500">
                      <div className="flex items-center">
                        <User className="h-4 w-4 mr-1" />
                        {report.generated_by}
                      </div>
                      <div className="flex items-center">
                        <Calendar className="h-4 w-4 mr-1" />
                        {new Date(report.generated_at).toLocaleDateString()}
                      </div>
                    </div>
                  </div>
                </div>

                <div className="flex items-center space-x-6">
                  <div className="text-right">
                    <p className="text-sm font-medium text-gray-900">
                      {report.disease_found}
                    </p>
                    <p className="text-sm text-gray-500">
                      {report.confidence.toFixed(1)}% confidence
                    </p>
                  </div>
                  
                  <button className="flex items-center px-3 py-2 border border-gray-300 rounded-md text-sm font-medium text-gray-700 hover:bg-gray-50">
                    <Download className="h-4 w-4 mr-2" />
                    Download
                  </button>
                </div>
              </div>

              {/* Additional Details */}
              <div className="mt-4 grid grid-cols-1 md:grid-cols-4 gap-4 text-sm">
                <div>
                  <p className="font-medium text-gray-500">Scan Type</p>
                  <p className="text-gray-900 capitalize">{report.scan_type}</p>
                </div>
                <div>
                  <p className="font-medium text-gray-500">Disease Found</p>
                  <p className="text-gray-900">{report.disease_found}</p>
                </div>
                <div>
                  <p className="font-medium text-gray-500">Confidence Score</p>
                  <p className="text-gray-900">{report.confidence.toFixed(1)}%</p>
                </div>
                <div>
                  <p className="font-medium text-gray-500">Severity Score</p>
                  <p className="text-gray-900">{report.severity.toFixed(1)}/10</p>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Statistics */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="bg-white rounded-lg shadow p-6">
          <div className="flex items-center">
            <div className="flex-shrink-0">
              <FileText className="h-8 w-8 text-blue-500" />
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-600">Total Reports</p>
              <p className="text-2xl font-semibold text-gray-900">{reports.length}</p>
            </div>
          </div>
        </div>

        <div className="bg-white rounded-lg shadow p-6">
          <div className="flex items-center">
            <div className="flex-shrink-0">
              <div className="h-8 w-8 bg-green-100 rounded-full flex items-center justify-center">
                <span className="text-green-600 font-semibold">✓</span>
              </div>
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-600">Normal Cases</p>
              <p className="text-2xl font-semibold text-gray-900">
                {reports.filter(r => r.severity === 0).length}
              </p>
            </div>
          </div>
        </div>

        <div className="bg-white rounded-lg shadow p-6">
          <div className="flex items-center">
            <div className="flex-shrink-0">
              <div className="h-8 w-8 bg-red-100 rounded-full flex items-center justify-center">
                <span className="text-red-600 font-semibold">!</span>
              </div>
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-600">High Severity</p>
              <p className="text-2xl font-semibold text-gray-900">
                {reports.filter(r => r.severity > 6).length}
              </p>
            </div>
          </div>
        </div>
      </div>

      {/* Empty State (if no reports) */}
      {reports.length === 0 && (
        <div className="text-center py-12">
          <FileText className="mx-auto h-12 w-12 text-gray-400" />
          <h3 className="mt-2 text-sm font-medium text-gray-900">No reports available</h3>
          <p className="mt-1 text-sm text-gray-500">
            Reports will appear here after completing scan analysis.
          </p>
        </div>
      )}
    </div>
  );
};

export default Reports;