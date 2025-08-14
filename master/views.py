from django.views.generic.edit import CreateView
from django.views.generic import TemplateView
from django.shortcuts import render
from django.views import View
from django.http import JsonResponse
from django.db.models import Q
from master.models import *
from project.models import *
from django.conf import settings
import json


class Dashboard(TemplateView):
    template_name = 'master/dashboard.html'
    def get(self, request, *args, **kwargs):
        return self.render_to_response(self.get_context_data())


class Sidebar(View):
    def get(self, request, *args, **kwargs):
        modules = kwargs.get('module')
        sidebarList =  Module.objects.using('master').filter(status=1).values()
       
        return JsonResponse({
            "success": True,
            "data":list(sidebarList)
        }, status=200) 

class Permission(TemplateView):
    template_name = 'master/permission.html'
    def get(self, request, *args, **kwargs):
        return self.render_to_response(self.get_context_data())

    def post(self, request, *args, **kwargs):
        pass


class Modules(TemplateView):
    template_name = 'master/module.html'
    def get(self, request, *args, **kwargs):
        return self.render_to_response(self.get_context_data())

    def post(self, request, *args, **kwargs):
        pass

class User(TemplateView):
    template_name = 'master/user.html'
    def get(self, request, *args, **kwargs):
        return self.render_to_response(self.get_context_data())

    def post(self, request, *args, **kwargs):
        pass

class Post(TemplateView):
    template_name = 'master/post.html'
    def get(self, request, *args, **kwargs):
        return self.render_to_response(self.get_context_data())


    def put(self, request, *args, **kwargs):
            parentId = kwargs.get('parentId', None)
            postId = kwargs.get('postId', None)
            action = {}
            data = json.loads(request.body.decode('utf-8'))
            start = int(data.get('start', 1))
            tickall = int(data.get('tickall', False))
            length = int(data.get('length', 10))
            search = data.get('search', '')
            startIndex = (int(start)-1) * int(length)
            endIndex = startIndex + int(length)
            item = data.get('item', [])
            status = data.get('status', '')
            trand = data.get('trand', '')
            if status=="1" or status=="0":
               for i in item:
                   if i['check']:
                      Posts.objects.using('project').filter(id=i['id']).update(status=status)

            if trand=="1" or trand=="0":
               for i in item:
                   if i['check']:
                      if trand == "1":
                         if not Trand.objects.using('project').filter(post_id=i['id']).exists():
                              Trand.objects.using('project').create(
                              post_id=i['id'],
                              status=1
                              )
                      elif trand == "0":
                         Trand.objects.using('project').filter(post_id=i['id']).delete()
            
            if search :
                  data = Posts.objects.using('project').filter(Q(parent=parentId),name__icontains=search)[startIndex:endIndex].all()
                  totalLen = Posts.objects.using('project').filter(Q(parent=parentId),name__icontains=search).count()
            
            else:
                  data = Posts.objects.using('project').filter(Q(parent=parentId)).all()[startIndex:endIndex]
                  totalLen = Posts.objects.using('project').filter(Q(parent=parentId)).count()
            
            listData = []
            for i in data:
                  
                  btn =''
                #   if 'Edit' in kwargs.get('permission'):
                #      if parentId:
                #         btn += f'<a class="btn btn-primary" href="{settings.BASE_URL}master/website/post/{i.id}/{parentId}" >Edit</a>'
                #      else:
                #         btn += f'<a class="btn btn-primary" href="{settings.BASE_URL}master/website/post/{i.id}" >Edit</a>'  
                #   if 'Delete' in kwargs.get('permission'):
                #      btn += f'<button class="btn btn-danger" onclick="deleteModal({i.id})">Delete</button>'
                  
                  link = i.name
                  if i.type==2:
                     link = f'<a href="{settings.BASE_URL}master/website/posts/{i.id}" >{i.name}</a>'
                  
                  trand = i.trands.first()
                  if trand and trand.post_id == i.id:
                     trow = '<span class="badge bg-primary">Trand</span>'
                  else:
                      trow = ''

                  post = {
                        "id":f'<div class="d-flex justify-content-between"><span>{i.id}</span> <input type="checkbox" {"checked" if tickall else ""} name="item[{i.id}]" value="{i.id}" class="item" /></div>',
                        "name":link,
                       
                        "trand":trow,
                        "rate":i.rate,
                        "status":(
                        '<span class="badge bg-success">Active</span>' if i.status == "1"
                        else '<span class="badge bg-danger">Deactive</span>'
                        ),
                        "action":btn
                  }
                        
                  listData.append(post)
            # if 'Edit' in kwargs.get('permission'):
            #     action['status'] = """
            #                         <div class="dropdown">
            #                               <button class="btn border dropdown-toggle" type="button" id="dropdownMenu" data-bs-toggle="dropdown" aria-expanded="false">
            #                                 Status update
            #                               </button>
            #                               <ul class="dropdown-menu"  aria-labelledby="dropdownMenu">
            #                                     <li>
            #                                           <select name="status" class="form-select me-2" id="status-update" >
            #                                                 <option value="">Status</option>
            #                                                 <option value="1">Active</option>
            #                                                 <option value="0">Deactive</option>
            #                                           </select>    
            #                                     </li>
            #                                     <li>
            #                                           <select name="trand" class="form-select me-2" id="trand-update" >
            #                                                 <option value="">Trand</option>
            #                                                 <option value="1">Active</option>
            #                                                 <option value="0">Deactive</option>
            #                                           </select>  
            #                                     </li>
                                                
            #                               </ul>
            #                         </div>
                                                                  
            #                        """


            return JsonResponse({
                  "success": True,
                  "iTotalRecords":totalLen,
                  "iTotalDisplayRecords":totalLen,
                  "aaData":listData,
                  "action":action
            }, status=200)

   

class Menu(TemplateView):
    template_name = 'master/menu.html'
    def get(self, request, *args, **kwargs):
        return self.render_to_response(self.get_context_data())

    

class Modules(TemplateView):
    template_name = 'master/module.html'
    def get(self, request, *args, **kwargs):
        return self.render_to_response(self.get_context_data())

    def post(self, request, *args, **kwargs):
        pass

