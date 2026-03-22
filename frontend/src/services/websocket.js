import ReconnectingWebSocket from 'reconnecting-websocket';

class WebSocketService {
  constructor() {
    this.ws = null;
    this.isConnected = false;
    this.onMessageCallback = null;
    this.onStatusChangeCallback = null;
  }

  connect(url = 'ws://localhost:8000/ws/landmarks') {
    this.ws = new ReconnectingWebSocket(url, [], {
      maxReconnectionDelay: 10000,
      minReconnectionDelay: 1000,
      reconnectionDelayGrowFactor: 1.3,
      maxRetries: Infinity,
    });

    this.ws.onopen = () => {
      console.log('WebSocket connected');
      this.isConnected = true;
      if (this.onStatusChangeCallback) {
        this.onStatusChangeCallback('connected');
      }
    };

    this.ws.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);
        if (this.onMessageCallback) {
          this.onMessageCallback(data);
        }
      } catch (error) {
        console.error('Error parsing WebSocket message:', error);
      }
    };

    this.ws.onclose = () => {
      console.log('WebSocket disconnected');
      this.isConnected = false;
      if (this.onStatusChangeCallback) {
        this.onStatusChangeCallback('disconnected');
      }
    };

    this.ws.onerror = (error) => {
      console.error('WebSocket error:', error);
      if (this.onStatusChangeCallback) {
        this.onStatusChangeCallback('error');
      }
    };
  }

  send(data) {
    if (this.ws && this.isConnected) {
      this.ws.send(JSON.stringify(data));
    } else {
      console.warn('WebSocket not connected, cannot send data');
    }
  }

  disconnect() {
    if (this.ws) {
      this.ws.close();
      this.ws = null;
      this.isConnected = false;
    }
  }

  onMessage(callback) {
    this.onMessageCallback = callback;
  }

  onStatusChange(callback) {
    this.onStatusChangeCallback = callback;
  }

  getConnectionStatus() {
    return this.isConnected ? 'connected' : 'disconnected';
  }
}

const wsService = new WebSocketService();
export default wsService;