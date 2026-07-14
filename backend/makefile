.PHONY:venv start stop status deploy backup logs

start:
	docker-compose up -d
	@echo "✅ Сервис запущен"

stop:
	docker-compose down
	@echo "✅ Сервис остановлен"

status:
	docker-compose ps
	@echo "📊 Статус сервисов"


backup:
	tar -czf backup_$$(date +%Y%m%d).tar.gz data/
	@echo "💾 Бэкап создан"

logs:
	docker-compose logs -f


#------------------docker-----------------------

run:
	uvicorn backend.main:app --reload
	@echo 'Сервер запущен'

#----------------uvicorn------------------------
clean:
	rm -rf venv
	@echo "✅ Виртуальное окружение удалено"

venv:
	python -m venv venv
	@echo "✅ Виртуальное окружение создано"	

