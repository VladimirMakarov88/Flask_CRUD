from flask import Flask, jsonify, request
from flask.views import MethodView
from database import Announcement, create_tables, get_session

create_tables()

app = Flask('server')


class AnnouncementView(MethodView):

    def get(self, announcements_id: int):
        session = get_session()
        announcement = session.get(Announcement, announcements_id)
        if not announcement:
            return jsonify({'error':'Объявление не найдено!'}), 404
        return jsonify(announcement.dict()), 200
        
    
    def post(self):
        session = get_session()
        json_data = request.json

        if not json_data:
            return jsonify({'error': 'Отсутствуют данные в запросе'}), 400
        if 'title' not in json_data:
            return jsonify({'error': 'Поле "title" обязательно'}), 400
        if 'owner' not in json_data:
            return jsonify({'error': 'Поле "owner" обязательно'}), 400

        announcement = Announcement(
            title = json_data['title'],
            description = json_data.get('description', ''),
            owner = json_data['owner']
        )
        session.add(announcement)
        session.commit()
        return jsonify(announcement.dict()), 201
    
    def patch(self, announcements_id: int):
        session = get_session()
        announcement = session.get(Announcement, announcements_id)
        if not announcement:
            return jsonify({'error':'Объявление не найдено!'}), 404

        json_data = request.json

        if not json_data:
            return jsonify({'error': 'Отсутствуют данные в запросе'}), 400

        if 'title' in json_data:
            announcement.title = json_data['title']
        if 'description' in json_data:
            announcement.description = json_data['description']
        if 'owner' in json_data:
            announcement.owner = json_data['owner']

        session.commit()
        return jsonify(announcement.dict())

    def delete(self, announcements_id: int):
        session = get_session()
        announcement = session.get(Announcement, announcements_id)
        if not announcement:
            return jsonify({'error':'Объявление не найдено!'}), 404
        session.delete(announcement)
        session.commit()
        return jsonify({'message':'Объявление успешно удалено!'}), 200


app.add_url_rule('/announcements/', view_func=AnnouncementView.as_view('announcements_post'), methods=['POST'])
app.add_url_rule('/announcements/<int:announcements_id>/', view_func=AnnouncementView.as_view('announcements_get_delete_patch'), methods=['GET', 'DELETE', 'PATCH'])


if __name__ == '__main__':
    app.run()