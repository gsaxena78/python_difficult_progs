# list = []
list = [1, 2, 3, 4, 5, 6, 7]

if len(list) == 0:
	print("Please provide non-empty list")
else:
	old_perm = [[list[0]]]
	# print (old_perm)
	for i in range(1,len(list)):
		new_perm = []
		for item in old_perm:
			# print(f"item = {item}")
			aux_item = item[:]  
			j = len(aux_item)
			# print(f"Length of list = {j}")
			for k in range(0,j):
				aux_item.insert(k,list[i])
				# print(f"aux_item = {aux_item}")
				new_perm.append(aux_item)
				# print(f"new_perm = {new_perm}")
				aux_item = item[:] # HERE IS THE PROBLEM, THIS makes aux_item point to item
				# print(f"restoring item in aux_item = {aux_item}")
			aux_item.append(list[i])
			# print(f"Last permutation added to new_perm = {aux_item}")
			new_perm.append(aux_item)
			# print(f"Complete new_perm = {new_perm}")
		old_perm = new_perm[:]	

	for i,item in enumerate(old_perm):
		print(f"{i+1}:{item}")
		
			
		
	
	
	
	
	      
        


                   