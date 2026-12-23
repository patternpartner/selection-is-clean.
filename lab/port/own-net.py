# Run a command in its own network namespace with loopback up, so two field rigs can use the SAME port at once (a saved field lives under
# its port's origin, so two arms restarted from one saved state must share it).   unshare -n python3 lab/port/own-net.py <command...>
import fcntl,os,socket,struct,sys
s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
f=struct.unpack('16sH14s',fcntl.ioctl(s,0x8913,struct.pack('16sH14s',b'lo',0,b'')))[1]
fcntl.ioctl(s,0x8914,struct.pack('16sH14s',b'lo',f|1,b''))
os.execvp(sys.argv[1],sys.argv[1:])
