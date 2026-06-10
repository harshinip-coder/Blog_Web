from flask import Blueprint, request, redirect, url_for, flash
from flask_login import login_required, current_user
from extensions import db
from models.comment import Comment
from models.post import Post

comments_bp = Blueprint("comments", __name__)


# Add a comment to a post
@comments_bp.route("/comment/add/<int:post_id>", methods=["POST"])
@login_required
def add_comment(post_id):
    post = Post.query.get_or_404(post_id)

    content = request.form.get("content")

    if not content or content.strip() == "":
        flash("Comment cannot be empty.")
        return redirect(url_for("posts.view_post", post_id=post.id))

    comment = Comment(
        content=content,
        user_id=current_user.id,
        post_id=post.id
    )

    db.session.add(comment)
    db.session.commit()

    flash("Comment added successfully!")
    return redirect(url_for("posts.view_post", post_id=post.id))


# Delete a comment
@comments_bp.route("/comment/delete/<int:comment_id>")
@login_required
def delete_comment(comment_id):
    comment = Comment.query.get_or_404(comment_id)

    # Only the comment owner can delete it
    if comment.user_id != current_user.id:
        flash("You can only delete your own comments.")
        return redirect(
            url_for("posts.view_post", post_id=comment.post_id)
        )

    db.session.delete(comment)
    db.session.commit()

    flash("Comment deleted successfully!")
    return redirect(
        url_for("posts.view_post", post_id=comment.post_id)
    )