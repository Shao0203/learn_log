class PostModel:
    def __init__(self):
        self.posts = {
            1: {"id": 1, "title": "Python MVC", "content": "MVC模式解析"},
            2: {"id": 2, "title": "Django入门", "content": "Django基础教程"}
        }

    def get_post(self, post_id):
        """获取单篇文章"""
        return self.posts.get(post_id)

    def get_all_posts(self):
        """获取所有文章"""
        return list(self.posts.values())

# 视图 (View) - 展示层


class PostView:
    def render_post(self, post):
        """渲染单篇文章视图"""
        if not post:
            return "404 - 文章未找到"

        return f"""
        <html>
        <head><title>{post['title']}</title></head>
        <body>
            <h1>{post['title']}</h1>
            <p>{post['content']}</p>
        </body>
        </html>
        """

    def render_post_list(self, posts):
        """渲染文章列表视图"""
        html = "<html><body><h1>博客文章</h1><ul>"
        for post in posts:
            html += f"<li><a href='/posts/{post['id']}'>{post['title']}</a></li>"
        html += "</ul></body></html>"
        return html

# 控制器 (Controller) - 逻辑层


class PostController:
    def __init__(self):
        self.model = PostModel()
        self.view = PostView()
        print(11111, __name__)

    def show_post(self, post_id):
        """显示单篇文章"""
        post = self.model.get_post(post_id)
        return self.view.render_post(post)

    def list_posts(self):
        """显示文章列表"""
        posts = self.model.get_all_posts()
        return self.view.render_post_list(posts)


print(22222, __name__)

# 使用示例
if __name__ == "__main__":
    controller = PostController()
    print(33333, __name__)
    # 模拟请求：查看文章列表
    print("=== 文章列表 ===")
    print(controller.list_posts())

    # 模拟请求：查看单篇文章
    print("\n=== 单篇文章 ===")
    print(controller.show_post(1))
