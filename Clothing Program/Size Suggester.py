print ('Size Suggester')

bust = int(input('Enter Bust (cm):'))
waist = int(input('Enter Waist (cm):'))
hip = int(input('Enter Hip (cm):'))
shoulders = int(input('Enter Shoulder to Shoulder (cm):'))



# TOP size detection
if 76 <= bust <= 81 and 58 <= waist <= 64:
    top_size = 'Extra Small (XS)'

elif 82 <= bust <= 87     and     65 <= waist <= 71:
    top_size = 'Small (S)'

elif 88 <= bust <= 93     and     72 <= waist <= 78:
    top_size = 'Medium (M)'

elif 94 <= bust <= 100   and     79 <= waist <= 86:
    top_size = 'Large (L)'

elif 101<= bust <= 108    and     87 <= waist <= 94:
    top_size = 'Extra Large (XL)'

elif 109 <= bust <= 117   and     95 <= waist <= 101:
    top_size = 'Extra Extra Large (XXL)'

elif 118 <= bust <= 126   and     102 <= waist <= 112:
    top_size = 'Extra Extra Extra Large (XXXL)'

else: top_size = "Based on your input a custom top size will suit you best!"


#PANT size detection
if 58 <= waist <= 64 and 84 <= hip <= 89:
    pant_size = 'Extra Small (XS)'

elif  65 <= waist <= 71       and     84 <= hip <= 89:
    pant_size = 'Small (S)'

elif 2 <= waist <= 78       and     90 <= hip <= 95:
    pant_size = 'Medium (M)'

elif 79 <= waist <= 86       and     96 <= hip <= 101:
    pant_size = 'Large (L)'

elif 87 <= waist <= 94       and     102 <= hip <= 110:
    pant_size = 'Extra Large (XL)'

elif 95 <= waist <= 101      and     111 <= hip <= 119:
    pant_size = 'Extra Extra Large (XXL)'

elif 102 <= waist <= 112     and     120 <= hip <= 130:
    pant_size = 'Extra Extra Extra Large (XXXL)'

else: pant_size = "Based on your input a custom PANT size will suit you best!"


#DRESS size detection
if 76 <= bust <= 81 and 58 <= waist <= 64 and 84 <= hip <= 89:
    size = 'Extra Small (XS)'

elif 82 <= bust <= 87     and     65 <= waist <= 71       and     84 <= hip <= 89:
    size = 'Small (S)'

elif 88 <= bust <= 93     and     72 <= waist <= 78       and     90 <= hip <= 95:
    size = 'Medium (M)'

elif 94 <= bust <= 100   and     79 <= waist <= 86       and     96 <= hip <= 101:
    size = 'Large (L)'

elif 101<= bust <= 108    and     87 <= waist <= 94       and     102 <= hip <= 110:
    size = 'Extra Large (XL)'

elif 109 <= bust <= 117   and     95 <= waist <= 101      and     111 <= hip <= 119:
    size = 'Extra Extra Large (XXL)'

elif 118 <= bust <= 126   and     102 <= waist <= 112     and     120 <= hip <= 130:
    size = 'Extra Extra Extra Large (XXXL)'

else: size = "Based on your input a custom dress size will suit you best!"

#body shape detection

if abs(bust - hip) <=5 and (bust - waist >=20) and abs(shoulders - hip) <= 5:
    body_shape = "Hourglass"

if waist >= bust and waist >= hip:
    body_shape = "Apple Shape"

elif hip > bust and hip > shoulders and (hip - bust >=5):
    body_shape = "Pear Shape"

elif shoulders > hip and (shoulders - hip >= 5):
    body_shape = "Inverted Triangle Shape"

elif abs(shoulders - waist) <= 5 and abs(waist - hip) <=5:
    body_shape = "Rectangle Shape"

else: body_shape = "Error, we could not correctly identify your body shape"

#outputs
print("\nTop Size:", top_size)
print("\nPant Size:", pant_size)
print("\nDress Size:", size)
print("\nBody Shape:", body_shape)