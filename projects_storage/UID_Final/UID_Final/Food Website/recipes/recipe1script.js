const ctx = document.getElementById('nutritionChart').getContext('2d');
const nutritionChart = new Chart(ctx, {
    type: 'pie',
    data: {
        labels: ['Calories', 'Fat', 'Carbohydrates', 'Protein'],
        datasets: [{
            label: 'Nutrition',
            data: [300, 20, 50, 10], // Example values, replace with actual data
            backgroundColor: [
                '#3498db',
                '#e74c3c',
                '#f1c40f',
                '#2ecc71'
            ],
            borderColor: '#ffffff',
            borderWidth: 2
        }]
    },
    options: {
        responsive: true,
        maintainAspectRatio: false
    }
});





