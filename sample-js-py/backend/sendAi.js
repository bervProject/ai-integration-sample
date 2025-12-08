const axios = require('axios');
const FormData = require('form-data');
async function sendAi(imageData) {
    try {
        const formData = new FormData();
        formData.append('file', imageData, 'test.jpg');
        const response = await axios.post('http://localhost:8000/predict', formData, {
            headers: {
                'Content-Type': 'multipart/form-data'
            }
        });
        return response.data;
    } catch (error) {
        console.error('Error sending data to AI API:', error);
        throw error;
    }
}

module.exports = { sendAi };
