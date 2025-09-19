import logging

from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from rest_framework.exceptions import NotFound, ValidationError

from .models import Question, Answer
from .serializers import QuestionSerializer, AnswerSerializer, QuestionDetailSerializer


logger = logging.getLogger("questions")

class QuestionListCreateAPIView(APIView):
    def get(self, request):
        questions = Question.objects.all().order_by('-created_at')
        serializer = QuestionSerializer(questions, many=True)
        return Response(serializer.data)

    def post(self, request):
        text = request.data.get('text', '').strip()
        if not text:
            raise ValidationError({'text': 'This field may not be blank'})
        serializer =QuestionSerializer(data={'text': text})
        serializer.is_valid(raise_exception=True)
        question = serializer.save()
        logger.info(f"Создан вопрос id={question.id}")
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    

class QuestionRetrieveDestroyAPIView(APIView):
    def get_object(self, pk):
        try:
            return Question.objects.get(pk=pk)
        except Question.DoesNotExist:
            raise NotFound('Question not found')
    
    def get(self, request, pk):
        question = self.get_object(pk)
        serializer = QuestionDetailSerializer(question)
        return Response(serializer.data)
    
    def delete(self, request, pk):
        question = self.get_object(pk)
        question.delete()
        logger.info(f"Удалён вопрос id={pk}")
        return Response(status=status.HTTP_204_NO_CONTENT)
    
class AnswerCreateAPIView(APIView):
    def post(self, request, question_id):
        text = request.data.get('text', '').strip()
        user_id = request.data.get('user_id', '').strip()

        if not text:
            raise ValidationError({'text': 'This field may not be blank.'})
        if not user_id:
            raise ValidationError({'user_id': 'This field may not be blank.'})
        
        try:
            question = Question.objects.get(pk=question_id)
        except Question.DoesNotExist:
            raise NotFound('Question not found')
        
        serializer = AnswerSerializer(data={'text': text, 'user_id': user_id, 'question': question.id})
        serializer.is_valid(raise_exception=True)
        answer = serializer.save(question=question)
        logger.info(f"Создан ответ id={answer.id} к вопросу id={question_id}")
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class AnswerRetrieveDestroyAPIView(APIView):
    def get_object(self, pk):
        try:
            return Answer.objects.get(pk=pk)
        except Answer.DoesNotExist:
            raise NotFound('Answer not found')
    
    def get(self, request, pk):
        answer = self.get_object(pk)
        serializer = AnswerSerializer(answer)
        return Response(serializer.data)
    
    def delete(self, request,pk):
        answer = self.get_object(pk)
        answer.delete()
        logger.info(f"Удалён ответ id={pk}")
        return Response(status=status.HTTP_204_NO_CONTENT)
