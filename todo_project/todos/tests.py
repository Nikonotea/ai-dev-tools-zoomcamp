from django.test import TestCase
from django.urls import reverse
from .models import Todo
from datetime import date

class TodoTests(TestCase):
    def test_create_todo(self):
        todo = Todo.objects.create(
            title="Test task",
            description="Test description",
            due_date=date.today(),
        )
        self.assertEqual(Todo.objects.count(), 1)
        self.assertFalse(todo.resolved)

    def test_todo_list_view(self):
        response = self.client.get(reverse('todo_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'home.html')

    def test_create_view(self):
        response = self.client.post(reverse('todo_create'), {
            'title': 'New task',
            'description': 'Desc',
            'due_date': date.today(),
            'resolved': False,
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Todo.objects.count(), 1)

    def test_toggle_resolved(self):
        todo = Todo.objects.create(title="Task")
        self.assertFalse(todo.resolved)
        response = self.client.get(reverse('todo_toggle_resolved', args=[todo.pk]))
        self.assertEqual(response.status_code, 302)
        todo.refresh_from_db()
        self.assertTrue(todo.resolved)

    def test_delete_todo(self):
        todo = Todo.objects.create(title="Task to delete")
        response = self.client.post(reverse('todo_delete', args=[todo.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Todo.objects.count(), 0)
