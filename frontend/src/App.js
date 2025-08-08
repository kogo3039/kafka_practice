// src/App.js

import React from 'react';
import './App.css';
import OrderForm from './components/OrderForm';

function App() {
  return (
    <div className="App">
      <header className="App-header">
        <h1>카프카 기반 알림 시스템 테스트</h1>
      </header>
      <main>
        <OrderForm />
      </main>
    </div>
  );
}

export default App;