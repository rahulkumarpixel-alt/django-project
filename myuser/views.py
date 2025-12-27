from django.shortcuts import render
from django.http import HttpResponse
from myuser.models import Contact,TodoList

# Create your views here.

def fun(request):

	return HttpResponse("Hello ")


def cal(request):
	c = {}

	if request.method =='GET':
		a = request.GET.get('n1')
		b = request.GET.get('n2')
		d = request.GET.get('op')

		if d=='+':
			x = int(a) + int(b)
			c['N'] = x

		elif d=='-':
			x = int(a) - int(b)
			c['N'] = x

		elif d=='*':
			x = int(a) * int(b)
			c['N'] = x

		elif d=='/':
			x = int(a) / int(b)
			c['N'] = x
		else:
			print('Something went Wrong')
		

	return render(request,'test.html',c)


def mycollege(request):
	return render(request,'index.html')

def about(request):
	return render(request,'about.html')

def contact(request):
	return render(request,'contact.html')

def blog(request):
	return render(request,'blog.html')

def course(request):
	return render(request,'course.html')

def signup(request):
	return render(request,'signup.html')

def signin(request):
	return render(request,'signin.html')

def weather(request):
	import requests as rq
	d ={}
	try:
		city = request.GET.get('we')
		apikey = 'df92e6b6a99b1d40a087b0256c7eaaf7'
		api = 'https://api.openweathermap.org/data/2.5/weather?q='+city+'&appid='+apikey
		data = rq.get(api).json()

		d1 = data['weather'][0]
		main = d1['main']
		des =d1['description']
		icon =d1['icon']

		d2 = data['main'] 
		temp = d2['temp']-273
		hum = d2['humidity']

		d3 = data['wind']
		speed = d3['speed'] 

		d4 = data['clouds']
		cl = d4['all']

		icon_url = f"https://openweathermap.org/img/wn/{icon}@2x.png"
		
		d = {'city':city,'des':des,'icon':icon_url,'tem':round(temp,2)
		,'hum':hum,'sp':speed,'cloud':cl}


		print(temp,hum,speed,cl)
	except Exception as e:
		print('Something went wrong',e)

	return render(request,'weather.html',d)



def covid(request):
	import requests as rq
	api = 'https://disease.sh/v3/covid-19/countries/'
	data = rq.get(api).json()
	print(type(data))

	return render(request,'covid.html',{'info' : data})


def contact_form(request):
	n = request.POST.get('nm')
	e = request.POST.get('em')
	m = request.POST.get('ph')
	a = request.POST.get('ad')
	img = request.FILES.get('f')


	try:
		s = Contact.objects.create(name=n,email=e,phone=m,address=a,image=img)
		s.save()
	except Exception as e:
		print('Error:',e)


	return render(request,'userdata.html')

def todo_list(request):
	import datetime
	x = datetime.datetime.now()
	
	h,m,s = x.hour,x.minute,x.second
	y,mo,d = x.year,x.month,x.day
	time = f"{h}:{m}:{s}"
	date = f"{d}/{mo}/{y}"
	print(time,date)

	title = request.GET.get('ti')
	des = request.GET.get('des')

	try:
		s = TodoList.objects.create(time=time,date=date,title=title,description=des)
		s.save()
	except Exception as e:
		print('Error',e)


	data = TodoList.objects.all()
	return render(request,'todolist.html',{'x':data})