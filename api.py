from flask import Blueprint, jsonify, request
from extensions import db
from models.post import Post
from models.comment import Comment

api_bp = Blueprint("api", __name__)


# -----------------------
# GET: All Posts
# -----------------------
@api_bp.route("/posts", methods=["GET"])
def get_posts():
    posts = Post.query.all()

    data = []
    for post in posts:
        data.append({
            "id": post.id,
            "title": post.title,
            "content": post.content,
            "author_id": post.user_id,
            "created_at": str(post.created_at)
        })

    return jsonify(data), 200


# -----------------------
# GET: Single Post
# -----------------------
@api_bp.route("/posts/<int:post_id>", methods=["GET"])
def get_post(post_id):
    post = Post.query.get_or_404(post_id)

    return jsonify({
        "id": post.id,
        "title": post.title,
        "content": post.content,
        "author_id": post.user_id,
        "created_at": str(post.created_at)
    }), 200


# -----------------------
# POST: Create Post
# -----------------------
@api_bp.route("/posts", methods=["POST"])
def create_post_api():
    data = request.get_json()

    post = Post(
        title=data["title"],
        content=data["content"],
        user_id=data["user_id"]
    )

    db.session.add(post)
    db.session.commit()

    return jsonify({
        "message": "Post created successfully",
        "post_id": post.id
    }), 201


# -----------------------
# PUT: Update Post
# -----------------------
@api_bp.route("/posts/<int:post_id>", methods=["PUT"])
def update_post(post_id):
    post = Post.query.get_or_404(post_id)
    data = request.get_json()

    post.title = data.get("title", post.title)
    post.content = data.get("content", post.content)

    db.session.commit()

    return jsonify({
        "message": "Post updated successfully"
    }), 200


# -----------------------
# DELETE: Delete Post
# -----------------------
@api_bp.route("/posts/<int:post_id>", methods=["DELETE"])
def delete_post(post_id):
    post = Post.query.get_or_404(post_id)

    db.session.delete(post)
    db.session.commit()

    return jsonify({
        "message": "Post deleted successfully"
    }), 200


# -----------------------
# GET: Comments for a Post
# -----------------------
@api_bp.route("/posts/<int:post_id>/comments", methods=["GET"])
def get_comments(post_id):
    comments = Comment.query.filter_by(post_id=post_id).all()

    data = []
    for comment in comments:
        data.append({
            "id": comment.id,
            "content": comment.content,
            "user_id": comment.user_id,
            "post_id": comment.post_id,
            "created_at": str(comment.created_at)
        })

    return jsonify(data), 200