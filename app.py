from flask import Flask, render_template, jsonify
import json
import random

app = Flask(__name__)

# Complex mock data for network graph
def generate_network_data():
    """Generate complex network data - intentionally over-engineered"""
    members = [
        {'id': 1, 'name': 'Alice Chen', 'role': 'Senior Engineer', 'x': 400, 'y': 300},
        {'id': 2, 'name': 'Bob Smith', 'role': 'Frontend Dev', 'x': 200, 'y': 200},
        {'id': 3, 'name': 'Carol Martinez', 'role': 'Data Scientist', 'x': 600, 'y': 200},
        {'id': 4, 'name': 'David Kim', 'role': 'DevOps', 'x': 300, 'y': 450},
        {'id': 5, 'name': 'Emma Johnson', 'role': 'Designer', 'x': 500, 'y': 450},
        {'id': 6, 'name': 'Frank Lee', 'role': 'Junior Dev', 'x': 400, 'y': 100},
    ]
    
    # Generate many connections (too many for clarity)
    links = []
    for i in range(len(members)):
        for j in range(i + 1, len(members)):
            # Random connections with varying strength
            if random.random() > 0.3:  # 70% chance of connection
                links.append({
                    'source': i,
                    'target': j,
                    'value': random.randint(1, 20),
                    'type': random.choice(['collaboration', 'mentorship', 'project', 'casual'])
                })
    
    return {'nodes': members, 'links': links}

@app.route('/')
def index():
    return render_template('network.html')

@app.route('/api/network')
def get_network():
    return jsonify(generate_network_data())

@app.route('/api/live-activity')
def live_activity():
    """Simulate real-time activity updates"""
    activities = [
        f"Member {random.randint(1, 6)} is collaborating with Member {random.randint(1, 6)}",
        f"New task assigned: {random.choice(['API Review', 'Code Review', 'Design Feedback', 'Bug Fix'])}",
        f"Performance update: Member {random.randint(1, 6)} completed a milestone",
    ]
    return jsonify({
        'activity': random.choice(activities),
        'timestamp': 'Just now',
        'connections': random.randint(15, 25)
    })

if __name__ == '__main__':
    app.run(debug=True, port=5004)
