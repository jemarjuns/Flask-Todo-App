import unittest
from app import app, db, Category

class CategoryApiTestCase(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.client = app.test_client()
        
        with app.app_context():
            db.create_all()

    def tearDown(self):
        with app.app_context():
            db.session.remove()
            db.drop_all()

    def test_create_category_positive(self):
        response = self.client.post('/api/categories', json={'name': 'Work', 'description': 'Work tasks'})
        self.assertEqual(response.status_code, 201)
        self.assertIn('Work', str(response.data))

    def test_create_category_negative_missing_name(self):
        response = self.client.post('/api/categories', json={'description': 'No name provided'})
        self.assertEqual(response.status_code, 400)

    def test_get_categories(self):
        self.client.post('/api/categories', json={'name': 'Home'})
        response = self.client.get('/api/categories')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Home', str(response.data))

    def test_get_single_category_positive(self):
        self.client.post('/api/categories', json={'name': 'Personal'})
        response = self.client.get('/api/categories/1')
        self.assertEqual(response.status_code, 200)

    def test_get_single_category_negative_not_found(self):
        response = self.client.get('/api/categories/999')
        self.assertEqual(response.status_code, 404)

    def test_update_category_positive(self):
        self.client.post('/api/categories', json={'name': 'Old Name'})
        response = self.client.put('/api/categories/1', json={'name': 'New Name'})
        self.assertEqual(response.status_code, 200)
        self.assertIn('New Name', str(response.data))

    def test_update_category_negative_not_found(self):
        response = self.client.put('/api/categories/999', json={'name': 'New Name'})
        self.assertEqual(response.status_code, 404)

    def test_delete_category_positive(self):
        self.client.post('/api/categories', json={'name': 'To Delete'})
        response = self.client.delete('/api/categories/1')
        self.assertEqual(response.status_code, 200)

    def test_delete_category_negative_not_found(self):
        response = self.client.delete('/api/categories/999')
        self.assertEqual(response.status_code, 404)

if __name__ == '__main__':
    unittest.main()

