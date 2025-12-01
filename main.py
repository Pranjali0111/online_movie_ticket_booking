from flask import Flask, render_template, request, redirect, url_for, flash, abort

app = Flask(__name__)
app.secret_key = "movie_secret_key"  # for flash messages

# 🧩 Sample Movie Data (You can later connect a database)
movies = [
    {
        "id": 1,
        "title": "Avatar: The Way of Water",
        "genre": "Action / Adventure / Sci-Fi",
        "image": "/static/images/avatar.jpg",
        "duration": "3h 12m",
        "director": "James Cameron",
        "cast": "Sam Worthington, Zoe Saldana, Sigourney Weaver",
        "release_date": "December 16, 2022",
        "description": "Jake Sully and Neytiri raise their family on Pandora but must protect them when a familiar threat returns.",
        "price": 350
    },
    {
        "id": 2,
        "title": "Pathaan",
        "genre": "Action / Thriller",
        "image": "/static/images/pathaan.jpg",
        "duration": "2h 26m",
        "director": "Siddharth Anand",
        "cast": "Shah Rukh Khan, Deepika Padukone, John Abraham",
        "release_date": "January 25, 2023",
        "description": "An Indian spy takes on a powerful terrorist group in a race to save his nation.",
        "price": 300
    },
    {
        "id": 3,
        "title": "Jawan",
        "genre": "Action / Drama",
        "image": "/static/images/jawan.jpg",
        "duration": "2h 49m",
        "director": "Atlee Kumar",
        "cast": "Shah Rukh Khan, Nayanthara, Vijay Sethupathi",
        "release_date": "September 7, 2023",
        "description": "A man sets out to rectify societal wrongs while facing his past in a gripping action drama.",
        "price": 320
    },
    {
        "id": 4,
        "title": "Inside Out 2",
        "genre": "Animation / Family / Comedy",
        "image": "/static/images/insideout2.jpg",
        "duration": "1h 36m",
        "director": "Kelsey Mann",
        "cast": "Amy Poehler, Maya Hawke, Lewis Black",
        "release_date": "June 14, 2024",
        "description": "Riley enters her teenage years, introducing new emotions and challenges to her inner world.",
        "price": 250
    },
    {
        "id": 5,
        "title": "Kalki 2898 AD",
        "genre": "Sci-Fi / Fantasy / Action",
        "image": "/static/images/kalki.jpg",
        "duration": "3h 0m",
        "director": "Nag Ashwin",
        "cast": "Prabhas, Deepika Padukone, Amitabh Bachchan",
        "release_date": "June 27, 2024",
        "description": "In a post-apocalyptic world, a warrior rises to fulfill an ancient prophecy and restore balance.",
        "price": 400
    },
    {
        "id": 6,
        "title": "Leo",
        "genre": "Action / Thriller / Drama",
        "image": "/static/images/leo.jpg",
        "duration": "2h 44m",
        "director": "Lokesh Kanagaraj",
        "cast": "Vijay, Trisha Krishnan, Sanjay Dutt",
        "release_date": "October 19, 2023",
        "description": "A peaceful man’s hidden past resurfaces when he is drawn into a violent criminal underworld.",
        "price": 300
    },
    {
        "id": 7,
        "title": "RRR",
        "genre": "Action / Historical / Drama",
        "image": "/static/images/rrr.jpg",
        "duration": "3h 7m",
        "director": "S. S. Rajamouli",
        "cast": "Ram Charan, Jr. NTR, Alia Bhatt",
        "release_date": "March 25, 2022",
        "description": "Two legendary revolutionaries form an unbreakable bond in their fight against colonial rule.",
        "price": 350
    },
    {
        "id": 8,
        "title": "Inception",
        "genre": "Sci-Fi / Thriller / Mystery",
        "image": "/static/images/inception.jpg",
        "duration": "2h 28m",
        "director": "Christopher Nolan",
        "cast": "Leonardo DiCaprio, Joseph Gordon-Levitt, Ellen Page",
        "release_date": "July 16, 2010",
        "description": "A thief who enters dreams to steal secrets gets one last job — planting an idea instead of stealing one.",
        "price": 280
    },
    {
        "id": 9,
        "title": "Avengers: Endgame",
        "genre": "Action / Adventure / Superhero",
        "image": "/static/images/endgame.jpg",
        "duration": "3h 1m",
        "director": "Anthony and Joe Russo",
        "cast": "Robert Downey Jr., Chris Evans, Scarlett Johansson",
        "release_date": "April 26, 2019",
        "description": "After the devastating events of Infinity War, the Avengers assemble one final time to restore balance to the universe.",
        "price": 400
    },
    {
        "id": 10,
        "title": "KGF: Chapter 2",
        "genre": "Action / Drama",
        "image": "/static/images/kgf2.jpg",
        "duration": "2h 48m",
        "director": "Prashanth Neel",
        "cast": "Yash, Sanjay Dutt, Raveena Tandon",
        "release_date": "April 14, 2022",
        "description": "Rocky continues his journey to retain supremacy over Kolar Gold Fields while facing powerful new enemies.",
        "price": 320
    },
    {
        "id": 11,
        "title": "3 Idiots",
        "genre": "Comedy / Drama",
        "image": "/static/images/3idiots.jpg",
        "duration": "2h 51m",
        "director": "Rajkumar Hirani",
        "cast": "Aamir Khan, R. Madhavan, Sharman Joshi",
        "release_date": "December 25, 2009",
        "description": "Three engineering students learn about friendship, life, and chasing your passion in a competitive world.",
        "price": 250
    },
    {
        "id": 12,
        "title": "Baahubali: The Beginning",
        "genre": "Action / Historical / Fantasy",
        "image": "/static/images/baahubali1.jpg",
        "duration": "2h 39m",
        "director": "S. S. Rajamouli",
        "cast": "Prabhas, Rana Daggubati, Anushka Shetty",
        "release_date": "July 10, 2015",
        "description": "A young man learns of his royal heritage and sets out to reclaim his kingdom from a tyrant.",
        "price": 300
    },
    {
        "id": 13,
        "title": "Spider-Man: No Way Home",
        "genre": "Action / Adventure / Superhero",
        "image": "/static/images/spiderman_nwh.jpg",
        "duration": "2h 28m",
        "director": "Jon Watts",
        "cast": "Tom Holland, Zendaya, Benedict Cumberbatch",
        "release_date": "December 17, 2021",
        "description": "After his identity is revealed, Peter Parker seeks help from Doctor Strange, causing multiverse chaos.",
        "price": 380
    },
    {
        "id": 14,
        "title": "Drishyam 2",
        "genre": "Crime / Thriller / Drama",
        "image": "/static/images/drishyam2.jpg",
        "duration": "2h 20m",
        "director": "Abhishek Pathak",
        "cast": "Ajay Devgn, Tabu, Akshaye Khanna",
        "release_date": "November 18, 2022",
        "description": "Seven years later, Vijay Salgaonkar faces renewed police scrutiny as the case resurfaces.",
        "price": 280
    },
    {
        "id": 15,
        "title": "Joker",
        "genre": "Crime / Drama / Psychological",
        "image": "/static/images/joker.jpg",
        "duration": "2h 2m",
        "director": "Todd Phillips",
        "cast": "Joaquin Phoenix, Robert De Niro, Zazie Beetz",
        "release_date": "October 4, 2019",
        "description": "A failed comedian’s descent into madness sparks social chaos and the birth of an iconic villain.",
        "price": 300
    },
    {
        "id": 16,
        "title": "Oppenheimer",
        "genre": "Biography / Drama / History",
        "image": "/static/images/oppenheimer.jpg",
        "duration": "3h 0m",
        "director": "Christopher Nolan",
        "cast": "Cillian Murphy, Emily Blunt, Matt Damon",
        "release_date": "July 21, 2023",
        "description": "The story of J. Robert Oppenheimer and the creation of the atomic bomb that changed the world forever.",
        "price": 400
    },
    {
        "id": 17,
        "title": "Barbie",
        "genre": "Comedy / Fantasy / Adventure",
        "image": "/static/images/barbie.jpg",
        "duration": "1h 54m",
        "director": "Greta Gerwig",
        "cast": "Margot Robbie, Ryan Gosling, America Ferrera",
        "release_date": "July 21, 2023",
        "description": "Barbie and Ken venture into the real world, exploring identity and perfection in a heartfelt journey.",
        "price": 260
    },
    {
        "id": 18,
        "title": "The Dark Knight",
        "genre": "Action / Crime / Superhero",
        "image": "/static/images/darkknight.jpg",
        "duration": "2h 32m",
        "director": "Christopher Nolan",
        "cast": "Christian Bale, Heath Ledger, Aaron Eckhart",
        "release_date": "July 18, 2008",
        "description": "Batman faces his greatest psychological and physical challenge when the Joker unleashes chaos in Gotham.",
        "price": 350
    }
]


# 🏠 Home Page
@app.route('/')
def home():
    return render_template('index.html', movies=movies)


# 🎟️ Book Ticket Page
@app.route('/book/<int:movie_id>', methods=['GET', 'POST'])
def book_ticket(movie_id):
    # Get the correct movie by ID
    movie = next((m for m in movies if m['id'] == movie_id), None)

    if not movie:
        flash("Movie not found!", "danger")
        return redirect(url_for('home'))

    if request.method == 'POST':
        selected_seats = request.form.getlist('seats')
        upi_id = request.form.get('upiId')
        booking_date = request.form.get('bookingDate')
        show_time = request.form.get('showTime')

        if not selected_seats:
            flash("Please select at least one seat!", "warning")
            return redirect(url_for('book_ticket', movie_id=movie_id))

        # Calculate total based on seat count and movie price
        total = len(selected_seats) * movie['price']

        # Render success page with all info
        return render_template(
            'success.html',
            movie=movie,
            seats=selected_seats,
            total=total,
            upi_id=upi_id,
            booking_date=booking_date,
            show_time=show_time
        )

    # GET request → show booking page
    return render_template('book_ticket.html', movie=movie)
# ✅ Confirmation Page
@app.route('/confirm', methods=['POST'])
def confirm_payment():
    movie_title = request.form.get('movie_title')
    seats = request.form.get('seats')
    total = request.form.get('total')
    upi = request.form.get('upi')

    flash(f"✅ Payment of ₹{total} for {movie_title} successful via {upi}!", "success")
    return redirect(url_for('home'))


# ℹ️ About Page
@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/thankyou')
def thankyou():
    return render_template('thankyou.html')


# 📞 Contact Page
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        # handle form (name, email, message)
        flash("Message sent successfully!", "success")
        return redirect(url_for('contact'))
    return render_template('contact.html')


# 🎬 Movie Detail Page
@app.route('/movie/<int:movie_id>')
def movie_detail(movie_id):
    movie = next((m for m in movies if m["id"] == movie_id), None)
    if not movie:
        abort(404)
    return render_template('movie_detail.html', movie=movie)


if __name__ == "__main__":
    app.run(debug=True)
