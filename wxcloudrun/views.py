from flask import render_template, request, jsonify
from wxcloudrun.core import fetch_data
import datetime

def init_views(app):
    @app.route('/')
    def index():
        return render_template('index.html')

    @app.route('/api/worktime', methods=['GET'])
    def get_worktime_api():
        """
        API 接口，返回最新的考勤数据
        必须提供 user_id 参数
        """
        user_id = request.args.get('user_id')
        if not user_id:
            return jsonify({
                "status": "error",
                "message": "Missing parameter: user_id"
            }), 400

        try:
            data = fetch_data(user_id)
            return jsonify({
                "status": "success",
                "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "data": data
            })
        except Exception as e:
            return jsonify({
                "status": "error",
                "message": str(e)
            }), 500
