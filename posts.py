from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from extensions import db
from models.post import Post

posts_bp = Blueprint("posts", __name__)


# Dashboard - Show all posts
@posts_bp.route("/dashboard")
@login_required
def dashboard():
    posts = Post.query.order_by(Post.created_at.desc()).all()
    return render_template("dashboard.html", posts=posts)


# Create a new post
@posts_bp.route("/create", methods=["GET", "POST"])
@login_required
def create_post():
    if request.method == "POST":
        title = request.form.get("title")
        content = request.form.get("content")

        if not title or not content:
            flash("Title and content are required.")
            return redirect(url_for("posts.create_post"))

        post = Post(
            title=title,
            content=content,
            user_id=current_user.id
        )

        db.session.add(post)
        db.session.commit()

        flash("Post created successfully!")
        return redirect(url_for("posts.dashboard"))

    return render_template("create_post.html")


# View a single post
@posts_bp.route("/post/<int:post_id>")
@login_required
def view_post(post_id):
    post = Post.query.get_or_404(post_id)
    return render_template("view_post.html", post=post)


# Edit a post
@posts_bp.route("/edit/<int:post_id>", methods=["GET", "POST"])
@login_required
def edit_post(post_id):
    post = Post.query.get_or_404(post_id)

    if post.user_id != current_user.id:
        flash("You can only edit your own posts.")
        return redirect(url_for("posts.dashboard"))

    if request.method == "POST":
        post.title = request.form.get("title")
        post.content = request.form.get("content")

        db.session.commit()

        flash("Post updated successfully!")
        return redirect(url_for("posts.view_post", post_id=post.id))

    return render_template("edit_post.html", post=post)


# Delete a post
@posts_bp.route("/delete/<int:post_id>")
@login_required
def delete_post(post_id):
    post = Post.query.get_or_404(post_id)

    if post.user_id != current_user.id:
        flash("You can only delete your own posts.")
        return redirect(url_for("posts.dashboard"))

    db.session.delete(post)
    db.session.commit()

    flash("Post deleted successfully!")
    return redirect(url_for("posts.dashboard"))