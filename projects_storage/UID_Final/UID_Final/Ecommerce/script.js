document.addEventListener('DOMContentLoaded', function() {
    const scrollToContainerButton = document.getElementById('scrollToContainer');
    const container = document.querySelector('.container');

    scrollToContainerButton.addEventListener('click', function() {
        container.scrollIntoView({ behavior: 'smooth' });
    })
    });


document.addEventListener('DOMContentLoaded', () => {
    const openShopping = document.querySelector('.shopping');
    const closeShopping = document.querySelector('.closeShopping');
    const list = document.querySelector('.list');
    const listCard = document.querySelector('.listCard');
    const body = document.querySelector('body');
    const total = document.querySelector('.total');
    const quantity = document.querySelector('.quantity');

    openShopping.addEventListener('click', () => {
        body.classList.add('active');
    });

    closeShopping.addEventListener('click', () => {
        body.classList.remove('active');
    });

    const products = [
        { id: 1, name: 'Muscle Ashylum', image: 'product1NP.png', price: 1300 },
        { id: 2, name: 'Herbalife 1 Shake 500g', image: 'product2NP.PNG', price: 2000 },
        { id: 3, name: 'Pentasure', image: 'Product3NP.PNG', price: 1000 },
        { id: 4, name: 'Muscle Blaze', image: 'Product4NP.png', price: 2400 },
        { id: 5, name: 'HnadBook of Nutrition And Diet Palliiative Care', image: 'product1Book.PNG', price: 320000 },
        { id: 6, name: 'Primary Care Nutrition:Writing the Nutrition Prescription', image: 'product2Book.PNG', price: 2230 },
        { id: 7, name: 'EveryDay Ayurveda : A book of mental', image: 'product3Book.PNG', price: 700 },
        { id: 8, name: '500,Easy,Delicious,Healthy Recipies', image: 'Product4Book.PNG', price: 700 },
        { id: 9, name: 'Yoga-mat', image: 'product1Fitness.PNG', price: 120000 },
        { id: 10, name: 'Dumbbells', image: 'Product2Fitness.PNG', price: 2000 },
        { id: 11, name: 'Bodyband Hand Grip', image: 'Product3Fitness.PNG', price: 200 },
        { id: 12, name: 'IDELLA Resistance Yoga Tube', image: 'Product4Fitness.PNG', price: 500 },
    ];

    let listCards = [];

    function initApp() {
        products.forEach((value, key) => {
            let newDiv = document.createElement('div');
            newDiv.classList.add('item');
            newDiv.innerHTML = `
                <img src="${value.image}" alt="${value.name}">
                <div class="title">${value.name}</div>
                <div class="price"><i class="fa-solid fa-indian-rupee-sign"></i>${value.price.toLocaleString()}</div>
                <button onclick="addToCard(${key})">Add To Cart</button>`;
            list.appendChild(newDiv);
        });
    }

    window.addToCard = function (key) {
        if (listCards[key] == null) {
            listCards[key] = JSON.parse(JSON.stringify(products[key]));
            listCards[key].quantity = 1;
        }
        alert("Successfully added to cart");
        reloadCard();
    };


        
    function reloadCard() {
        listCard.innerHTML = '';
        let count = 0;
        let totalPrice = 0;
        listCards.forEach((value, key) => {
            totalPrice += value.price * value.quantity;
            count += value.quantity;
            if (value != null) {
                let newDiv = document.createElement('li');
                newDiv.innerHTML = `
                    <div><img src="${value.image}" alt="${value.name}"/></div>
                    <div>${value.name}</div>
                    <div>${value.price.toLocaleString()}</div>
                    <div>
                        <button onclick="changeQuantity(${key}, ${value.quantity - 1})">-</button>
                        <div class="count">${value.quantity}</div>
                        <button onclick="changeQuantity(${key}, ${value.quantity + 1})">+</button>
                    </div>`;
                listCard.appendChild(newDiv);
            }
        });
        total.innerText = totalPrice.toLocaleString();
        quantity.innerText = count;
    }

    window.changeQuantity = function (key, quantity) {
        if (quantity == 0) {
            delete listCards[key];
        } else {
            listCards[key].quantity = quantity;
        }
        reloadCard();
    };

    initApp();
});




const body = document.querySelector("body"),
  sidebar = body.querySelector("nav"),
  toggle = body.querySelector(".toggle"),
  searchBtn = body.querySelector(".search-box"),
  modeSwitch = body.querySelector(".toggle-switch"),
  modeText = body.querySelector(".mode-text");

toggle.addEventListener("click", () => {
  sidebar.classList.toggle("close");
});

searchBtn.addEventListener("click", () => {
  sidebar.classList.remove("close");
});

modeSwitch.addEventListener("click", () => {
  body.classList.toggle("dark");

  if (body.classList.contains("dark")) {
    modeText.innerText = "Light mode";
  } else {
    modeText.innerText = "Dark mode";
  }
});
        let nextBtn = document.querySelector('.next')
let prevBtn = document.querySelector('.prev')

let slider = document.querySelector('.slider')
let sliderList = slider.querySelector('.slider .list')
let thumbnail = document.querySelector('.slider .thumbnail')
let thumbnailItems = thumbnail.querySelectorAll('.item')

thumbnail.appendChild(thumbnailItems[0])

nextBtn.onclick = function() {
    moveSlider('next')
}



prevBtn.onclick = function() {
    moveSlider('prev')
}

