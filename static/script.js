document.getElementById('prediction-form').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const btn = document.getElementById('predict-btn');
    const resultDiv = document.getElementById('result');
    const errorDiv = document.getElementById('error');
    const priceValue = document.getElementById('price-value');
    
    // Hide previous results
    resultDiv.classList.add('hidden');
    errorDiv.classList.add('hidden');
    
    // Disable button
    btn.disabled = true;
    btn.textContent = 'Predicting...';
    
    // Gather form data
    const data = {
        area: parseFloat(document.getElementById('area').value),
        bedrooms: parseInt(document.getElementById('bedrooms').value),
        bathrooms: parseInt(document.getElementById('bathrooms').value),
        age: parseInt(document.getElementById('age').value),
        location_score: parseFloat(document.getElementById('location_score').value)
    };
    
    try {
        const response = await fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });
        
        if (!response.ok) {
            throw new Error('Prediction failed');
        }
        
        const result = await response.json();
        
        // Display result
        priceValue.textContent = `$${result.predicted_price.toLocaleString()}`;
        resultDiv.classList.remove('hidden');
        
    } catch (error) {
        errorDiv.textContent = 'Error: ' + error.message;
        errorDiv.classList.remove('hidden');
    } finally {
        btn.disabled = false;
        btn.textContent = 'Predict Price';
    }
});