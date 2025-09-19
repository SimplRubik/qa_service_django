echo "Ожидание базы данных..."
while ! nc -z $DB_HOST $DB_PORT; do
  sleep 1
done
echo "База данных доступна!"


python manage.py migrate --noinput

exec "$@"