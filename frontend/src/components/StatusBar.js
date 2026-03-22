import React from 'react';

const StatusBar = ({ status, connectionStatus }) => {
  const getStatusColor = (status) => {
    switch (status) {
      case 'connected': return '#4CAF50';
      case 'connecting': return '#FF9800';
      case 'disconnected': return '#F44336';
      default: return '#9E9E9E';
    }
  };

  return (
    <div className="status-bar">
      <div className="status-item">
        <span className="label">Trạng thái kết nối:</span>
        <span
          className="value"
          style={{ color: getStatusColor(connectionStatus) }}
        >
          {connectionStatus === 'connected' ? 'Đã kết nối' :
           connectionStatus === 'connecting' ? 'Đang kết nối...' :
           'Mất kết nối'}
        </span>
      </div>
      <div className="status-item">
        <span className="label">Trạng thái AI:</span>
        <span className="value">{status}</span>
      </div>
      <style jsx>{`
        .status-bar {
          display: flex;
          justify-content: space-between;
          align-items: center;
          background: #fff;
          border: 1px solid #ddd;
          border-radius: 4px;
          padding: 10px 20px;
          margin: 10px 0;
        }
        .status-item {
          display: flex;
          align-items: center;
          gap: 8px;
        }
        .label {
          font-weight: bold;
          color: #555;
        }
        .value {
          font-weight: 500;
        }
      `}</style>
    </div>
  );
};

export default StatusBar;