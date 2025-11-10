// Breathing Exercise
let breathingInterval;
let isBreathing = false;

function startBreathingGame() {
    if (isBreathing) return;
    
    const circle = document.getElementById('breathing-circle');
    const text = document.getElementById('breathing-text');
    circle.style.animation = 'breathe 8s infinite';
    isBreathing = true;
    
    breathingInterval = setInterval(() => {
        const scale = getComputedStyle(circle).transform;
        text.textContent = scale.includes('matrix(1.5') ? 'Breathe out...' : 'Breathe in...';
    }, 4000);
}

function stopBreathingGame() {
    if (!isBreathing) return;
    
    const circle = document.getElementById('breathing-circle');
    const text = document.getElementById('breathing-text');
    circle.style.animation = 'none';
    text.textContent = 'Breathe in... Breathe out...';
    clearInterval(breathingInterval);
    isBreathing = false;
}

// Word Scramble Game
const words = [
    'peace', 'calm', 'happy', 'relax', 'smile', 
    'breath', 'focus', 'gentle', 'quiet', 'serene',
    'mindful', 'balance', 'harmony', 'tranquil', 'wisdom','scramble','college', 'country', 'screen','sister', 'restaurant'
];
let currentWord = '';
let wordScore = 0;
let attempts = 0;

function scrambleWord(word) {
    return word.split('').sort(() => Math.random() - 0.5).join('');
}

function newWord() {
    currentWord = words[Math.floor(Math.random() * words.length)];
    document.getElementById('scrambled-word').textContent = scrambleWord(currentWord);
    document.getElementById('word-guess').value = '';
    document.getElementById('word-result').textContent = '';
    attempts = 0;
}

function checkWord() {
    const guess = document.getElementById('word-guess').value.toLowerCase();
    const resultDiv = document.getElementById('word-result');
    
    if (guess === currentWord) {
        resultDiv.textContent = 'Correct! Well done!';
        resultDiv.className = 'word-result correct';
        wordScore += 10;
        document.getElementById('word-score').textContent = wordScore;
        setTimeout(newWord, 1500);
    } else {
        attempts++;
        if (attempts >= 2) {
            resultDiv.textContent = `The correct word was: ${currentWord}`;
            resultDiv.className = 'word-result show-answer';
            setTimeout(newWord, 2000);
        } else {
            resultDiv.textContent = 'Try again!';
            resultDiv.className = 'word-result incorrect';
        }
    }
}

// Update window.onload
window.onload = function() {
    // Initialize breathing game elements
    const circle = document.getElementById('breathing-circle');
    const text = document.getElementById('breathing-text');
    
    if (circle && text) {
        // Set initial state
        circle.style.animation = 'none';
        text.textContent = 'Breathe in... Breathe out...';
    }
    
    // Initialize word scramble game
    newWord();
} 