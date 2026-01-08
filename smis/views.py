from django.shortcuts import render,redirect
from django.contrib import messages
# Create your views here.

from django.shortcuts import render, HttpResponseRedirect, redirect
from django.http import HttpResponse
from django.http import JsonResponse
from django.core import serializers
from smis.models import farmer_registration, form2, form3, form4
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout, validators
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
#from ultralytics import YOLO
from smis.decorators import unauthorized_user, allowed_users
from scipy.spatial.distance import euclidean
from imutils import perspective
from imutils import contours
import numpy as np
import imutils
import cv2
from tkinter import *
from tkinter import filedialog
from matplotlib import pyplot as plt
import matplotlib.image as mpimg



def index(request):
    registration_fetch = farmer_registration.objects.all()
    if request.method == "POST":
        farmer_search = request.POST['search']
        if farmer_search:
            match = farmer_registration.objects.filter(pk=farmer_search)
            return render(request, 'index.html', {'data': match})

        else:
            return HttpResponseRedirect('index')
    else:
        return render(request, 'index.html', {'farmers': registration_fetch})


def registration(request):
    if request.method == "POST":
        fid = farmer_registration.objects.filter(registration_no=request.POST.get(
            'registration_no')).values_list('registration_no', flat=True)
        if not fid and request.POST.get('farmer_name') and request.POST.get('address') and request.POST.get('gender')  and request.POST.get('religion') and request.POST.get('caste') and request.POST.get('state') and request.POST.get('district') and request.POST.get('taluka') and request.POST.get('village') and request.POST.get('pincode') and request.POST.get('phone') and request.POST.get('registration_no') and request.POST.get('year') and request.POST.get('receipt_no') and request.POST.get('area') and request.POST.get('survey_no') and request.POST.get('plant_caste'):
            insert = farmer_registration()
            insert.farmer_name = request.POST.get('farmer_name')
            insert.address = request.POST.get('address')
            insert.gender = request.POST.get('gender')
            insert.religion = request.POST.get('religion')
            insert.caste = request.POST.get('caste')
            insert.state = request.POST.get('state')
            insert.district = request.POST.get('district')
            insert.taluka = request.POST.get('taluka')
            insert.village = request.POST.get('village')
            insert.pincode = request.POST.get('pincode')
            insert.mobile = request.POST.get('phone')
            insert.registration_no = request.POST.get('registration_no')
            insert.year = request.POST.get('year')
            insert.receipt_no = request.POST.get('receipt_no')
            insert.area = request.POST.get('area')
            insert.survey_no = request.POST.get('survey_no')
            insert.plant_caste = request.POST.get('plant_caste')
            insert.save()
            messages.success(
                request, 'Farmer Registration Successfully Completed! ')
            return render(request, 'registration.html')
        else:
           messages.error(request, 'Farmer is already registerd !')
           return render(request, 'registration.html')

    return render(request, 'registration.html')

def Form2(request):
    results = farmer_registration.objects.all()
    if request.method == "POST":
        fid = form4.objects.filter(farmer_id=request.POST.get(
            'Reg_no')).values_list('id', flat=True)
        if not fid and request.POST.get('grenache_boat') and request.POST.get('cacoon_acknowledgment_number') and request.POST.get('date') and request.POST.get('ovipositor') and request.POST.get('ovipositor_number') and request.POST.get('chalky_centre_boat') and request.POST.get('hatching_date') and request.POST.get('Reg_no')\
                and request.FILES['cacoon_image']:
            insert = form2()
            insert.Grenege_name = request.POST.get('grenache_boat')
            insert.Andipunjpavati_no = request.POST.get(
                'cacoon_acknowledgment_number')
            insert.date = request.POST.get('date')
            insert.Andipunj_jaat = request.POST.get('ovipositor')
            insert.Andipunj_count = request.POST.get('ovipositor_number')
            insert.center_name = request.POST.get('chalky_centre_boat')
            insert.hatching_date = request.POST.get('hatching_date')
            insert.farmer_id = request.POST.get('Reg_no')
            insert.cacoon_image = request.FILES['cacoon_image']
            insert.save()
            messages.success(
                request, 'Mulberry Distribution Details Saved Successfully ! ')
            return render(request, 'Form2.html', {'reg_no': results})
        else:
            messages.error(
                request, 'Mulberry Distribution Details are already present !')
            return render(request, 'Form2.html', {'reg_no': results})

    return render(request, 'Form2.html', {'reg_no': results})



def get_form1(request, id):

    output_1 = farmer_registration.objects.filter(pk=id).values_list(
        'farmer_name', 'address', 'village', 'taluka', 'district', 'state', 'area', 'year')

    data = {
        'farmer_name': output_1[0][0],
        'address': output_1[0][1],
        'village': output_1[0][2],
        'taluka': output_1[0][3],
        'district': output_1[0][4],
        'state': output_1[0][5],
        'area': output_1[0][6],
        'year': output_1[0][7]
    }
    return JsonResponse(data)


def Form3(request):
    results = farmer_registration.objects.all()
    if request.method == "POST":
        fid = form4.objects.filter(farmer_id=request.POST.get(
            'Reg_no')).values_list('id', flat=True)
        if not fid and request.POST.get('treasury_market_boat') and request.POST.get('acknowledgment_number') and request.POST.get('date') and request.POST.get('cells_weight') and request.POST.get('other_funds') and request.POST.get('rate_per_kg_gram') and request.POST.get('Reg_no'):
            obj3 = form3()
            obj3.kosh_bajarpeth_name = request.POST.get('treasury_market_boat')
            obj3.pavti_no = request.POST.get('acknowledgment_number')
            obj3.date = request.POST.get('date')
            obj3.good_kosh_kg = request.POST.get('cells_weight')
            obj3.other_kosh_kg = request.POST.get('other_funds')
            obj3.good_kosh_rate_kg = request.POST.get(
                'rate_per_kg_gram')
            obj3.total_kosh_kg = int(
                obj3.good_kosh_kg) + int(obj3.other_kosh_kg)
            obj3.total_kosh_amount = int(obj3.good_kosh_kg) * \
                int(obj3.good_kosh_rate_kg)
            obj3.farmer_id = request.POST.get('Reg_no')
            obj3.save()
            messages.success(
                request, 'Production Sales Details Saved Successfully ! ')
            return render(request, 'Form3.html')
        else:
            messages.error(
                request, 'Production Sales Details already present !')

    return render(request, 'Form3.html', {'reg_no': results})
    return render(request, 'Form3.html', {'reg_no': results})



def get_form2(request, id):

    output_2 = form2.objects.filter(farmer=id).values_list(
        'Grenege_name', 'Andipunjpavati_no', 'date', 'Andipunj_jaat', 'Andipunj_count', 'center_name', 'hatching_date','cacoon_image')

    data = {
        'Grenege_name': output_2[0][0],
        'Andipunjpavati_no': output_2[0][1],
        'date': output_2[0][2],
        'Andipunj_jaat': output_2[0][3],
        'Andipunj_count': output_2[0][4],
        'center_name': output_2[0][5],
        'hatching_date': output_2[0][6],
        'cacoon_image': output_2[0][7]

    }
    return JsonResponse(data)


def Form4(request):
    results = farmer_registration.objects.all()
    context = {'reg_no': results}
    if request.method == "POST":
        fid = form4.objects.filter(farmer_id=request.POST.get(
            'Reg_no')).values_list('id', flat=True)
        if not fid and request.POST.get('Average_Production_Kg_Gram') and request.POST.get('grants_eligible_cells_weight_kg_gram') and request.POST.get('Payable_Grant_Amount_Rs'):
            obj4 = form4()
            obj4.sarasari_kosh_kg = request.POST.get(
                'Average_Production_Kg_Gram')
            obj4.good_kosh_kg = request.POST.get(
                'grants_eligible_cells_weight_kg_gram')
            obj4.good_kosh_rate = request.POST.get('Payable_Grant_Amount_Rs')
            obj4.farmer_id = request.POST.get('Reg_no')

            obj4.save()

            messages.success(
                request, 'Subsidy Distrubition Details Saved Successfully ! ')
            return render(request, 'Form4.html', context)

        else:
            messages.error(request, 'Subsidy Distrubition Already Present!')
            return render(request, 'Form4.html', context)

    return render(request, 'Form4.html', context)


def get_form4(request, id):
    form_2 = form2.objects.filter(farmer_id=id).values_list('Andipunj_count')
    form_3 = form3.objects.filter(farmer_id=id).values_list(
        'good_kosh_kg', 'good_kosh_rate_kg')
    data = {
        'a_count': form_2[0][0],
        'good_kosh_kg': form_3[0][0],
        'good_kosh_rate': form_3[0][1],
    }
    return JsonResponse(data)


def update_farmer(request,id):
    if request.method == 'GET':
        update_farm=farmer_registration.objects.get(pk=id)
        messages.success(request,'Farmer record is Updated Successfully')
        return render(request,'registration.html',{'update_farm':update_farm})
    else:
        messages.info(request, 'Farmer record is Updated failed')
        return render(request,'registration.html')


def delete_farmer(request,id):
    if request.method=='POST':
        delete_farm=farmer_registration.objects.get(pk=id)
        delete_farm.delete()
        messages.success(request,'Farmer is Deleted Successfully!')
        return redirect('index')
    else:
        messages.info(request,'Error Farmer is not deleted!')
        return redirect('index')


#All Farmer's Registration Report View
def report_reg_all(request):
    registration_fetch = farmer_registration.objects.all()
    return render(request, 'report_reg_all.html', {'farmers': registration_fetch})

#All Farmer's Mullburry Report View
def report_mull_all(request):
    mullburry_fetch = form2.objects.all()
    farmer_fetch = farmer_registration.objects.all()
    return render(request, 'report_mull_all.html', {'farmers': mullburry_fetch,'farmer_fetch':farmer_fetch})

#All Farmer's Production Report View
def report_prod_all(request):
    production_fetch = form3.objects.all()
    return render(request, 'report_prod_all.html', {'farmers': production_fetch})

#All Farmer's Subsidy Report View
def report_sub_all(request):
    subsidy_fetch = form4.objects.all()
    return render(request, 'report_sub_all.html', {'farmers': subsidy_fetch})

#All Farmer's Individual Report View
@login_required(login_url='login')
@allowed_users(allowed_roles=['Officer'])
def report_indvidual(request):
    farmers = farmer_registration.objects.all()
    if request.method == "POST":
        farmer_search = request.POST['search']
        if farmer_search:
            match = farmer_registration.objects.filter(pk=farmer_search)
            form2_match = form2.objects.filter(farmer=farmer_search)
            form3_match = form3.objects.filter(farmer=farmer_search)
            form4_match = form4.objects.filter(farmer=farmer_search)
            context={'data': match,'farmers':farmers,'form2_match':form2_match,'form3_match':form3_match,'form4_match':form4_match}
            return render(request, 'report_indvidual.html',context)

        else:
            messages.error(request, 'Farmers  Data is not Present !')
            return render(request, 'index.html')
    else:
        return render(request, 'report_indvidual.html')


# User Login View
@unauthorized_user
def user_login(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if username == 'admin' and password == 'admin':
            messages.success(request, 'Login Successfull')
            return redirect('index')
        else:
            messages.error(request, 'Incorrect User Name or Password')
            return render(request, 'login.html')

    context = {}
    return render(request, 'login.html', context)



# User Logout View
def user_logout(request):
    logout(request)
    return redirect('login')



def quality_check(request):
    ind=''
    def select_image1():
        # grab a reference to the image panels
        global panelA, panelB

        # open a file chooser dialog and allow the user to select an input
        # image
        path = filedialog.askopenfilename()

        print(path)
        # Initialising the CNN

        # Read image and preprocess
        img_src = path
        image = cv2.imread(img_src)

        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        ted = gray
        blur = cv2.GaussianBlur(gray, (9, 9), 0)

        edged = cv2.Canny(blur, 50, 100)
        edged = cv2.dilate(edged, None, iterations=1)
        edged = cv2.erode(edged, None, iterations=1)

        # show_images([blur, edged])

        target_width = 50
        target_height = 50
        target_size = (target_width, target_height)

        # Find contours
        cnts = cv2.findContours(edged.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        cnts = imutils.grab_contours(cnts)

        # Sort contours from left to right as leftmost contour is reference object
        (cnts, _) = contours.sort_contours(cnts)

        # Remove contours which are not large enough
        cnts = [x for x in cnts if cv2.contourArea(x) > 100]
        print("[INFO] {} unique contours found".format(len(cnts)))

        uniquecon = ("{}".format(len(cnts)))
        # loop over the contours

        img = cv2.resize(image, target_size)
        img = img.reshape(1, target_width, target_height, 3)

        fig, ax = plt.subplots()

        np_img = mpimg.imread(img_src)


        # cv2.drawContours(image, cnts, -1, (0,255,0), 3)

        # show_images([image, edged])
        # print(len(cnts))

        # Reference object dimensions
        # Here for reference I have used a 2cm x 2cm square
        ref_object = cnts[0]
        box = cv2.minAreaRect(ref_object)
        box = cv2.boxPoints(box)
        box = np.array(box, dtype="int")
        box = perspective.order_points(box)
        (tl, tr, br, bl) = box
        dist_in_pixel = euclidean(tl, tr)
        dist_in_cm = 2
        pixel_per_cm = dist_in_pixel / dist_in_cm

        # Draw remaining contours
        for cnt in cnts:
            box = cv2.minAreaRect(cnt)
            box = cv2.boxPoints(box)
            box = np.array(box, dtype="int")
            box = perspective.order_points(box)
            (tl, tr, br, bl) = box
            cv2.drawContours(image, [box.astype("int")], -1, (0, 0, 255), 2)
            mid_pt_horizontal = (tl[0] + int(abs(tr[0] - tl[0]) / 2), tl[1] + int(abs(tr[1] - tl[1]) / 2))
            mid_pt_verticle = (tr[0] + int(abs(tr[0] - br[0]) / 2), tr[1] + int(abs(tr[1] - br[1]) / 2))
            wid = euclidean(tl, tr) / pixel_per_cm
            ht = euclidean(tr, br) / pixel_per_cm
            cv2.putText(image, "{:.1f}cm".format(wid), (int(mid_pt_horizontal[0] - 15), int(mid_pt_horizontal[1] - 10)),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 2)
            cv2.putText(image, "{:.1f}cm".format(ht), (int(mid_pt_verticle[0] + 10), int(mid_pt_verticle[1])),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 2)

            plt.subplot(121), plt.imshow(np_img, cmap='gray')
            plt.title('Original Image'), plt.xticks([]), plt.yticks([])
            plt.subplot(122), plt.imshow(edged, cmap='gray')
            plt.title('Counter Image'), plt.xticks([]), plt.yticks([])
            if(float(format(wid))>=1.06 and float(format(ht))>=1.23):
                plt.xlabel('Healthy')
            else:
                plt.xlabel('Unhealthy')
            plt.imshow(image)
            plt.show()

    # initialize the window toolkit along with the two image panels
    root = Tk()
    panelA = None
    panelB = None

    # create a button, then when pressed, will trigger a file chooser
    # dialog and allow the user to select an input image; then add the
    # button the GUI
    btn = Button(root, text="Select your cacoon image", command=select_image1)
    btn.pack(side="bottom", fill="both", expand="yes", padx="10", pady="10")
    root.mainloop()


    return render(request, 'index.html')