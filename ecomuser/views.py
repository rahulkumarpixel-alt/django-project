from django.shortcuts import render,redirect
from ecomuser.models import Users
# Create your views here.

def home(request):
	data = request.session.get('user')
	print('my session',data)
	if not data:
		return redirect('signin')


	return render(request,'ecommerce_user.html',{'x':data})


def signup(request):

	name = request.POST.get('fn')
	mail = request.POST.get('em')
	pas = request.POST.get('ps')
	context = {}

	try:
		if Users.objects.filter(email=mail).exists():
			context['msg'] = 'Email already exists'
		else:
			x = Users.objects.create(name=name,email=mail,pasword=pas)
			x.save()
			context['msg'] = 'Registration is successful'
	except Exception as e:
		print('Error:',e)

	return render(request,'ecom_signup.html',context)


def signin(request):
	data = request.session.get('user')
	if data:
		return redirect('home')


	mail = request.POST.get('em')
	pas = request.POST.get('ps')
	context = {}

	try:
		if Users.objects.filter(email=mail).exists():
			pwd = Users.objects.get(email=mail)
			if pwd.pasword == pas:
				request.session['user'] = mail
				return redirect('home')
			else:
				context['msg'] = 'Password missmatch'
		else:
			context['msg'] ="This email does not exists"
	except Exception as e:
		print('Error:',e)

	return render(request,'ecom_signin.html',context)

def logout(request):
	del request.session['user']
	return redirect('signin')