from flask import Flask, render_template, url_for, request
import jinja2

app = Flask('__name__')

@app.route("/", methods=["GET","POST"])
def home():
    customer_name = request.form.get("customer_name")
    customer_email = request.form.get("customer_email")
    creative_freedom = request.form.get("creative_freedom")

    print(customer_name)
    print(customer_email)
    print(creative_freedom)

    return render_template(
        "index.html",
        customer_name=customer_name,
        customer_email=customer_email,
        creative_freedom=creative_freedom)


if __name__ == "__main__":
    app.run(debug=True)