import React, { useState, useEffect } from 'react';
import Camera from './components/Camera';
import DisplayText from './components/DisplayText';
import StatusBar from './components/StatusBar';
import wsService from './services/websocket';

function App() {
  const [displayText, setDisplayText] = useState('');
  const [isProcessing, setIsProcessing] = useState(false);
  const [connectionStatus, setConnectionStatus] = useState('disconnected');
  const [aiStatus, setAiStatus] = useState('Sẵn sàng');

  useEffect(() => {
    // Connect to WebSocket
    wsService.connect();

    // Set up WebSocket event handlers
    wsService.onStatusChange((status) => {
      setConnectionStatus(status);
    });

    wsService.onMessage((data) => {
      if (data.type === 'prediction') {
        setDisplayText(data.text);
        setIsProcessing(false);
        setAiStatus('Đã xử lý');
      } else if (data.type === 'processing') {
        setIsProcessing(true);
        setAiStatus('Đang xử lý...');
      }
    });

    return () => {
      wsService.disconnect();
    };
  }, []);

  const handleLandmarksDetected = (landmarks) => {
    if (wsService.getConnectionStatus() === 'connected') {
      wsService.send({
        type: 'landmarks',
        data: landmarks,
        timestamp: Date.now()
      });
    }
  };

  return (
    <div className="App">
      <header>
        <h1>Sign Language AI - Nhận diện ngôn ngữ ký hiệu</h1>
      </header>

      <StatusBar
        status={aiStatus}
        connectionStatus={connectionStatus}
      />

      <div className="main-content">
        <div className="camera-section">
          <h2>Camera</h2>
          <Camera onLandmarksDetected={handleLandmarksDetected} />
        </div>

        <div className="text-section">
          <h2>Kết quả nhận diện</h2>
          <DisplayText text={displayText} isProcessing={isProcessing} />
        </div>
      </div>

      <style jsx global>{`
        body {
          font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
          margin: 0;
          padding: 20px;
          background-color: #f0f2f5;
        }
        .App {
          max-width: 1200px;
          margin: 0 auto;
          background: white;
          border-radius: 8px;
          box-shadow: 0 2px 10px rgba(0,0,0,0.1);
          overflow: hidden;
        }
        header {
          background: #1890ff;
          color: white;
          padding: 20px;
          text-align: center;
        }
        h1 {
          margin: 0;
          font-size: 24px;
        }
        .main-content {
          display: flex;
          flex-direction: column;
          gap: 20px;
          padding: 20px;
        }
        .camera-section, .text-section {
          background: #fafafa;
          border-radius: 8px;
          padding: 20px;
        }
        h2 {
          margin-top: 0;
          color: #333;
          border-bottom: 2px solid #1890ff;
          padding-bottom: 10px;
        }
        .camera-container {
          display: flex;
          justify-content: center;
        }
        canvas {
          border: 2px solid #ddd;
          border-radius: 4px;
        }
        @media (min-width: 768px) {
          .main-content {
            flex-direction: row;
          }
          .camera-section, .text-section {
            flex: 1;
          }
        }
      `}</style>
    </div>
  );
}

export default App;