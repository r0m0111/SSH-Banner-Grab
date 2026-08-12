#!/usr/bin/python3

import socket

ports = [21,22,25,3306]


for port in ports:
	s = socket.socket()
	
	print("This is the Banner for the port",port)
	
	s.connect(("192.168.1.243",port)) # enter own ip
	
	answer = s.recv(1024)
	
	print(answer)
	
	s.close()
