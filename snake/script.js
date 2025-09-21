// script.js
document.addEventListener('DOMContentLoaded', function() {
    // Game elements
    const board = document.getElementById('board');
    const dice = document.getElementById('dice');
    const rollBtn = document.getElementById('roll-btn');
    const gameStatus = document.getElementById('game-status');
    
    // Game state
    let currentPlayer = 1;
    let playerPositions = {1: 1, 2: 1};
    let gameActive = true;
    
    // Snakes and ladders configuration
    const snakes = {
        16: 6,
        47: 26,
        49: 11,
        56: 53,
        62: 19,
        64: 60,
        87: 24,
        93: 73,
        95: 75,
        98: 78
    };
    
    const ladders = {
        1: 38,
        4: 14,
        9: 31,
        21: 42,
        28: 84,
        36: 44,
        51: 67,
        71: 91,
        80: 100
    };
    
    // Initialize the board
    createBoard();
    createSnakesAndLadders();
    createPlayers();
    
    // Event listeners
    rollBtn.addEventListener('click', rollDice);
    
    // Create the game board
    function createBoard() {
        for (let row = 0; row < 10; row++) {
            for (let col = 0; col < 10; col++) {
                const square = document.createElement('div');
                square.className = 'square';
                
                // Calculate square number based on row and column
                let squareNum;
                if (row % 2 === 0) {
                    // Even rows (0, 2, 4, ...) go left to right
                    squareNum = 100 - (row * 10 + col);
                } else {
                    // Odd rows go right to left
                    squareNum = 100 - (row * 10 + (9 - col));
                }
                
                // Set position
                square.style.left = col * 50 + 'px';
                square.style.top = row * 50 + 'px';
                square.textContent = squareNum;
                square.setAttribute('data-number', squareNum);
                
                board.appendChild(square);
            }
        }
    }
    
    // Create snakes and ladders
    function createSnakesAndLadders() {
        // Create snakes
        for (const [start, end] of Object.entries(snakes)) {
            createSnakeOrLadder(start, end, 'snake');
        }
        
        // Create ladders
        for (const [start, end] of Object.entries(ladders)) {
            createSnakeOrLadder(start, end, 'ladder');
        }
    }
    
    // Create a single snake or ladder
    function createSnakeOrLadder(start, end, type) {
        const startElem = document.querySelector(`.square[data-number="${start}"]`);
        const endElem = document.querySelector(`.square[data-number="${end}"]`);
        
        if (!startElem || !endElem) return;
        
        const startRect = startElem.getBoundingClientRect();
        const endRect = endElem.getBoundingClientRect();
        
        const boardRect = board.getBoundingClientRect();
        
        const startX = parseInt(startElem.style.left) + 25;
        const startY = parseInt(startElem.style.top) + 25;
        const endX = parseInt(endElem.style.left) + 25;
        const endY = parseInt(endElem.style.top) + 25;
        
        // Calculate distance and angle
        const dx = endX - startX;
        const dy = endY - startY;
        const distance = Math.sqrt(dx * dx + dy * dy);
        const angle = Math.atan2(dy, dx) * 180 / Math.PI;
        
        // Create element
        const element = document.createElement('div');
        element.className = type;
        element.style.height = distance + 'px';
        element.style.left = (startX - 5) + 'px';
        element.style.top = startY + 'px';
        element.style.transform = `rotate(${angle}deg)`;
        
        board.appendChild(element);
    }
    
    // Create player tokens
    function createPlayers() {
        const player1 = document.createElement('div');
        player1.className = 'player player1';
        player1.id = 'player1';
        board.appendChild(player1);
        
        const player2 = document.createElement('div');
        player2.className = 'player player2';
        player2.id = 'player2';
        board.appendChild(player2);
        
        updatePlayerPosition(1);
        updatePlayerPosition(2);
    }
    
    // Update player position on the board
    function updatePlayerPosition(player) {
        const playerElem = document.getElementById(`player${player}`);
        const position = playerPositions[player];
        const square = document.querySelector(`.square[data-number="${position}"]`);
        
        if (!square) return;
        
        const squareRect = square.getBoundingClientRect();
        const boardRect = board.getBoundingClientRect();
        
        const offsetX = parseInt(square.style.left);
        const offsetY = parseInt(square.style.top);
        
        // Position player token with small offset based on player number
        playerElem.style.left = (offsetX + (player === 1 ? 5 : 25)) + 'px';
        playerElem.style.top = (offsetY + 15) + 'px';
    }
    
    // Roll the dice
    function rollDice() {
        if (!gameActive) return;
        
        // Disable button during roll
        rollBtn.disabled = true;
        
        // Animate dice roll
        let rollCount = 0;
        const maxRolls = 10;
        const rollInterval = setInterval(() => {
            const randomValue = Math.floor(Math.random() * 6) + 1;
            rotateDice(randomValue);
            rollCount++;
            
            if (rollCount >= maxRolls) {
                clearInterval(rollInterval);
                
                // Final dice value
                const diceValue = Math.floor(Math.random() * 6) + 1;
                rotateDice(diceValue);
                
                // Move player after a short delay
                setTimeout(() => {
                    movePlayer(diceValue);
                    rollBtn.disabled = false;
                }, 500);
            }
        }, 100);
    }
    
    // Rotate dice to show a specific value
    function rotateDice(value) {
        // These rotations are simplified for demonstration
        const rotations = {
            1: 'rotateX(0deg) rotateY(0deg)',
            2: 'rotateY(90deg)',
            3: 'rotateX(90deg)',
            4: 'rotateX(-90deg)',
            5: 'rotateY(-90deg)',
            6: 'rotateY(180deg)'
        };
        
        dice.style.transform = rotations[value];
    }
    
    // Move the current player
    function movePlayer(steps) {
        const newPosition = playerPositions[currentPlayer] + steps;
        
        // Check if player won
        if (newPosition >= 100) {
            playerPositions[currentPlayer] = 100;
            updatePlayerPosition(currentPlayer);
            gameStatus.textContent = `Player ${currentPlayer} wins!`;
            gameActive = false;
            rollBtn.textContent = 'Play Again';
            rollBtn.onclick = resetGame;
            return;
        }
        
        playerPositions[currentPlayer] = newPosition;
        updatePlayerPosition(currentPlayer);
        
        // Check for snakes or ladders
        if (snakes[newPosition]) {
            gameStatus.textContent = `Player ${currentPlayer} landed on a snake!`;
            setTimeout(() => {
                playerPositions[currentPlayer] = snakes[newPosition];
                updatePlayerPosition(currentPlayer);
            }, 1000);
        } else if (ladders[newPosition]) {
            gameStatus.textContent = `Player ${currentPlayer} climbed a ladder!`;
            setTimeout(() => {
                playerPositions[currentPlayer] = ladders[newPosition];
                updatePlayerPosition(currentPlayer);
            }, 1000);
        }
        
        // Switch player after a delay
        setTimeout(() => {
            currentPlayer = currentPlayer === 1 ? 2 : 1;
            gameStatus.textContent = `Player ${currentPlayer}'s turn to roll the dice`;
        }, 1500);
    }
    
    // Reset the game
    function resetGame() {
        playerPositions = {1: 1, 2: 1};
        currentPlayer = 1;
        gameActive = true;
        updatePlayerPosition(1);
        updatePlayerPosition(2);
        gameStatus.textContent = `Player ${currentPlayer}'s turn to roll the dice`;
        rollBtn.textContent = 'Roll Dice';
        rollBtn.onclick = rollDice;
    }
});