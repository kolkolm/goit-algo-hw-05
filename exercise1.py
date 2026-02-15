# Ініціалізуємо функцію caching fibonacci
def caching_fibonacci():
    cache = {} # Створюємо порожній словник cache
    # Ініціалізуємо вкладену функцію fibonacci
    def fibonacci(n):
        # Розширяємо область видимості
        nonlocal cache 
        # Перевірка на 0
        if n <= 0:
            # Повертаємо результат
            return 0  
        # Перевірка на 1
        if n == 1:
            # Повертаємо результат
            return 1  
        # Перевірка чи є число в кеші
        if str(n) in cache:
            # Повертаємо результат 
            return cache[str(n)] 
        
        # Обчислюємо число
        cache[str(n)] = fibonacci(n-1) + fibonacci(n-2)
        # Повертаємо результат
        return cache[str(n)]
    
    # Повертаємо функцію fibonacci
    return fibonacci 

# Отримуємо функцію fibonacci
fib = caching_fibonacci()

# Використовуємо функцію fibonacci для обчислення чисел Фібоначчі
print(fib(200))  # Виведе 280571172992510140037611932413038677189525
print(fib(100))  # Виведе 354224848179261915075