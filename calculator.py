import sys

def tokenize(expression):
    tokens = []
    i = 0
    
    while i < len(expression):
        char = expression[i]
        
        if char.isspace():
            i += 1
            continue
        
        if char.isdigit() or char == '.':
            num_str = ''
            while i < len(expression) and (expression[i].isdigit() or expression[i] == '.'):
                num_str += expression[i]
                i += 1
            tokens.append(num_str)
            continue
        
        if char in '+-*/()':
            tokens.append(char)
            i += 1
            continue
        
        raise ValueError(f"Invalid character: {char}")
    
    return tokens

def infix_to_rpn(tokens):
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2}
    output = []
    stack = []
    
    for token in tokens:
        if token.replace('.', '').isdigit():
            output.append(token)
        elif token == '(':
            stack.append(token)
        elif token == ')':
            top = stack.pop()
            while top != '(':
                output.append(top)
                if not stack:
                    raise ValueError("Mismatched parentheses")
                top = stack.pop()
        else:
            while (stack and stack[-1] != '(' and 
                   precedence.get(stack[-1], 0) >= precedence.get(token, 0)):
                output.append(stack.pop())
            stack.append(token)
    
    while stack:
        if stack[-1] == '(':
            raise ValueError("Mismatched parentheses")
        output.append(stack.pop())
    
    return output

def evaluate_rpn(rpn_tokens):
    stack = []
    
    for token in rpn_tokens:
        if token.replace('.', '').replace('-', '', 1).isdigit():
            stack.append(float(token))
        else:
            if len(stack) < 2:
                raise ValueError("Invalid expression: not enough operands")
            b = stack.pop()
            a = stack.pop()
            
            if token == '+':
                result = a + b
            elif token == '-':
                result = a - b
            elif token == '*':
                result = a * b
            elif token == '/':
                if b == 0:
                    raise ZeroDivisionError("Division by zero")
                result = a / b
            else:
                raise ValueError(f"Unknown operator: {token}")
            
            stack.append(result)
    
    if len(stack) != 1:
        raise ValueError("Invalid expression: too many operands")
    
    return stack[0]

def main():
    if len(sys.argv) > 1:
        expression = ' '.join(sys.argv[1:])
    else:
        print("Enter expression:")
        expression = input()
    
    try:
        tokens = tokenize(expression)
        print(f"Tokens: {tokens}")
        
        rpn = infix_to_rpn(tokens)
        print(f"RPN: {rpn}")
        
        result = evaluate_rpn(rpn)
        print(f"Result: {result}")
        
    except (ValueError, ZeroDivisionError) as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()