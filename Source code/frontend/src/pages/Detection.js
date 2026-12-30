import React, { useState, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import axios from 'axios';
import toast from 'react-hot-toast';
import { 
  Activity, 
  AlertCircle, 
  CheckCircle, 
  Clock, 
  Eye,
  Download,
  RefreshCw,
  X
} from 'lucide-react';

const Detection = () => {
  const { scanId } = useParams();
  const [scan, setScan] = useState(null);
  const [predictions, setPredictions] = useState([]);
  const [loading, setLoading] = useState(true);
  const [analyzing, setAnalyzing] = useState(false);
  const [error, setError] = useState(null);
  const [selectedHeatmap, setSelectedHeatmap] = useState(null);
  const [heatmapLoading, setHeatmapLoading] = useState(false);

  useEffect(() => {
    if (scanId) {
      fetchScanDetails();
    } else {
      fetchRecentScans();
    }
  }, [scanId]);

  const fetchScanDetails = async () => {
    try {
      const response = await axios.get(`/upload/scan/${scanId}`);
      setScan(response.data.scan);
      
      // If scan is completed, fetch results
      if (response.data.scan.status === 'completed') {
        fetchDetectionResults();
      }
    } catch (error) {
      setError('Failed to load scan details');
    } finally {
      setLoading(false);
    }
  };

  const fetchDetectionResults = async () => {
    try {
      const response = await axios.get(`/detection/results/${scanId}`);
      setPredictions(response.data.predictions);
    } catch (error) {
      console.error('Failed to load detection results:', error);
    }
  };

  const fetchRecentScans = async () => {
    try {
      const response = await axios.get('/upload/scans');
      if (response.data.scans.length > 0) {
        setScan(response.data.scans[0]);
        if (response.data.scans[0].status === 'completed') {
          fetchDetectionResults();
        }
      }
    } catch (error) {
      setError('Failed to load scans');
    } finally {
      setLoading(false);
    }
  };

  const handleAnalyze = async () => {
    if (!scan) return;

    setAnalyzing(true);
    try {
      const response = await axios.post(`/detection/analyze/${scan.scan_id}`);
      toast.success('Analysis completed successfully');
      
      // Update scan status and predictions
      setScan(prev => ({ ...prev, status: 'completed' }));
      setPredictions(response.data.predictions);
      
    } catch (error) {
      toast.error(error.response?.data?.error || 'Analysis failed');
    } finally {
      setAnalyzing(false);
    }
  };

  const generateReport = async () => {
    try {
      const response = await axios.post(`/reports/generate/${scan.scan_id}`);
      toast.success('Report generated successfully');
      
      // Download the report
      const downloadResponse = await axios.get(`/reports/download/${response.data.report_id}`, {
        responseType: 'blob'
      });
      
      const url = window.URL.createObjectURL(new Blob([downloadResponse.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', `gi_report_${scan.scan_id}.pdf`);
      document.body.appendChild(link);
      link.click();
      link.remove();
      
    } catch (error) {
      toast.error('Failed to generate report');
    }
  };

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

  const viewHeatmap = async (predictionId) => {
    console.log('=== HEATMAP DEBUG START ===');
    console.log('Prediction ID:', predictionId);
    console.log('Current selectedHeatmap state:', selectedHeatmap);
    
    // Show loading toast
    const loadingToast = toast.loading('Opening heatmap visualization...');
    setHeatmapLoading(true);
    
    try {
      const url = `/detection/heatmap/${predictionId}`;
      console.log('Requesting URL:', url);
      console.log('Full URL:', axios.defaults.baseURL + url);
      
      const response = await axios.get(url, {
        responseType: 'blob',
        timeout: 10000 // 10 second timeout
      });
      
      console.log('Response received:', response);
      console.log('Response status:', response.status);
      console.log('Blob size:', response.data.size);
      console.log('Blob type:', response.data.type);
      
      if (response.data.size === 0) {
        console.error('ERROR: Blob is empty!');
        toast.error('Heatmap image is empty', { id: loadingToast });
        return;
      }
      
      const imageUrl = URL.createObjectURL(response.data);
      console.log('Created blob URL:', imageUrl);
      
      setSelectedHeatmap(imageUrl);
      console.log('State updated, selectedHeatmap should now be:', imageUrl);
      
      // Dismiss loading and show success
      toast.success('Heatmap loaded successfully', { id: loadingToast });
      console.log('=== HEATMAP DEBUG END ===');
      
    } catch (error) {
      console.error('=== HEATMAP ERROR ===');
      console.error('Error object:', error);
      console.error('Error message:', error.message);
      console.error('Error response:', error.response);
      console.error('Error response status:', error.response?.status);
      
      // Try to read error message from blob
      if (error.response?.data instanceof Blob) {
        try {
          const text = await error.response.data.text();
          console.error('Error blob content:', text);
        } catch (e) {
          console.error('Could not read error blob');
        }
      }
      
      const errorMsg = error.response?.data?.error || error.message || 'Failed to load heatmap';
      toast.error(errorMsg, { id: loadingToast });
    } finally {
      setHeatmapLoading(false);
      console.log('Loading state set to false');
    }
  };

  const closeHeatmap = () => {
    console.log('Closing heatmap modal');
    if (selectedHeatmap) {
      URL.revokeObjectURL(selectedHeatmap);
      setSelectedHeatmap(null);
    }
  };

  // Test function to verify modal works
  const testModal = () => {
    console.log('Testing modal with dummy image');
    // Create a simple test image URL
    setSelectedHeatmap('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200"><rect width="200" height="200" fill="red"/><text x="50" y="100" fill="white">TEST</text></svg>');
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-500"></div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="bg-red-50 border border-red-200 rounded-md p-4">
        <div className="flex">
          <AlertCircle className="h-5 w-5 text-red-400" />
          <div className="ml-3">
            <h3 className="text-sm font-medium text-red-800">Error</h3>
            <p className="text-sm text-red-700 mt-1">{error}</p>
          </div>
        </div>
      </div>
    );
  }

  if (!scan) {
    return (
      <div className="text-center py-12">
        <Activity className="mx-auto h-12 w-12 text-gray-400" />
        <h3 className="mt-2 text-sm font-medium text-gray-900">No scans available</h3>
        <p className="mt-1 text-sm text-gray-500">Upload a scan to get started with detection.</p>
      </div>
    );
  }

  return (
    <div className="max-w-6xl mx-auto space-y-6">
      {/* Scan Information */}
      <div className="bg-white rounded-lg shadow p-6">
        <div className="flex items-center justify-between mb-4">
          <h2 className="text-lg font-medium text-gray-900">Scan Details</h2>
          <div className="flex items-center space-x-2">
            <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${
              scan.status === 'completed' ? 'bg-green-100 text-green-800' :
              scan.status === 'processing' ? 'bg-yellow-100 text-yellow-800' :
              scan.status === 'failed' ? 'bg-red-100 text-red-800' :
              'bg-gray-100 text-gray-800'
            }`}>
              {scan.status === 'completed' && <CheckCircle className="h-3 w-3 mr-1" />}
              {scan.status === 'processing' && <Clock className="h-3 w-3 mr-1" />}
              {scan.status === 'failed' && <AlertCircle className="h-3 w-3 mr-1" />}
              {scan.status}
            </span>
          </div>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
          <div>
            <p className="text-sm font-medium text-gray-500">Patient</p>
            <p className="text-sm text-gray-900">{scan.patient?.name || 'Unknown'}</p>
          </div>
          <div>
            <p className="text-sm font-medium text-gray-500">Scan Type</p>
            <p className="text-sm text-gray-900 capitalize">{scan.scan_type}</p>
          </div>
          <div>
            <p className="text-sm font-medium text-gray-500">Upload Date</p>
            <p className="text-sm text-gray-900">
              {new Date(scan.uploaded_at).toLocaleDateString()}
            </p>
          </div>
          <div>
            <p className="text-sm font-medium text-gray-500">File Size</p>
            <p className="text-sm text-gray-900">
              {scan.file_size ? `${(scan.file_size / 1024 / 1024).toFixed(2)} MB` : 'N/A'}
            </p>
          </div>
        </div>

        {/* Action Buttons */}
        <div className="mt-6 flex space-x-3">
          {/* Test Modal Button - Remove after testing */}
          <button
            onClick={testModal}
            className="flex items-center px-4 py-2 bg-purple-600 text-white rounded-md hover:bg-purple-700"
          >
            Test Modal
          </button>
          
          {scan.status !== 'completed' && (
            <button
              onClick={handleAnalyze}
              disabled={analyzing}
              className="flex items-center px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 disabled:opacity-50"
            >
              {analyzing ? (
                <>
                  <RefreshCw className="h-4 w-4 mr-2 animate-spin" />
                  Analyzing...
                </>
              ) : (
                <>
                  <Activity className="h-4 w-4 mr-2" />
                  Start Analysis
                </>
              )}
            </button>
          )}
          
          {scan.status === 'completed' && (
            <button
              onClick={generateReport}
              className="flex items-center px-4 py-2 bg-green-600 text-white rounded-md hover:bg-green-700"
            >
              <Download className="h-4 w-4 mr-2" />
              Generate Report
            </button>
          )}
        </div>
      </div>

      {/* Detection Results */}
      {predictions.length > 0 && (
        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-lg font-medium text-gray-900 mb-4">Detection Results</h2>
          
          <div className="space-y-4">
            {predictions.map((prediction, index) => (
              <div key={index} className="border border-gray-200 rounded-lg p-4">
                <div className="flex items-center justify-between mb-3">
                  <h3 className="text-md font-medium text-gray-900">
                    Finding #{index + 1}
                  </h3>
                  <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${
                    getSeverityColor(prediction.severity)
                  }`}>
                    {getSeverityLabel(prediction.severity)}
                  </span>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                  <div>
                    <p className="text-sm font-medium text-gray-500">Disease</p>
                    <p className="text-sm text-gray-900 capitalize">
                      {prediction.disease_name.replace('_', ' ')}
                    </p>
                  </div>
                  <div>
                    <p className="text-sm font-medium text-gray-500">Confidence</p>
                    <p className="text-sm text-gray-900">
                      {(prediction.confidence_score * 100).toFixed(1)}%
                    </p>
                  </div>
                  <div>
                    <p className="text-sm font-medium text-gray-500">Severity Score</p>
                    <p className="text-sm text-gray-900">
                      {prediction.severity.toFixed(1)}/10
                    </p>
                  </div>
                </div>

                {/* Explainability */}
                {prediction.explanation && (
                  <div className="mt-4 pt-4 border-t border-gray-200">
                    <div className="flex items-center justify-between">
                      <p className="text-sm font-medium text-gray-500">Explainability</p>
                      <div className="flex flex-col space-y-2">
                        <div className="flex space-x-2">
                          <button 
                            onClick={() => {
                              // Open in new tab as fallback
                              const token = localStorage.getItem('token');
                              const url = `${axios.defaults.baseURL}/detection/heatmap/${prediction.prediction_id}`;
                              console.log('Opening URL:', url);
                              console.log('Token:', token ? 'Present' : 'Missing');
                              window.open(url, '_blank');
                            }}
                            className="flex items-center text-sm text-green-600 hover:text-green-800"
                          >
                            <Eye className="h-4 w-4 mr-1" />
                            Open in New Tab
                          </button>
                          <button 
                            onClick={() => viewHeatmap(prediction.prediction_id)}
                            disabled={heatmapLoading}
                            className="flex items-center text-sm text-blue-600 hover:text-blue-800 disabled:opacity-50"
                          >
                            <Eye className="h-4 w-4 mr-1" />
                            {heatmapLoading ? 'Loading...' : 'View Modal'}
                          </button>
                        </div>
                        <p className="text-xs text-gray-400">
                          Direct URL: {axios.defaults.baseURL}/detection/heatmap/{prediction.prediction_id}
                        </p>
                      </div>
                    </div>
                    <p className="text-xs text-gray-500 mt-1">
                      Method: {prediction.explanation.explanation_method}
                    </p>
                  </div>
                )}
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Analysis Instructions */}
      {scan.status !== 'completed' && (
        <div className="bg-blue-50 border border-blue-200 rounded-lg p-4">
          <h3 className="text-sm font-medium text-blue-800 mb-2">Analysis Information</h3>
          <ul className="text-sm text-blue-700 space-y-1">
            <li>• AI analysis typically takes 30-60 seconds per image</li>
            <li>• Video analysis processes key frames automatically</li>
            <li>• Results include disease classification, confidence scores, and severity assessment</li>
            <li>• Explainable AI provides heatmaps showing areas of interest</li>
          </ul>
        </div>
      )}

      {/* Heatmap Modal */}
      {selectedHeatmap && (
        <div 
          className="fixed inset-0 bg-black bg-opacity-75 flex items-center justify-center z-50 p-4"
          onClick={(e) => {
            // Close if clicking the backdrop
            if (e.target === e.currentTarget) {
              closeHeatmap();
            }
          }}
        >
          <div className="bg-white rounded-lg max-w-6xl w-full max-h-[90vh] overflow-auto">
            <div className="sticky top-0 bg-white border-b border-gray-200 px-6 py-4 flex items-center justify-between">
              <h3 className="text-lg font-medium text-gray-900">Grad-CAM Heatmap Visualization</h3>
              <button
                onClick={closeHeatmap}
                className="text-gray-400 hover:text-gray-600 p-2"
                aria-label="Close"
              >
                <X className="h-6 w-6" />
              </button>
            </div>
            <div className="p-6">
              <img 
                src={selectedHeatmap} 
                alt="Heatmap visualization" 
                className="w-full h-auto rounded-lg"
                onLoad={() => console.log('Image loaded successfully')}
                onError={(e) => console.error('Image failed to load:', e)}
              />
              <div className="mt-4 bg-blue-50 border border-blue-200 rounded-lg p-4">
                <h4 className="text-sm font-medium text-blue-800 mb-2">Understanding the Heatmap</h4>
                <ul className="text-sm text-blue-700 space-y-1">
                  <li>• <strong>Left:</strong> Original medical image</li>
                  <li>• <strong>Center:</strong> Heatmap showing AI attention areas</li>
                  <li>• <strong>Right:</strong> Overlay combining both views</li>
                  <li>• <strong>Red/Yellow areas:</strong> Regions the AI focused on for diagnosis</li>
                  <li>• <strong>Blue/Green areas:</strong> Less relevant regions</li>
                </ul>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default Detection;