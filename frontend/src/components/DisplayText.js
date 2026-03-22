import React from 'react';

const DisplayText = ({ text, isProcessing }) => {
  return (
    <div className="display-text">
      <div className="text-output">
        {isProcessing ? (
          <div className="processing-indicator">
            <span>Đang xử lý...</span>
            <div className="spinner"></div>
          </div>
        ) : (
          <p>{text || 'Chưa có văn bản'}</p>
        )}
      </div>
      <style jsx>{`
        .display-text {
          background: #f5f5f5;
          border-radius: 8px;
          padding: 20px;
          margin: 20px 0;
          min-height: 60px;
          display: flex;
          align-items: center;
          justify-content: center;
        }
        .text-output p {
          font-size: 18px;
          color: #333;
          margin: 0;
          text-align: center;
        }
        .processing-indicator {
          display: flex;
          align-items: center;
          gap: 10px;
        }
        .spinner {
          width: 20px;
          height: 20px;
          border: 2px solid #f3f3f3;
          border-top: 2px solid #3498db;
          border-radius: 50%;
          animation: spin 1s linear infinite;
        }
        @keyframes spin {
          0% { transform: rotate(0deg); }
          100% { transform: rotate(360deg); }
        }
      `}</style>
    </div>
  );
};

export default DisplayText;