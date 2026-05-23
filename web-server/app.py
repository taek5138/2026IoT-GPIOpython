from flask import Flask, render_template
import lgpio

app = Flask(__name__)

LED1 = 23
LED2 = 24

h = lgpio.gpiochip_open(0)
lgpio.gpio_claim_output(h, LED1)
lgpio.gpio_claim_output(h, LED2)

led_status = {'led1': 'off', 'led2': 'off'}

@app.route('/')
def index():
    return render_template('index.html', led_status=led_status)

@app.route('/led1/<action>')
def control_led1(action):
    if action == 'on':
        lgpio.gpio_write(h, LED1, 1)
        led_status['led1'] = 'on'
    elif action == 'off':
        lgpio.gpio_write(h, LED1, 0)
        led_status['led1'] = 'off'
    return render_template('index.html', led_status=led_status)

@app.route('/led2/<action>')
def control_led2(action):
    if action == 'on':
        lgpio.gpio_write(h, LED2, 1)
        led_status['led2'] = 'on'
    elif action == 'off':
        lgpio.gpio_write(h, LED2, 0)
        led_status['led2'] = 'off'
    return render_template('index.html', led_status=led_status)

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=False)
