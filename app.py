from flask import Flask, render_template, request

app = Flask(__name__)

def solve_knapsack_logic(capacity, items):
    n = len(items)
    # dp[i][w] stores the max value for first i items with capacity w
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]
    
    # To store step-by-step details
    steps = []

    # Build table dp[][] in bottom up manner
    for i in range(1, n + 1):
        item_weight = items[i-1]['weight']
        item_value = items[i-1]['value']
        item_id = items[i-1]['id']
        
        row_data = {'item_id': item_id, 'weight': item_weight, 'value': item_value, 'dp_row': []}
        
        for w in range(capacity + 1):
            if item_weight <= w:
                val_with_item = item_value + dp[i-1][w - item_weight]
                val_without_item = dp[i-1][w]
                dp[i][w] = max(val_with_item, val_without_item)
            else:
                dp[i][w] = dp[i-1][w]
            
            row_data['dp_row'].append(dp[i][w])
            
        steps.append(row_data)

    final_max_profit = dp[n][capacity]
    
    # Backtracking
    w = capacity
    selected_items = []
    
    # Use a temp variable for backtracking so we don't mess up the loop check
    current_val = final_max_profit
    
    for i in range(n, 0, -1):
        if current_val != dp[i-1][w]:
            item = items[i-1]
            selected_items.append(item)
            current_val -= item['value']
            w -= item['weight']
    
    return dp, selected_items, steps, final_max_profit

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        try:
            capacity_str = request.form.get('capacity')
            if not capacity_str:
                 return render_template('index.html', error="Please enter capacity.")
            
            capacity = int(capacity_str)
            
            weights = request.form.getlist('weights[]')
            values = request.form.getlist('values[]')
            
            items = []
            for i in range(len(weights)):
                if weights[i].strip() and values[i].strip():
                    items.append({
                        'id': i + 1,
                        'weight': int(weights[i]),
                        'value': int(values[i])
                    })
            
            if not items:
                return render_template('index.html', error="Please add at least one item.")

            dp_table, selected_items, steps, max_profit = solve_knapsack_logic(capacity, items)
            
            return render_template('index.html', 
                                   result=True, 
                                   max_profit=max_profit,
                                   selected_items=selected_items,
                                   steps=steps,
                                   capacity=capacity,
                                   dp_table=dp_table,
                                   items=items,
                                   input_capacity=capacity)
                                   
        except ValueError:
             return render_template('index.html', error="Invalid input. Please enter valid numbers.")

    return render_template('index.html', result=False)

if __name__ == '__main__':
    print("Starting Flask server...")
    try:
        app.run(debug=True, port=5001)
    except Exception as e:
        print(f"Error starting server: {e}")
