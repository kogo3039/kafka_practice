// src/components/OrderForm.js

import React, { useState } from 'react';
import axios from 'axios';

function OrderForm() {
    const [userId, setUserId] = useState('');
    const [item, setItem] = useState('');
    const [message, setMessage] = useState('');

    const handleSubmit = async (e) => {
        e.preventDefault(); // 페이지 새로고침 방지
        setMessage('주문 처리 중...');

        try {
            // Django API 엔드포인트
            // const response = await axios.post('http://localhost:8000/api/orders/', {
            // .env 파일의 REACT_APP_BACKEND_URL 변수를 사용합니다.
            const backendUrl = process.env.REACT_APP_BACKEND_URL;
            const response = await axios.post(`${backendUrl}/orders/`, {
                user_id: userId,
                item: item
            });
            setMessage(response.data.message || '주문이 성공적으로 생성되었습니다!');
            console.log(response.data);
            setUserId('');
            setItem('');
        } catch (error) {
            setMessage('주문 생성 실패: ' + (error.response?.data?.error || '알 수 없는 오류'));
            console.error('Error creating order:', error);
        }
    };

    return (
        <div style={{ padding: '20px', maxWidth: '400px', margin: 'auto', border: '1px solid #ccc', borderRadius: '8px' }}>
            <h2>상품 주문하기</h2>
            <form onSubmit={handleSubmit}>
                <div style={{ marginBottom: '10px' }}>
                    <label>
                        사용자 ID:
                        <input
                            type="text"
                            value={userId}
                            onChange={(e) => setUserId(e.target.value)}
                            required
                            style={{ marginLeft: '10px', padding: '5px' }}
                        />
                    </label>
                </div>
                <div style={{ marginBottom: '10px' }}>
                    <label>
                        상품 이름:
                        <input
                            type="text"
                            value={item}
                            onChange={(e) => setItem(e.target.value)}
                            required
                            style={{ marginLeft: '10px', padding: '5px' }}
                        />
                    </label>
                </div>
                <button type="submit" style={{ padding: '10px 20px', cursor: 'pointer' }}>주문하기</button>
            </form>
            {message && <p style={{ marginTop: '10px', color: 'green' }}>{message}</p>}
        </div>
    );
}

export default OrderForm;